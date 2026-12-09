# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""QApplication entry point."""

from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QStandardPaths
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from .. import __version__
from ..application.hybrid_feed import HybridFeedSolver
from ..application.parallelism import MAX_PARALLEL_RUNS
from ..application.ports.antenna_solver import AntennaSolver
from ..application.wilkinson_feed import WilkinsonFeedSolver
from ..domain.projects.project import DesignVariant, Project
from ..domain.simulation.solver import SolverMetadata
from ..domain.simulation.spec import SimulationSpec
from ..persistence.container import ProjectContainerRepository
from ..simulation.momwire.solver import MoMWireSolver
from ..simulation.nec2.export import NecDeckExportMetadata, render_nec_deck
from ..simulation.nec2.solver import Nec2cSolver
from ..simulation.preflight import run_preflight
from .i18n import Translator
from .main_window import MainWindow
from .preferences import (
    FontSizeController,
    QSettingsPreferencesStore,
    SolverPreference,
    resolve_language,
)
from .recent_projects import QSettingsRecentProjectsStore
from .recovery import AutosaveRecovery
from .solver_locator import find_momwire, find_nec2c
from .theme import ThemeController

DESKTOP_FILE_NAME = "antennadesk"


def _configure_application(app: QApplication) -> None:
    app.setApplicationName("AntennaDesk")
    app.setApplicationDisplayName("AntennaDesk")
    app.setOrganizationName("AntennaDesk")
    # Wayland identifies a window by this desktop-file stem, not by WM_CLASS.
    app.setDesktopFileName(DESKTOP_FILE_NAME)
    icon_path = Path(__file__).with_name("resources") / "antennadesk.svg"
    if icon_path.is_file():
        app.setWindowIcon(QIcon(str(icon_path)))


def _export_nec_deck(
    project: Project,
    design: DesignVariant,
    spec: SimulationSpec,
    solver: SolverMetadata | None,
) -> str:
    metadata = NecDeckExportMetadata(
        project_name=project.name,
        design_name=design.name,
        antenna_type=design.antenna_type,
        app_version=__version__,
        solver_name=solver.export_name if solver is not None else None,
        solver_version=solver.version if solver is not None else None,
    )
    return render_nec_deck(design.antenna, spec, metadata)


def _build_solver(preference: SolverPreference) -> AntennaSolver | None:
    if preference is SolverPreference.MOMWIRE:
        executable = find_momwire()
        if executable is None:
            return None
        base: AntennaSolver = MoMWireSolver(
            executable,
            max_parallel_workers=MAX_PARALLEL_RUNS,
            initial_parallel_workers=1,
        )
    else:
        executable = find_nec2c()
        if executable is None:
            return None
        base = Nec2cSolver(executable)
    return HybridFeedSolver(WilkinsonFeedSolver(base))


def main() -> int:
    if any(argument in {"--version", "-V"} for argument in sys.argv[1:]):
        print(__version__)
        return 0

    if "--check-solver" in sys.argv[1:]:
        executable = find_nec2c()
        if executable is None:
            print("nec2c not found", file=sys.stderr)
            return 1
        print(executable)
        return 0

    if "--check-momwire" in sys.argv[1:]:
        executable = find_momwire()
        if executable is None:
            print("MoMWire not found", file=sys.stderr)
            return 1
        print(executable)
        return 0

    app = QApplication(sys.argv)
    _configure_application(app)

    preferences_store = QSettingsPreferencesStore()
    preferences = preferences_store.load()
    font_size_controller = FontSizeController(app.font())
    font_size_controller.apply(preferences.font_size)
    theme_controller = ThemeController()
    # Use one widget style for every theme. Changing QApplication.style() at
    # runtime leaves cached popup metrics from the previous style behind, which
    # can make a QComboBox show scroll arrows with only part of its items.
    if app.style().name().lower() != "fusion":
        app.setStyle("Fusion")
    theme_controller.apply(preferences.theme)

    translator = Translator(resolve_language(preferences.language))
    solver = _build_solver(preferences.solver)
    repository = ProjectContainerRepository()
    app_data = QStandardPaths.writableLocation(
        QStandardPaths.StandardLocation.AppDataLocation
    ) or str(Path.home() / ".antennadesk")
    recovery_directory = Path(app_data) / "recovery"
    window = MainWindow(
        repository,
        solver,
        translator,
        preferences.unit_system,
        preferences=preferences_store,
        recent_projects=QSettingsRecentProjectsStore(),
        recovery=AutosaveRecovery(recovery_directory, repository),
        font_size_controller=font_size_controller,
        language_preference=preferences.language,
        theme_controller=theme_controller,
        solver_factory=lambda path: HybridFeedSolver(WilkinsonFeedSolver(Nec2cSolver(path))),
        solver_provider=_build_solver,
        momwire_available=find_momwire() is not None,
        preflight_runner=run_preflight,
        nec_deck_exporter=_export_nec_deck,
    )
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
