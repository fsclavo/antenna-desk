#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Direct MoMWire solver API probe for the MW4 lifecycle spike.

Runs inside the isolated MoMWire environment. It parses a NEC-2 deck, builds
a solver with a ``CancelToken`` and times a direct impedance solve. When
``cancel_after_s`` is set, it cancels the token after that delay and reports
how long the solver took to abort.

This uses MoMWire's internal deck portal; it is a spike, not a production
adapter.
"""

from __future__ import annotations

import json
import sys
import threading
import time
from typing import Any


def main() -> int:
    payload: dict[str, Any] = json.load(sys.stdin)
    deck = str(payload["deck"])
    basis = str(payload.get("basis", "bs2"))
    cancel_after = payload.get("cancel_after_s")
    from momwire import CancelToken, SolveAborted
    from momwire.deck import build_solver
    from momwire.dropin.nec2c._portal import parse_deck

    parsed = parse_deck(deck)
    token = CancelToken()
    built = build_solver(parsed.model, basis=basis, cancel=token)
    result: dict[str, Any] = {
        "basis": built.basis,
        "frequency_mhz": built.frequency_mhz,
        "solver": type(built.solver).__name__,
    }

    def solve() -> None:
        began = time.perf_counter()
        try:
            impedance, _currents = built.solver.compute_impedance()
            result["outcome"] = "completed"
            result["impedance"] = [float(impedance.real), float(impedance.imag)]
        except SolveAborted:
            result["outcome"] = "aborted"
        except Exception as exc:
            result["outcome"] = type(exc).__name__
            result["error"] = str(exc)
        result["seconds"] = time.perf_counter() - began

    thread = threading.Thread(target=solve)
    started = time.perf_counter()
    thread.start()
    if cancel_after is not None:
        time.sleep(float(cancel_after))
        token.cancel()
    thread.join()
    result["wall_s"] = time.perf_counter() - started
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
