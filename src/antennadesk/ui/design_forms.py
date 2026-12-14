# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Typed bindings between antenna parameter types and their editors."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol, cast

from PySide6.QtWidgets import QScrollArea, QWidget

from ..domain.antennas.design import AntennaDesignParameters


class ParameterForm(Protocol):
    """The common interface a family parameter editor exposes to the window."""

    def parameters(self) -> AntennaDesignParameters:
        """Return the parameters currently represented by the editor."""

    def set_parameters(
        self,
        parameters: AntennaDesignParameters,
        **kwargs: object,
    ) -> None:
        """Populate the editor from a parameter value."""

    def retranslate(self) -> None:
        """Refresh translated labels and help."""

    def set_unit_system(self, unit_system: object) -> None:
        """Rebuild display units without changing the physical values."""


@dataclass(frozen=True, slots=True)
class FormBinding:
    """One editor, its scroll container, and the actions the main window needs."""

    scroll: QWidget
    form: ParameterForm
    set_parameters: Callable[[AntennaDesignParameters], None]
    refresh_attachments_on_apply: bool = True
    clear_last_result_on_apply: bool = False


@dataclass(frozen=True, slots=True)
class FormPanel:
    """One family editor and its shared main-window registration."""

    form: QWidget
    scroll: QScrollArea
    binding: FormBinding
    base_max_width: int


def form_panel(
    scroll: QScrollArea,
    form: QWidget,
    *,
    base_max_width: int,
    reset_sweep: bool = False,
    refresh_attachments_on_apply: bool = True,
    clear_last_result_on_apply: bool = False,
) -> FormPanel:
    """Build the bounded form-panel registration for one family."""

    return FormPanel(
        form=form,
        scroll=scroll,
        binding=form_binding(
            scroll,
            form,
            reset_sweep=reset_sweep,
            refresh_attachments_on_apply=refresh_attachments_on_apply,
            clear_last_result_on_apply=clear_last_result_on_apply,
        ),
        base_max_width=base_max_width,
    )


def form_binding(
    scroll: QWidget,
    form: object,
    *,
    reset_sweep: bool = False,
    refresh_attachments_on_apply: bool = True,
    clear_last_result_on_apply: bool = False,
) -> FormBinding:
    """Bind a concrete editor without leaking its narrow setter type.

    The registry key guarantees the runtime parameter type; this helper keeps
    the heterogeneous editor signatures out of the main-window dispatch.
    """

    protocol = cast(ParameterForm, form)

    def select(parameters: AntennaDesignParameters) -> None:
        if reset_sweep:
            protocol.set_parameters(parameters, reset_sweep=True)
        else:
            protocol.set_parameters(parameters)

    return FormBinding(
        scroll=scroll,
        form=protocol,
        set_parameters=select,
        refresh_attachments_on_apply=refresh_attachments_on_apply,
        clear_last_result_on_apply=clear_last_result_on_apply,
    )
