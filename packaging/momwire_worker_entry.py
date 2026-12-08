# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Frozen MoMWire worker used by the optional desktop bundle.

The worker speaks MoMWire's stock NEC-2 resident protocol (``-version`` and
``NX``-framed decks). The main application starts it with console windows
suppressed on Windows.

``--check-accelerator`` is a packaging gate: it imports MoMWire, reports the
compiled accelerator variant, and exits non-zero when the pure-Python fallback
is active. The build scripts run it so a bundle that ships without a usable
OpenMP runtime cannot be released.
"""

from __future__ import annotations

import sys


def _check_accelerator() -> int:
    import warnings
    from importlib.metadata import PackageNotFoundError, version

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        import momwire

    for warning in caught:
        print(f"warning: {warning.message}", file=sys.stderr)

    try:
        package_version = version("momwire")
    except PackageNotFoundError:
        package_version = "unknown"

    variant = momwire.accelerator_variant
    status = variant if variant is not None else "PURE-PYTHON FALLBACK"
    print(f"MoMWire {package_version} accelerator: {status}")
    if variant is None:
        # A failed gate has to name the reason; the fallback warning only
        # carries the platform hint, not the loader's exception.
        import importlib

        print(f"  momwire: {momwire.__file__}", file=sys.stderr)
        for suffix in ("_avx2", "_sse2", ""):
            try:
                importlib.import_module(f"momwire._accelerators{suffix}")
            except Exception as exc:
                print(
                    f"  import momwire._accelerators{suffix}: {type(exc).__name__}: {exc}",
                    file=sys.stderr,
                )
            else:
                print(f"  import momwire._accelerators{suffix}: OK", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    if "--check-accelerator" in sys.argv[1:]:
        return _check_accelerator()

    from momwire.dropin.nec2c import main as momwire_main

    return momwire_main()


if __name__ == "__main__":
    raise SystemExit(main())
