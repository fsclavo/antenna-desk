# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Error and state-transition paths for template and variant workflows."""

from __future__ import annotations

from dataclasses import replace

import pytest
from main_window_support import use_parameters
from PySide6.QtWidgets import QDialog, QInputDialog, QMessageBox

from antennadesk.domain.antennas.materials import COPPER
from antennadesk.domain.antennas.stacked_yagi import stacked_yagi_parameters
from antennadesk.ui import catalog as catalog_module
from antennadesk.ui import main_window as main_window_module
from antennadesk.ui import project_variants_workflow as variants_workflow
from antennadesk.ui.catalog import CatalogChange
from antennadesk.ui.main_window import MainWindow


def _install_catalog(
    monkeypatch: pytest.MonkeyPatch,
    outcomes: list[tuple[bool, str | None]],
) -> None:
    queue = iter(outcomes)

    class FakeCatalog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs
            self.accepted, self.key = next(queue)

        def exec(self) -> QDialog.DialogCode:
            return QDialog.DialogCode.Accepted if self.accepted else QDialog.DialogCode.Rejected

        def selected_key(self) -> str | None:
            return self.key

    monkeypatch.setattr(main_window_module, "AntennaCatalogDialog", FakeCatalog)


def test_change_template_requires_project_and_save_confirmation(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.change_template()
    assert errors == ["No project is open."]

    _install_catalog(monkeypatch, [(True, "wire_dipole")])
    monkeypatch.setattr(window, "_maybe_save_changes", lambda: False)
    window.change_template()
    assert errors == ["No project is open."]


def test_change_template_cancel_empty_key_and_unknown_selection(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    _install_catalog(
        monkeypatch,
        [
            (False, None),
            (True, None),
            (True, "missing-template"),
        ],
    )
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: pytest.fail("confirmation should not be shown"),
    )

    for _ in range(3):
        window.change_template()

    assert errors == []
    assert window._project is not None
    assert window._dirty is False


def test_change_template_selection_failure_is_reported(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    _install_catalog(monkeypatch, [(True, "wire_dipole")])

    class FailingBasicDialog:
        def __init__(self, *args: object, **kwargs: object) -> None:
            del args, kwargs
            raise RuntimeError("dialog failed")

    monkeypatch.setattr(catalog_module, "BasicAntennaDialog", FailingBasicDialog)
    window.change_template()

    assert errors == ["Invalid design: dialog failed"]
    assert window._project is not None
    assert window._project.designs[0].antenna_type == "wire_dipole"
    assert window._dirty is False


def test_change_template_declined_confirmation_keeps_design(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert window._project is not None
    original = window._project.designs[0].parameters
    replacement = replace(original, total_length_m=21.0)
    _install_catalog(monkeypatch, [(True, "wire_dipole")])
    monkeypatch.setattr(
        variants_workflow,
        "change_template_selection",
        lambda *args: CatalogChange(parameters=replacement),
    )
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.No,
    )

    window.change_template()

    assert window._project.designs[0].parameters == original
    assert window._dirty is False


def test_change_template_apply_failure_is_reported(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    assert window._project is not None
    original = window._project.designs[0].parameters
    replacement = replace(original, total_length_m=21.0)
    _install_catalog(monkeypatch, [(True, "wire_dipole")])
    monkeypatch.setattr(
        variants_workflow,
        "change_template_selection",
        lambda *args: CatalogChange(parameters=replacement),
    )
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    def fail_band_plan(*args: object, **kwargs: object) -> object:
        del args, kwargs
        raise ValueError("bad band plan")

    monkeypatch.setattr(variants_workflow, "default_band_plan", fail_band_plan)
    window.change_template()

    assert errors == ["Invalid design: bad band plan"]
    assert window._project.designs[0].parameters == original
    assert window._dirty is False


def test_change_template_preserves_stacked_yagi_material(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    original = stacked_yagi_parameters(
        frequency_hz=145_000_000.0,
        count=2,
        material=COPPER,
    )
    replacement = stacked_yagi_parameters(
        frequency_hz=145_000_000.0,
        count=3,
    )
    use_parameters(window, original)
    _install_catalog(monkeypatch, [(True, "stacked_yagi")])
    monkeypatch.setattr(
        variants_workflow,
        "change_template_selection",
        lambda *args: CatalogChange(parameters=replacement),
    )
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    window.change_template()

    assert window._project is not None
    updated = window._project.designs[0].parameters
    assert updated.count == 3
    assert updated.material == COPPER
    assert window._dirty is True


def test_change_template_preserves_dual_polarization_yagi_material(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from antennadesk.domain.antennas.dual_polarization_yagi import (
        dual_polarization_yagi_parameters,
    )

    original = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        material=COPPER,
    )
    replacement = dual_polarization_yagi_parameters(
        frequency_hz=145_000_000.0,
        spacing_m=0.06,
    )
    use_parameters(window, original)
    _install_catalog(monkeypatch, [(True, "dual_polarization_yagi")])
    monkeypatch.setattr(
        variants_workflow,
        "change_template_selection",
        lambda *args: CatalogChange(parameters=replacement),
    )
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    window.change_template()

    assert window._project is not None
    updated = window._project.designs[0].parameters
    assert updated.spacing_m == pytest.approx(0.06)
    assert updated.material == COPPER
    assert window._dirty is True


def test_new_antenna_cancel_and_empty_selection(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    selected: list[str] = []
    monkeypatch.setattr(window, "new_antenna_from_key", selected.append)
    _install_catalog(
        monkeypatch,
        [
            (False, None),
            (True, None),
        ],
    )

    window.new_antenna()
    window.new_antenna()

    assert selected == []


def test_new_antenna_from_key_cancel_and_selection_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    selection_calls: list[str] = []

    def record_selection(context: object, key: str) -> None:
        del context
        selection_calls.append(key)
        return None

    monkeypatch.setattr(variants_workflow, "new_antenna_selection", record_selection)
    monkeypatch.setattr(window, "_maybe_save_changes", lambda: False)
    window.new_antenna_from_key("wire_dipole")
    assert selection_calls == []

    monkeypatch.setattr(window, "_maybe_save_changes", lambda: True)

    def fail_selection(context: object, key: str) -> object:
        del context, key
        raise ValueError("selection failed")

    monkeypatch.setattr(variants_workflow, "new_antenna_selection", fail_selection)
    window.new_antenna_from_key("wire_dipole")

    assert errors == ["Invalid design: selection failed"]


def test_new_variant_requires_project_and_valid_dirty_form(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.new_variant()
    assert errors == ["No project is open."]

    def fail_apply() -> object:
        raise ValueError("invalid form")

    monkeypatch.setattr(window, "_form_dirty", True)
    monkeypatch.setattr(window, "_apply_fields", fail_apply)
    window.new_variant()

    assert errors == ["No project is open.", "Invalid design: invalid form"]
    assert window._project is not None
    assert len(window._project.designs) == 1


def test_new_variant_cancel_and_create_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    assert window._project is not None
    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("", False))
    window.new_variant()
    assert errors == []
    assert len(window._project.designs) == 1

    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("   ", True))
    window.new_variant()
    assert errors == ["Invalid design: variant name must not be empty"]
    assert len(window._project.designs) == 1


def test_rename_variant_requires_project_cancel_and_validation_error(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.rename_variant()
    assert errors == ["No project is open."]

    assert window._project is not None
    original_name = window._project.designs[0].name
    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("", False))
    window.rename_variant()
    assert window._project.designs[0].name == original_name

    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("   ", True))
    window.rename_variant()
    assert errors == ["No project is open.", "Invalid design: variant name must not be empty"]
    assert window._project.designs[0].name == original_name


def test_delete_variant_requires_project_last_design_cancel_and_failure(
    window: MainWindow,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    errors: list[str] = []
    monkeypatch.setattr(window, "_show_error", errors.append)
    with monkeypatch.context() as patch:
        patch.setattr(window, "_project", None)
        window.delete_variant()
    assert errors == ["No project is open."]

    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: pytest.fail("confirmation should not be shown"),
    )
    window.delete_variant()
    assert errors == ["No project is open.", "A project must keep at least one design."]
    assert window._project is not None
    assert len(window._project.designs) == 1

    monkeypatch.setattr(QInputDialog, "getText", lambda *args, **kwargs: ("Second", True))
    window.new_variant()
    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.No,
    )
    window.delete_variant()
    assert len(window._project.designs) == 2

    monkeypatch.setattr(
        QMessageBox,
        "question",
        lambda *args, **kwargs: QMessageBox.StandardButton.Yes,
    )

    class FailingDelete:
        def execute(self, command: object) -> object:
            del command
            raise RuntimeError("delete failed")

    monkeypatch.setattr(variants_workflow, "DeleteDesignVariant", FailingDelete)
    window.delete_variant()

    assert errors[-1] == "Invalid design: delete failed"
    assert len(window._project.designs) == 2
    window._dirty = False
