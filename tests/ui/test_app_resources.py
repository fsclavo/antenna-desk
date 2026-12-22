# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import runpy
import sys
from pathlib import Path

import pytest
from PySide6.QtGui import QIcon
from pytestqt.qtbot import QtBot

from antennadesk import __version__
from antennadesk.ui.app import DESKTOP_FILE_NAME, _configure_application, main


def test_application_desktop_identity_matches_the_desktop_entry(qapp) -> None:
    previous = qapp.desktopFileName()
    try:
        _configure_application(qapp)
        desktop = Path("packaging/antennadesk.desktop")

        assert qapp.desktopFileName() == "antennadesk"
        assert desktop.stem == DESKTOP_FILE_NAME
    finally:
        qapp.setDesktopFileName(previous)


def test_application_icon_is_a_loadable_resource(qtbot: QtBot) -> None:
    icon_path = Path("src/antennadesk/ui/resources/antennadesk.svg")
    assert icon_path.is_file()
    assert not QIcon(str(icon_path)).isNull()


def test_desktop_entry_points_to_the_gui_script() -> None:
    desktop = Path("packaging/antennadesk.desktop")
    assert desktop.is_file()
    text = desktop.read_text(encoding="utf-8")
    assert "Exec=antennadesk" in text
    assert "Icon=antennadesk" in text


def test_version_flag_prints_the_package_version(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(sys, "argv", ["antennadesk", "--version"])

    assert main() == 0
    assert capsys.readouterr().out.strip() == __version__


def test_check_solver_reports_the_located_executable(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    executable = tmp_path / "nec2c"
    executable.write_text("", encoding="utf-8")
    monkeypatch.setattr("antennadesk.ui.app.find_nec2c", lambda: executable)
    monkeypatch.setattr(sys, "argv", ["antennadesk", "--check-solver"])

    assert main() == 0
    assert capsys.readouterr().out.strip() == str(executable)


def test_check_solver_fails_when_nec2c_is_missing(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr("antennadesk.ui.app.find_nec2c", lambda: None)
    monkeypatch.setattr(sys, "argv", ["antennadesk", "--check-solver"])

    assert main() == 1
    assert "nec2c not found" in capsys.readouterr().err


def test_packaging_inputs_are_present() -> None:
    assert Path("packaging/antennadesk.spec").is_file()
    assert Path("packaging/momwire_worker_entry.py").is_file()
    assert Path("packaging/antennadesk.png").is_file()
    assert Path("packaging/antennadesk.ico").is_file()
    assert Path("packaging/build_appimage.sh").is_file()
    assert Path("packaging/build_deb.sh").is_file()
    assert Path("packaging/build_frozen_bundle.sh").is_file()
    assert Path("packaging/build_windows.ps1").is_file()
    assert Path("packaging/clean_artifacts.sh").is_file()
    assert Path("packaging/sign_artifacts.sh").is_file()
    assert Path("packaging/debian/copyright").is_file()


def test_check_momwire_reports_the_located_worker(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    executable = tmp_path / "momwire-nec2c-bs2"
    executable.write_text("", encoding="utf-8")
    monkeypatch.setattr("antennadesk.ui.app.find_momwire", lambda: executable)
    monkeypatch.setattr(sys, "argv", ["antennadesk", "--check-momwire"])

    assert main() == 0
    assert capsys.readouterr().out.strip() == str(executable)


def test_check_momwire_fails_when_the_worker_is_missing(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr("antennadesk.ui.app.find_momwire", lambda: None)
    monkeypatch.setattr(sys, "argv", ["antennadesk", "--check-momwire"])

    assert main() == 1
    assert "MoMWire not found" in capsys.readouterr().err


def test_module_entrypoint_reports_the_package_version(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(sys, "argv", ["antennadesk", "--version"])

    with pytest.raises(SystemExit) as exc_info:
        runpy.run_module("antennadesk", run_name="__main__")

    assert exc_info.value.code == 0
    assert capsys.readouterr().out.strip() == __version__
