#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""In-process MoMWire probe for the MW4 lifecycle spike.

Runs inside the isolated MoMWire environment. It has two modes:

- ``locked``: configure one pinned basis once, then run a list of decks with
  a shared lock. This is the in-process drop-in with a global lock.
- ``mixed``: repeatedly reconfigure the process-global engine between ``bs2``
  and ``sg`` from several threads to reproduce the mixed-basis race.

The project parser is used only to read the impedance; MoMWire is imported
lazily so the normal project environment can import this script.
"""

from __future__ import annotations

import argparse
import io
import json
import sys
import threading
import time
from typing import Any


def _impedance(text: str) -> complex | None:
    from antennadesk.simulation.nec2.parser import parse_nec2_output

    parsed = parse_nec2_output(text)
    if not parsed.frequencies:
        return None
    parameters = parsed.frequencies[0].input_parameters
    if not parameters:
        return None
    return parameters[0].impedance_ohm


def _configure(basis: str) -> None:
    from momwire.dropin.nec2c._portal import configure_engine

    configure_engine(["--basis", basis], io.StringIO())


def _run(deck: str) -> str:
    from momwire.dropin.nec2c import run_deck

    out, _err = run_deck(deck)
    return out


def _baseline(deck: str, basis: str) -> complex | None:
    from momwire.dropin.nec2c import engine_scope

    with engine_scope():
        _configure(basis)
        return _impedance(_run(deck))


def _locked(payload: dict[str, Any]) -> dict[str, Any]:
    basis = str(payload["basis"])
    decks = list(payload["decks"])
    threads = int(payload.get("threads", 1))
    baseline_value = payload.get("baseline")
    baseline = (
        complex(float(baseline_value[0]), float(baseline_value[1]))
        if baseline_value is not None
        else None
    )
    started = time.perf_counter()
    _configure(basis)
    startup_s = time.perf_counter() - started
    lock = threading.Lock()
    results_lock = threading.Lock()
    times: list[float] = []
    impedances: list[complex | None] = []
    errors: list[str] = []

    def work(deck: str) -> None:
        began = time.perf_counter()
        try:
            with lock:
                out = _run(deck)
            value = _impedance(out)
            error = None
        except Exception as exc:
            value = None
            error = f"{type(exc).__name__}: {exc}"
        with results_lock:
            times.append(time.perf_counter() - began)
            impedances.append(value)
            if error is not None:
                errors.append(error)

    if threads <= 1:
        for deck in decks:
            work(deck)
    else:
        queue = list(decks)
        queue_lock = threading.Lock()

        def worker() -> None:
            while True:
                with queue_lock:
                    if not queue:
                        return
                    deck = queue.pop(0)
                work(deck)

        pool = [threading.Thread(target=worker) for _ in range(threads)]
        for thread in pool:
            thread.start()
        for thread in pool:
            thread.join()
    wrong = 0
    if baseline is not None:
        wrong = sum(
            1
            for value in impedances
            if value is None
            or max(abs(value.real - baseline.real), abs(value.imag - baseline.imag)) > 0.05
        )
    return {
        "mode": "locked",
        "basis": basis,
        "threads": threads,
        "startup_s": startup_s,
        "times_s": times,
        "impedances": [
            [value.real, value.imag] if value is not None else None for value in impedances
        ],
        "wrong": wrong,
        "errors": errors,
    }


def _mixed(payload: dict[str, Any]) -> dict[str, Any]:
    deck = str(payload["deck"])
    tasks = int(payload.get("tasks", 160))
    threads = int(payload.get("threads", 8))
    bases = tuple(str(value) for value in payload.get("bases", ("bs2", "sg")))
    baselines = {basis: _baseline(deck, basis) for basis in bases}
    results: list[dict[str, Any]] = []
    results_lock = threading.Lock()
    started = time.perf_counter()

    def work(basis: str, index: int) -> None:
        began = time.perf_counter()
        try:
            _configure(basis)
            out = _run(deck)
            value = _impedance(out)
            expected = baselines[basis]
            if value is None or expected is None:
                ok = False
                delta = None
            else:
                delta = max(abs(value.real - expected.real), abs(value.imag - expected.imag))
                ok = delta <= 0.05
            record = {
                "index": index,
                "basis": basis,
                "impedance": [value.real, value.imag] if value is not None else None,
                "expected": [expected.real, expected.imag] if expected is not None else None,
                "delta_ohm": delta,
                "ok": ok,
                "seconds": time.perf_counter() - began,
            }
        except Exception as exc:
            record = {
                "index": index,
                "basis": basis,
                "impedance": None,
                "expected": None,
                "delta_ohm": None,
                "ok": False,
                "error": f"{type(exc).__name__}: {exc}",
                "seconds": time.perf_counter() - began,
            }
        with results_lock:
            results.append(record)

    for batch_start in range(0, tasks, threads):
        batch = list(range(batch_start, min(batch_start + threads, tasks)))
        gate = threading.Event()
        pool = []
        for index in batch:
            basis = bases[index % len(bases)]

            def run(
                gate: threading.Event = gate,
                index: int = index,
                basis: str = basis,
            ) -> None:
                gate.wait()
                work(basis, index)

            pool.append(threading.Thread(target=run))
        for thread in pool:
            thread.start()
        gate.set()
        for thread in pool:
            thread.join()
    results.sort(key=lambda item: int(item["index"]))
    wrong = [item for item in results if not item["ok"]]
    return {
        "mode": "mixed",
        "tasks": tasks,
        "threads": threads,
        "bases": list(bases),
        "baselines": {
            basis: [value.real, value.imag] if value is not None else None
            for basis, value in baselines.items()
        },
        "completed": len(results),
        "wrong": len(wrong),
        "errors": sum(1 for item in results if "error" in item),
        "wrong_examples": wrong[:5],
        "wall_s": time.perf_counter() - started,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("locked", "mixed"), required=True)
    args = parser.parse_args()
    payload = json.load(sys.stdin)
    result = _locked(payload) if args.mode == "locked" else _mixed(payload)
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
