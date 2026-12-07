#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Run one NEC deck through MoMWire in an isolated environment.

Development helper for scripts/benchmark_solver_engines.py. It reads the deck
from stdin and writes the NEC-style printout to stdout. One process per deck
keeps the basis isolated.
"""

from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--basis", default="bs2")
    args = parser.parse_args()
    from momwire.dropin.nec2c import run_deck
    from momwire.dropin.nec2c._portal import configure_engine

    body = sys.stdin.read()
    configure_engine(["--basis", args.basis], sys.stdout)
    out, err = run_deck(body)
    sys.stdout.write(out)
    if err:
        sys.stderr.write(err)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
