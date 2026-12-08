# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Frozen MoMWire worker used by the optional desktop bundle.

The worker speaks MoMWire's stock NEC-2 resident protocol (``-version`` and
``NX``-framed decks). The main application starts it with console windows
suppressed on Windows.
"""

from __future__ import annotations


def main() -> int:
    from momwire.dropin.nec2c import main as momwire_main

    return momwire_main()


if __name__ == "__main__":
    raise SystemExit(main())
