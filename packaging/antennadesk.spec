# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""PyInstaller specification for the AntennaDesk desktop bundle."""

from __future__ import annotations

import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_all, collect_delvewheel_libs_directory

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

# On Windows the compiled extensions import the OpenMP/MSVC runtime DLLs from
# the wheel's momwire.libs directory. PyInstaller collects them there, but the
# frozen process does not resolve an extension's dependencies from that
# subdirectory, so momwire falls back to pure Python (the 0.16.1 Windows
# worker was ~20x slower for this reason). Put the same DLLs beside the .pyd
# files, where the Windows loader looks first. This mirrors MoMWire's own
# eznec_freeze recipe. On other platforms the helper is a no-op.
_delvewheel_datas, momwire_libs = collect_delvewheel_libs_directory("momwire")
momwire_binaries += [(source, "momwire") for source, _dest in momwire_libs]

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
