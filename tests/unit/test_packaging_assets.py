# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Windows installer and release asset integrity (no Windows build required)."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"
NSIS = ROOT / "packaging" / "windows" / "antennadesk.nsi"
BUILD_WINDOWS = ROOT / "packaging" / "build_windows.ps1"


def test_nsis_installer_script_creates_shortcuts_and_uninstaller() -> None:
    text = NSIS.read_text(encoding="utf-8")

    assert "RequestExecutionLevel admin" in text
    assert 'InstallDir "$PROGRAMFILES64\\${APPNAME}"' in text
    assert "OutFile" in text
    assert "File /r" in text
    assert "CreateShortcut" in text
    assert "WriteUninstaller" in text
    assert 'Section "Uninstall"' in text
    assert "AntennaDesk.exe" in text


def test_windows_build_script_builds_zip_and_installer() -> None:
    text = BUILD_WINDOWS.read_text(encoding="utf-8")

    assert "AntennaDesk-$Version-windows-x86_64.zip" in text
    assert "AntennaDesk-$Version-windows-x86_64-setup.exe" in text
    assert "makensis" in text
    assert "/DSRCDIR=" in text
    assert "/DOUTFILE=" in text
    assert "/DICONFILE=" in text
    assert "collect_bundle_licenses.py" in text
    assert "check_bundle_licenses.py" in text
    assert "momwire-nec2c-bs2" in text
    assert "momwire_adapter_smoke.py" in text
    assert "--check-accelerator" in text
    assert "Get-FileHash" in text
    assert "Sign-Binary" in text


def test_release_workflow_builds_and_tests_the_installer() -> None:
    text = (WORKFLOWS / "release.yml").read_text(encoding="utf-8")

    assert "choco install nsis" in text
    assert "Build Windows bundle and installer" in text
    assert "Smoke test Windows installer" in text
    assert "Uninstall.exe" in text
    assert "--check-accelerator" in text
    assert "dist/*-setup.exe" in text
    assert "dist/*-setup.exe.sha256" in text
    assert "Generate wheel and sdist checksums" in text
    assert "dist/*.whl.sha256" in text
    assert "dist/*.tar.gz.sha256" in text


def test_clean_artifacts_removes_the_installer() -> None:
    text = (ROOT / "packaging" / "clean_artifacts.sh").read_text(encoding="utf-8")

    assert "AntennaDesk-*-windows-x86_64-setup.exe" in text
    assert "AntennaDesk-*-windows-x86_64-setup.exe.sha256" in text


def test_documentation_lists_the_windows_installer() -> None:
    release = (ROOT / "docs" / "RELEASE.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    assert "windows-x86_64-setup.exe" in release
    assert "Add/Remove Programs" in release
    assert "windows-x86_64-setup.exe" in readme
    assert "Start Menu" in readme


def test_pyinstaller_spec_builds_the_momwire_worker_in_the_same_bundle() -> None:
    text = (ROOT / "packaging" / "antennadesk.spec").read_text(encoding="utf-8")

    assert 'collect_all("momwire")' in text
    assert 'collect_delvewheel_libs_directory("momwire")' in text
    assert '(source, "momwire")' in text
    assert "momwire_worker_entry.py" in text
    assert 'name="momwire-nec2c-bs2"' in text
    assert "worker_exe" in text
    assert "worker_analysis.binaries" in text


def test_frozen_bundle_script_gates_the_accelerator() -> None:
    text = (ROOT / "packaging" / "build_frozen_bundle.sh").read_text(encoding="utf-8")

    assert "--check-accelerator" in text
    assert "did not load its compiled accelerator" in text


def test_worker_entry_exposes_the_accelerator_gate() -> None:
    text = (ROOT / "packaging" / "momwire_worker_entry.py").read_text(encoding="utf-8")

    assert "--check-accelerator" in text
    assert "accelerator_variant" in text
    assert "PURE-PYTHON FALLBACK" in text


def test_linux_packages_install_the_desktop_entry_and_icons() -> None:
    deb = (ROOT / "packaging" / "build_deb.sh").read_text(encoding="utf-8")
    appimage = (ROOT / "packaging" / "build_appimage.sh").read_text(encoding="utf-8")
    desktop = (ROOT / "packaging" / "antennadesk.desktop").read_text(encoding="utf-8")

    assert "antennadesk.desktop" in deb
    assert "hicolor/scalable/apps/antennadesk.svg" in deb
    assert "hicolor/256x256/apps/antennadesk.png" in deb
    assert "update-desktop-database" in deb
    assert "gtk-update-icon-cache" in deb

    assert "$APP_DIR/antennadesk.desktop" in appimage
    assert "$APP_DIR/antennadesk.svg" in appimage
    assert "$APP_DIR/antennadesk.png" in appimage
    assert "$APP_DIR/.DirIcon" in appimage
    assert "hicolor/256x256/apps/antennadesk.png" in appimage
    assert "$APP_DIR/AppRun" in appimage

    assert "Icon=antennadesk" in desktop
    assert "StartupWMClass=AntennaDesk" in desktop


def test_application_png_is_256_by_256() -> None:
    import struct

    payload = (ROOT / "packaging" / "antennadesk.png").read_bytes()
    assert payload[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", payload[16:24])
    assert (width, height) == (256, 256)
