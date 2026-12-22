# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import runpy
import sys
import warnings
from pathlib import Path

import pytest
from PySide6.QtGui import QIcon
from pytestqt.qtbot import QtBot

from antennadesk import __version__
from antennadesk.application.hybrid_feed import HybridFeedSolver
from antennadesk.domain.projects.project import Project
from antennadesk.domain.simulation.frequency import FrequencyPlan
from antennadesk.domain.simulation.solver import SolverMetadata
from antennadesk.domain.simulation.spec import SimulationSpec
from antennadesk.ui import app as app_module
from antennadesk.ui.app import DESKTOP_FILE_NAME, _configure_application, main
from antennadesk.ui.i18n import Language
from antennadesk.ui.preferences import (
    FontSize,
    LanguagePreference,
    SolverPreference,
    UiPreferences,
)
from antennadesk.ui.theme import ThemePreference
from antennadesk.ui.units import UnitSystem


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


def test_app_module_entrypoint_reports_the_package_version(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(sys, "argv", ["antennadesk.ui.app", "--version"])

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        with pytest.raises(SystemExit) as exc_info:
            runpy.run_module("antennadesk.ui.app", run_name="__main__")

    assert exc_info.value.code == 0
    assert capsys.readouterr().out.strip() == __version__


def test_configure_application_skips_a_missing_icon(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []

    class FakeApp:
        def setApplicationName(self, value: str) -> None:
            del value

        def setApplicationDisplayName(self, value: str) -> None:
            del value

        def setOrganizationName(self, value: str) -> None:
            del value

        def setDesktopFileName(self, value: str) -> None:
            del value

        def setWindowIcon(self, icon: object) -> None:
            calls.append(f"icon:{icon}")

    monkeypatch.setattr(app_module.Path, "is_file", lambda self: False)
    app = FakeApp()
    app_module._configure_application(app)  # type: ignore[arg-type]

    assert calls == []


def test_export_nec_deck_includes_project_design_and_solver_metadata(
    sample_project: Project,
) -> None:
    design = sample_project.designs[0]
    spec = SimulationSpec(frequency_plan=FrequencyPlan.single(design.antenna.design_frequency_hz))

    text = app_module._export_nec_deck(
        sample_project,
        design,
        spec,
        SolverMetadata(name="nec2c", version="1.3.3"),
    )

    assert text.startswith("CM AntennaDesk NEC-2 export\n")
    assert f"CM Project: {sample_project.name}" in text
    assert f"CM Design: {design.name}" in text
    assert "\nCM Solver: nec2c 1.3.3\n" in text

    without_solver = app_module._export_nec_deck(sample_project, design, spec, None)
    assert "\nCM Solver: not selected\n" in without_solver


def test_build_solver_selects_the_configured_adapter_or_returns_none(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    executable = Path("/opt/antenna/nec2c")

    monkeypatch.setattr(app_module, "find_nec2c", lambda: executable)
    solver = app_module._build_solver(SolverPreference.NEC2C)
    assert isinstance(solver, HybridFeedSolver)

    monkeypatch.setattr(app_module, "find_nec2c", lambda: None)
    assert app_module._build_solver(SolverPreference.NEC2C) is None

    monkeypatch.setattr(app_module, "find_momwire", lambda: executable)
    momwire = app_module._build_solver(SolverPreference.MOMWIRE)
    assert isinstance(momwire, HybridFeedSolver)

    monkeypatch.setattr(app_module, "find_momwire", lambda: None)
    assert app_module._build_solver(SolverPreference.MOMWIRE) is None


@pytest.mark.parametrize(
    ("style_name", "app_data"),
    [
        ("macos", "tmp"),
        ("fusion", "tmp"),
        ("macos", ""),
    ],
    ids=["set-fusion", "keep-fusion", "appdata-fallback"],
)
def test_main_wires_the_runtime_and_runs_the_event_loop(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    style_name: str,
    app_data: str,
) -> None:
    created_apps: list[object] = []
    created_stores: list[object] = []
    created_font_controllers: list[object] = []
    created_theme_controllers: list[object] = []
    created_windows: list[object] = []
    created_repositories: list[object] = []
    solver_choices: list[SolverPreference] = []
    solver_sentinel = object()
    preflight_sentinel = object()

    class FakeStyle:
        def name(self) -> str:
            return style_name

    class FakeApp:
        def __init__(self, argv: list[str]) -> None:
            self.argv = argv
            self.styles: list[str] = []
            self.application_name = ""
            self.application_display_name = ""
            self.organization_name = ""
            self.desktop_file = ""
            self.icon: object = None
            created_apps.append(self)

        def setApplicationName(self, value: str) -> None:
            self.application_name = value

        def setApplicationDisplayName(self, value: str) -> None:
            self.application_display_name = value

        def setOrganizationName(self, value: str) -> None:
            self.organization_name = value

        def setDesktopFileName(self, value: str) -> None:
            self.desktop_file = value

        def setWindowIcon(self, icon: object) -> None:
            self.icon = icon

        def style(self) -> FakeStyle:
            return FakeStyle()

        def setStyle(self, value: str) -> None:
            self.styles.append(value)

        def font(self) -> object:
            return object()

        def exec(self) -> int:
            return 17

    class FakePreferencesStore:
        def __init__(self) -> None:
            created_stores.append(self)

        def load(self) -> UiPreferences:
            return UiPreferences(
                font_size=FontSize.LARGE,
                language=LanguagePreference.SPANISH,
                unit_system=UnitSystem.IMPERIAL,
                theme=ThemePreference.DARK,
                solver=SolverPreference.NEC2C,
            )

    class FakeFontSizeController:
        def __init__(self, base_font: object) -> None:
            self.base_font = base_font
            self.applied: list[FontSize] = []
            created_font_controllers.append(self)

        def apply(self, size: FontSize) -> None:
            self.applied.append(size)

    class FakeThemeController:
        def __init__(self) -> None:
            self.applied: list[ThemePreference] = []
            created_theme_controllers.append(self)

        def apply(self, preference: ThemePreference) -> None:
            self.applied.append(preference)

    class FakeRepository:
        def __init__(self) -> None:
            created_repositories.append(self)

    class FakeRecovery:
        def __init__(self, directory: Path, repository: object) -> None:
            self.directory = directory
            self.repository = repository

    class FakeRecentProjects:
        pass

    class FakeWindow:
        def __init__(self, *args: object, **kwargs: object) -> None:
            self.args = args
            self.kwargs = kwargs
            self.shown = False
            created_windows.append(self)

        def show(self) -> None:
            self.shown = True

    class FakeStandardPaths:
        class StandardLocation:
            AppDataLocation = object()

        @staticmethod
        def writableLocation(location: object) -> str:
            del location
            return str(tmp_path / "appdata") if app_data else ""

    def build_solver(preference: SolverPreference) -> object:
        solver_choices.append(preference)
        return solver_sentinel

    monkeypatch.setattr(sys, "argv", ["antennadesk"])
    monkeypatch.setattr(app_module, "QApplication", FakeApp)
    monkeypatch.setattr(app_module, "QIcon", lambda path: f"icon:{path}")
    monkeypatch.setattr(app_module, "QStandardPaths", FakeStandardPaths)
    monkeypatch.setattr(app_module, "QSettingsPreferencesStore", FakePreferencesStore)
    monkeypatch.setattr(app_module, "FontSizeController", FakeFontSizeController)
    monkeypatch.setattr(app_module, "ThemeController", FakeThemeController)
    monkeypatch.setattr(app_module, "resolve_language", lambda preference: Language.SPANISH)
    monkeypatch.setattr(app_module, "_build_solver", build_solver)
    monkeypatch.setattr(app_module, "ProjectContainerRepository", FakeRepository)
    monkeypatch.setattr(app_module, "AutosaveRecovery", FakeRecovery)
    monkeypatch.setattr(app_module, "QSettingsRecentProjectsStore", FakeRecentProjects)
    monkeypatch.setattr(app_module, "MainWindow", FakeWindow)
    monkeypatch.setattr(app_module, "find_momwire", lambda: None)
    monkeypatch.setattr(app_module, "run_preflight", preflight_sentinel)

    assert main() == 17

    app = created_apps[0]
    assert app.application_name == "AntennaDesk"
    assert app.application_display_name == "AntennaDesk"
    assert app.organization_name == "AntennaDesk"
    assert app.desktop_file == DESKTOP_FILE_NAME
    assert str(app.icon).startswith("icon:")
    assert app.styles == (["Fusion"] if style_name != "fusion" else [])
    assert solver_choices == [SolverPreference.NEC2C]

    window = created_windows[0]
    assert window.shown is True
    assert window.args[0] is created_repositories[0]
    assert window.args[1] is solver_sentinel
    assert window.args[2].language is Language.SPANISH
    assert window.args[3] is UnitSystem.IMPERIAL
    assert window.kwargs["preferences"] is created_stores[0]
    assert window.kwargs["font_size_controller"] is created_font_controllers[0]
    assert window.kwargs["theme_controller"] is created_theme_controllers[0]
    assert window.kwargs["language_preference"] is LanguagePreference.SPANISH
    assert window.kwargs["momwire_available"] is False
    assert window.kwargs["preflight_runner"] is preflight_sentinel
    assert window.kwargs["nec_deck_exporter"] is app_module._export_nec_deck
    assert created_font_controllers[0].applied == [FontSize.LARGE]
    assert created_theme_controllers[0].applied == [ThemePreference.DARK]
    expected_recovery = (
        Path(tmp_path) / "appdata" / "recovery"
        if app_data
        else Path.home() / ".antennadesk" / "recovery"
    )
    assert window.kwargs["recovery"].directory == expected_recovery
    assert window.kwargs["recovery"].repository is created_repositories[0]
