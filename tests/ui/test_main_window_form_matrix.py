# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Main-window form-registry matrix for every antenna parameter type."""

from __future__ import annotations

from dataclasses import replace
from typing import get_args

from antennadesk.application.use_cases.create_dipole_project import (
    CreateDipoleProject,
    CreateDipoleProjectCommand,
)
from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.design import AntennaDesignParameters, antenna_type_for
from antennadesk.domain.projects.project import Project
from antennadesk.ui.main_window import MainWindow
from support.family_factories import PARAMETER_FACTORIES

PARAMETER_TYPES = get_args(AntennaDesignParameters)


def _family_project() -> Project:
    projects = [
        CreateDipoleProject().execute(
            CreateDipoleProjectCommand(
                project_name=f"{parameter_type.__name__} project",
                variant_name=parameter_type.__name__,
                parameters=PARAMETER_FACTORIES[parameter_type](),
            )
        )
        for parameter_type in PARAMETER_TYPES
    ]
    return replace(
        projects[0],
        name="Family matrix",
        designs=tuple(project.designs[0] for project in projects),
    )


def test_form_bindings_cover_every_non_custom_type(window: MainWindow) -> None:
    expected = set(PARAMETER_TYPES) - {CustomAntennaParameters}
    assert set(window._form_bindings) == expected
    assert set(window._form_registry) == expected
    assert len(window._form_panels) == 32


def test_wire_form_is_shared_by_dipole_folded_dipole_and_loop(window: MainWindow) -> None:
    from antennadesk.domain.antennas.dipole import DipoleParameters
    from antennadesk.domain.antennas.folded_dipole import FoldedDipoleParameters
    from antennadesk.domain.antennas.loop import LoopParameters

    dipole = window._form_bindings[DipoleParameters]
    assert window._form_bindings[FoldedDipoleParameters] is dipole
    assert window._form_bindings[LoopParameters] is dipole


def test_every_parameter_type_selects_and_applies(window: MainWindow) -> None:
    window._autosave_enabled = False
    project = _family_project()
    window._set_project(project, project.designs[0].id, path=None, dirty=False)

    for design in project.designs:
        parameter_type = type(design.parameters)
        label = parameter_type.__name__
        window._select_design(design.id)

        if parameter_type is CustomAntennaParameters:
            assert window._design_stack.currentWidget() is window._custom_panel, (
                f"{label}: custom panel was not selected"
            )
        else:
            binding = window._form_bindings[parameter_type]
            assert window._design_stack.currentWidget() is binding.scroll, (
                f"{label}: wrong editor scroll"
            )
            form_parameters = binding.form.parameters()
            assert type(form_parameters) is parameter_type, (
                f"{label}: form changed the parameter class"
            )
            assert antenna_type_for(form_parameters) == design.antenna_type, (
                f"{label}: form returned the wrong antenna type"
            )

        window._apply_fields()

        assert window._project is not None, f"{label}: apply dropped the project"
        updated = window._project.design_by_id(design.id)
        assert type(updated.parameters) is parameter_type, (
            f"{label}: apply changed the parameter class"
        )
        assert updated.antenna_type == design.antenna_type, (
            f"{label}: apply changed the antenna type"
        )

    window._dirty = False
    window._design_dirty = False
    window._autosave_pending = False
