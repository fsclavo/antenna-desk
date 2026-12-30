# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Project creation, naming, examples, and starting-dimension helpers."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QInputDialog

from ..application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from ..domain.antennas.design import AntennaDesignParameters
from ..domain.antennas.dipole import DipoleParameters
from ..domain.antennas.discone import DisconeParameters
from ..domain.antennas.dual_polarization_yagi import (
    DualPolarizationYagiParameters,
)
from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.feed_line import FeedLine
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.moxon import MoxonParameters
from ..domain.antennas.phased_beam import PhasedBeamParameters
from ..domain.antennas.phased_vertical import PhasedVerticalParameters
from ..domain.antennas.quad_beam import QuadBeamParameters
from ..domain.antennas.quagi import QuagiParameters
from ..domain.antennas.stacked_yagi import StackedYagiParameters
from ..domain.antennas.terminated_loop import TerminatedLoopParameters
from ..domain.antennas.trap_yagi import TrapYagiParameters
from ..domain.antennas.trapped_vertical import TrappedVerticalParameters
from ..domain.antennas.vertical import VerticalParameters
from ..domain.antennas.yagi import YagiParameters, nbs_five_element
from ..domain.design.band_plan import BandPlan
from ..domain.simulation.bands import amateur_band_for

if TYPE_CHECKING:
    from .main_window import MainWindow


def _suggested_project_name(
    window: MainWindow,
    parameters: AntennaDesignParameters,
    default_name: str,
) -> str:
    band = amateur_band_for(parameters.frequency_hz)
    return f"{band.name} {default_name}" if band is not None else default_name


def _ask_project_name(
    window: MainWindow,
    default_name: str,
    *,
    dialog_service: type[QInputDialog],
) -> str | None:
    name, accepted = dialog_service.getText(
        window,
        window._translator.t("catalog.title"),
        window._translator.t("field.project_name"),
        text=default_name,
    )
    if not accepted:
        return None
    return name.strip() or default_name


def _create_project_from_parameters(
    window: MainWindow,
    parameters: AntennaDesignParameters,
    *,
    default_name: str,
    feed_line: FeedLine | None = None,
    band_plan: BandPlan | None = None,
    description: str = "",
    ask_name: bool = True,
    project_service: type[CreateDipoleProject],
) -> bool:
    suggested = window._suggested_project_name(parameters, default_name)
    if ask_name:
        name = window._ask_project_name(suggested)
        if name is None:
            return False
    else:
        name = suggested
    try:
        project = project_service().execute(
            CreateDipoleProjectCommand(
                project_name=name,
                variant_name="Initial",
                parameters=parameters,
                description=description,
                band_plan=band_plan,
            )
        )
        if feed_line is not None:
            project = project.with_feed_line(
                feed_line,
                updated_at=project.updated_at,
            )
    except Exception as exc:
        window._show_error(
            window._translator.t("error.invalid_design", message=window._validation_text(exc))
        )
        return False
    window._set_project(project, project.designs[0].id, path=None, dirty=True)
    window._sidebar_tabs.setCurrentWidget(window._design_tab)
    window._mark_starting_dimensions_pristine(parameters)
    return True


def _mark_starting_dimensions_pristine(
    window: MainWindow,
    parameters: AntennaDesignParameters,
) -> None:
    """Mark a newly generated design as eligible for automatic resizing."""

    if isinstance(parameters, QuadBeamParameters):
        window._quad_beam_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, QuagiParameters):
        window._quagi_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, PhasedBeamParameters):
        window._phased_beam_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, TerminatedLoopParameters):
        window._terminated_loop_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, TrappedVerticalParameters):
        window._trapped_vertical_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, EggbeaterParameters):
        window._eggbeater_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, HexbeamParameters):
        window._hexbeam_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, DisconeParameters):
        window._discone_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, TrapYagiParameters):
        window._trap_yagi_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, PhasedVerticalParameters):
        window._phased_vertical_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, YagiParameters):
        window._yagi_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, StackedYagiParameters):
        window._stacked_yagi_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, DualPolarizationYagiParameters):
        window._dual_polarization_yagi_form.mark_starting_dimensions_pristine()
    elif isinstance(parameters, MoxonParameters):
        window._moxon_form.mark_starting_dimensions_pristine()


def open_example(window: MainWindow, kind: str) -> None:
    if not window._maybe_save_changes():
        return
    if kind == "dipole":
        parameters: AntennaDesignParameters = DipoleParameters(
            frequency_hz=7_100_000.0,
            total_length_m=20.0,
            height_m=8.0,
        )
        default_name = "Wire dipole"
    elif kind == "yagi":
        parameters = nbs_five_element(
            frequency_hz=14_100_000.0,
            height_m=10.0,
        )
        default_name = "Yagi"
    elif kind == "vertical":
        parameters = VerticalParameters(
            frequency_hz=14_100_000.0,
            height_m=5.0,
            base_height_m=0.25,
            radial_count=4,
            radial_length_m=2.5,
        )
        default_name = "Vertical"
    else:
        raise ValueError(f"unknown example: {kind}")
    window._create_project_from_parameters(
        parameters,
        default_name=default_name,
        ask_name=False,
    )


def _unique_variant_name(window: MainWindow, base: str) -> str:
    if window._project is None:
        raise ValueError(window._translator.t("error.no_project"))
    names = {design.name for design in window._project.designs}
    if base not in names:
        return base
    index = 2
    while f"{base} {index}" in names:
        index += 1
    return f"{base} {index}"
