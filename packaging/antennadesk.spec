# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""PyInstaller specification for the AntennaDesk desktop bundle."""

from __future__ import annotations

import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_all

ROOT = Path(SPECPATH).resolve().parent
SRC = ROOT / "src"

datas = [
    (
        str(SRC / "antennadesk" / "ui" / "resources" / "antennadesk.svg"),
        "antennadesk/ui/resources",
    ),
]

# The optional MoMWire worker is a second executable in the same onedir
# bundle. Both executables share _internal; PyInstaller deduplicates the
# common Python, Qt, NumPy, and SciPy binaries.
momwire_datas, momwire_binaries, momwire_hiddenimports = collect_all("momwire")

analysis = Analysis(
    [str(ROOT / "packaging" / "antennadesk_entry.py")],
    pathex=[str(SRC)],
    binaries=[],
    datas=datas,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(analysis.pure)

exe = EXE(
    pyz,
    analysis.scripts,
    [],
    exclude_binaries=True,
    name="AntennaDesk",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(ROOT / "packaging" / "antennadesk.ico") if sys.platform == "win32" else None,
)

worker_analysis = Analysis(
    [str(ROOT / "packaging" / "momwire_worker_entry.py")],
    pathex=[str(SRC)],
    binaries=momwire_binaries,
    datas=momwire_datas,
    hiddenimports=momwire_hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

worker_pyz = PYZ(worker_analysis.pure)

worker_exe = EXE(
    worker_pyz,
    worker_analysis.scripts,
    [],
    exclude_binaries=True,
    name="momwire-nec2c-bs2",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)

collect = COLLECT(
    exe,
    worker_exe,
    analysis.binaries,
    analysis.datas,
    worker_analysis.binaries,
    worker_analysis.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="AntennaDesk",
)
