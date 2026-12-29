# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Guard, custom-design, and error paths for applying design fields."""

from __future__ import annotations

import pytest
from main_window_support import use_parameters

from antennadesk.domain.antennas.custom import CustomAntennaParameters
from antennadesk.domain.antennas.load import SeriesLoad
from antennadesk.domain.antennas.transmission_line import TransmissionLine
from antennadesk.ui.main_window import MainWindow
from support.family_factories import PARAMETER_FACTORIES


def test_apply_fields_and_commit_parameters_require_project_and_design(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    assert window._design_id is not None
    design = window._project.designs[0]
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._apply_fields()
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._commit_parameters(
                previous_design=design,
                parameters=design.parameters,
                project_name="Project",
                loads_override=None,
                transmission_lines_override=None,
                attachments_changed=False,
                refresh_attachments=False,
                clear_last_result=False,
            )
    with monkeypatch.context() as patch:
        patch.setattr(window, "_design_id", None)
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._apply_fields()
        with pytest.raises(ValueError, match=r"No project is open\."):
            window._commit_parameters(
                previous_design=design,
                parameters=design.parameters,
                project_name="Project",
                loads_override=None,
                transmission_lines_override=None,
                attachments_changed=False,
                refresh_attachments=False,
                clear_last_result=False,
            )
    window._dirty = False


def test_apply_fields_requires_a_project_name_and_form_binding(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    original_name = window._project.name
    window._project_name.setText("   ")
    with pytest.raises(ValueError, match="project name must not be empty"):
        window._apply_fields()
    window._project_name.setText(original_name)

    with monkeypatch.context() as patch:
        patch.setattr(window, "_form_bindings", {})
        with pytest.raises(TypeError, match="no form binding for"):
            window._apply_fields()
    window._dirty = False


def test_apply_fields_updates_custom_design_attachments(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    custom = PARAMETER_FACTORIES[CustomAntennaParameters]()
    use_parameters(window, custom)
    assert window._project is not None
    assert window._design_id is not None
    load = SeriesLoad("coil", "wire-1", 1.0, inductance_h=12e-6)
    line = TransmissionLine(
        id="line-1",
        start_wire_id="wire-1",
        start_offset_m=0.0,
        end_wire_id="wire-1",
        end_offset_m=5.0,
        characteristic_impedance_ohm=50.0,
        length_m=1.0,
    )
    window._loads = (load,)
    window._transmission_lines = (line,)
    invalidated: list[object] = []
    monkeypatch.setattr(
        window,
        "_invalidate_design_result",
        lambda design_id: invalidated.append(design_id),
    )

    project = window._apply_fields()
    assert window._dirty is True
    window._dirty = False

    updated = project.design_by_id(window._design_id)
    assert updated.antenna.loads == (load,)
    assert updated.antenna.transmission_lines == (line,)
    assert invalidated == [window._design_id]


def test_apply_design_reports_validation_errors(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)

    def fail_apply() -> object:
        raise ValueError("bad fields")

    monkeypatch.setattr(window, "_apply_fields", fail_apply)
    window.apply_design()
    assert errors == ["Invalid design: bad fields"]
    window._dirty = False
