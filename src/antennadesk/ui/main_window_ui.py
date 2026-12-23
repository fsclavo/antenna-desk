# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the main-window widget tree, toolbar, menus, and status bar."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QFrame,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QSpinBox,
    QSplitter,
    QStackedWidget,
    QTabWidget,
    QToolBar,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

from ..application.pattern_resolution import PATTERN_STEPS_DEG
from ..application.simulation_specs import DEFAULT_GENERATED_SWEEP_POINTS
from ..domain.antennas.beverage import BeverageParameters
from ..domain.antennas.biquad import BiquadParameters
from ..domain.antennas.cobweb import CobwebParameters
from ..domain.antennas.dipole import DipoleParameters
from ..domain.antennas.discone import DisconeParameters
from ..domain.antennas.dual_polarization_yagi import DualPolarizationYagiParameters
from ..domain.antennas.eggbeater import EggbeaterParameters
from ..domain.antennas.endfed import EndFedParameters
from ..domain.antennas.fan_dipole import FanDipoleParameters
from ..domain.antennas.flower_pot import FlowerPotParameters
from ..domain.antennas.folded_dipole import FoldedDipoleParameters
from ..domain.antennas.hexbeam import HexbeamParameters
from ..domain.antennas.inverted_l import InvertedLParameters
from ..domain.antennas.inverted_v import InvertedVParameters
from ..domain.antennas.j_pole import JPoleParameters
from ..domain.antennas.loaded_dipole import LoadedDipoleParameters
from ..domain.antennas.log_periodic import LogPeriodicParameters
from ..domain.antennas.loop import LoopParameters
from ..domain.antennas.magnetic_loop import MagneticLoopParameters
from ..domain.antennas.moxon import MoxonParameters
from ..domain.antennas.ocfd import OCFDParameters
from ..domain.antennas.phased_beam import PhasedBeamParameters
from ..domain.antennas.phased_vertical import PhasedVerticalParameters
from ..domain.antennas.quad_beam import QuadBeamParameters
from ..domain.antennas.quagi import QuagiParameters
from ..domain.antennas.ringo import RingoParameters
from ..domain.antennas.scv import ScvParameters
from ..domain.antennas.stacked_yagi import StackedYagiParameters
from ..domain.antennas.t2fd import T2FDParameters
from ..domain.antennas.terminated_loop import TerminatedLoopParameters
from ..domain.antennas.transmission_line_doublet import (
    DoubletPreset,
    TransmissionLineDoubletParameters,
)
from ..domain.antennas.trap_dipole import TrapDipoleParameters
from ..domain.antennas.trap_yagi import TrapYagiParameters
from ..domain.antennas.trapped_vertical import TrappedVerticalParameters
from ..domain.antennas.vertical import VerticalParameters
from ..domain.antennas.yagi import YagiParameters
from ..domain.antennas.zepp import ZeppParameters
from ..domain.simulation.spec import (
    DEFAULT_TIMEOUT_S,
    MAX_TIMEOUT_S,
)
from .design_forms import (
    form_panel,
)
from .units import DisplayUnits
from .widgets.beverage_form import BeverageForm
from .widgets.biquad_form import BiquadForm
from .widgets.cobweb_form import CobwebForm
from .widgets.dipole_form import DipoleForm
from .widgets.discone_form import DisconeForm
from .widgets.dual_polarization_yagi_form import DualPolarizationYagiForm
from .widgets.eggbeater_form import EggbeaterForm
from .widgets.endfed_form import EndFedForm
from .widgets.fan_dipole_form import FanDipoleForm
from .widgets.feed_matching_summary import FeedMatchingSummary
from .widgets.flower_pot_form import FlowerPotForm
from .widgets.geometry_view import (
    GeometryView,
    GeometryViewMode,
)
from .widgets.hexbeam_form import HexbeamForm
from .widgets.inverted_l_form import InvertedLForm
from .widgets.inverted_v_form import InvertedVForm
from .widgets.j_pole_form import JPoleForm
from .widgets.loaded_dipole_form import LoadedDipoleForm
from .widgets.log_periodic_form import LogPeriodicForm
from .widgets.magnetic_loop_form import MagneticLoopForm
from .widgets.moxon_form import MoxonForm
from .widgets.ocfd_form import OCFDForm
from .widgets.phased_beam_form import PhasedBeamForm
from .widgets.phased_vertical_form import PhasedVerticalForm
from .widgets.quad_beam_form import QuadBeamForm
from .widgets.quagi_form import QuagiForm
from .widgets.results_view import ResultsView
from .widgets.ringo_form import RingoForm
from .widgets.scv_form import ScvForm
from .widgets.stacked_yagi_form import StackedYagiForm
from .widgets.start_page import StartPage
from .widgets.t2fd_form import T2FDForm
from .widgets.task_progress import TaskProgressBar
from .widgets.terminated_loop_form import TerminatedLoopForm
from .widgets.transmission_line_doublet_form import TransmissionLineDoubletForm
from .widgets.trap_dipole_form import TrapDipoleForm
from .widgets.trap_yagi_form import TrapYagiForm
from .widgets.trapped_vertical_form import TrappedVerticalForm
from .widgets.vertical_form import VerticalForm
from .widgets.workflow_panel import NextStepPanel
from .widgets.yagi_form import YagiForm
from .widgets.zepp_form import ZeppForm
from .workflow import WorkflowMode

if TYPE_CHECKING:
    from .main_window import MainWindow

_GEOMETRY_COLLAPSED_HEIGHT = 26


def build_main_window_ui(window: MainWindow) -> None:
    """Build the complete main-window UI onto ``window`` in place."""

    # UX83: 1366x768 is a common laptop panel, including 125-150% display
    # scaling (about 911x512 logical pixels). Keep the splitter content
    # shrinkable so the toolbar, apply/provenance controls, and status bar
    # stay reachable without a required 1080p display.
    window.setMinimumSize(880, 460)

    window._form = DipoleForm(window._translator, window._unit_system)
    window._form.changed.connect(window._on_form_changed)
    window._form.change_template_requested.connect(lambda: window.change_template())
    window._form_scroll = QScrollArea(window)
    form_scroll = window._form_scroll
    form_scroll.setWidgetResizable(True)
    form_scroll.setWidget(window._form)
    form_scroll.setMinimumWidth(340)
    form_scroll.setMaximumWidth(480)
    window._ocfd_form = OCFDForm(window._translator, window._unit_system, parent=window)
    window._ocfd_form.changed.connect(window._on_form_changed)
    window._ocfd_scroll = QScrollArea(window)
    window._ocfd_scroll.setWidgetResizable(True)
    window._ocfd_scroll.setWidget(window._ocfd_form)
    window._ocfd_scroll.setMinimumWidth(340)
    window._ocfd_scroll.setMaximumWidth(480)

    window._vertical_form = VerticalForm(window._translator, window._unit_system, parent=window)
    window._vertical_form.changed.connect(window._on_form_changed)
    window._vertical_scroll = QScrollArea(window)
    window._vertical_scroll.setWidgetResizable(True)
    window._vertical_scroll.setWidget(window._vertical_form)
    window._vertical_scroll.setMinimumWidth(340)
    window._vertical_scroll.setMaximumWidth(480)

    window._inverted_v_form = InvertedVForm(window._translator, window._unit_system, parent=window)
    window._inverted_v_form.changed.connect(window._on_form_changed)
    window._inverted_v_scroll = QScrollArea(window)
    window._inverted_v_scroll.setWidgetResizable(True)
    window._inverted_v_scroll.setWidget(window._inverted_v_form)
    window._inverted_v_scroll.setMinimumWidth(340)
    window._inverted_v_scroll.setMaximumWidth(480)

    window._inverted_l_form = InvertedLForm(window._translator, window._unit_system, parent=window)
    window._inverted_l_form.changed.connect(window._on_form_changed)
    window._inverted_l_scroll = QScrollArea(window)
    window._inverted_l_scroll.setWidgetResizable(True)
    window._inverted_l_scroll.setWidget(window._inverted_l_form)
    window._inverted_l_scroll.setMinimumWidth(340)
    window._inverted_l_scroll.setMaximumWidth(480)

    window._magnetic_loop_form = MagneticLoopForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._magnetic_loop_form.changed.connect(window._on_form_changed)
    window._magnetic_loop_scroll = QScrollArea(window)
    window._magnetic_loop_scroll.setWidgetResizable(True)
    window._magnetic_loop_scroll.setWidget(window._magnetic_loop_form)
    window._magnetic_loop_scroll.setMinimumWidth(340)
    window._magnetic_loop_scroll.setMaximumWidth(480)

    window._yagi_form = YagiForm(window._translator, window._unit_system, parent=window)
    window._yagi_form.changed.connect(window._on_form_changed)
    window._yagi_scroll = QScrollArea(window)
    window._yagi_scroll.setWidgetResizable(True)
    window._yagi_scroll.setWidget(window._yagi_form)
    window._yagi_scroll.setMinimumWidth(340)
    window._yagi_scroll.setMaximumWidth(520)

    window._stacked_yagi_form = StackedYagiForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._stacked_yagi_form.changed.connect(window._on_form_changed)
    window._stacked_yagi_scroll = QScrollArea(window)
    window._stacked_yagi_scroll.setWidgetResizable(True)
    window._stacked_yagi_scroll.setWidget(window._stacked_yagi_form)
    window._stacked_yagi_scroll.setMinimumWidth(340)
    window._stacked_yagi_scroll.setMaximumWidth(560)

    window._dual_polarization_yagi_form = DualPolarizationYagiForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._dual_polarization_yagi_form.changed.connect(window._on_form_changed)
    window._dual_polarization_yagi_scroll = QScrollArea(window)
    window._dual_polarization_yagi_scroll.setWidgetResizable(True)
    window._dual_polarization_yagi_scroll.setWidget(window._dual_polarization_yagi_form)
    window._dual_polarization_yagi_scroll.setMinimumWidth(340)
    window._dual_polarization_yagi_scroll.setMaximumWidth(560)

    window._moxon_form = MoxonForm(window._translator, window._unit_system, parent=window)
    window._moxon_form.changed.connect(window._on_form_changed)
    window._moxon_scroll = QScrollArea(window)
    window._moxon_scroll.setWidgetResizable(True)
    window._moxon_scroll.setWidget(window._moxon_form)
    window._moxon_scroll.setMinimumWidth(340)
    window._moxon_scroll.setMaximumWidth(480)

    window._fan_dipole_form = FanDipoleForm(window._translator, window._unit_system, parent=window)
    window._fan_dipole_form.changed.connect(window._on_form_changed)
    window._fan_dipole_scroll = QScrollArea(window)
    window._fan_dipole_scroll.setWidgetResizable(True)
    window._fan_dipole_scroll.setWidget(window._fan_dipole_form)
    window._fan_dipole_scroll.setMinimumWidth(340)
    window._fan_dipole_scroll.setMaximumWidth(480)

    window._trap_dipole_form = TrapDipoleForm(
        window._translator, window._unit_system, parent=window
    )
    window._trap_dipole_form.changed.connect(window._on_form_changed)
    window._trap_dipole_scroll = QScrollArea(window)
    window._trap_dipole_scroll.setWidgetResizable(True)
    window._trap_dipole_scroll.setWidget(window._trap_dipole_form)
    window._trap_dipole_scroll.setMinimumWidth(340)
    window._trap_dipole_scroll.setMaximumWidth(500)

    window._t2fd_form = T2FDForm(window._translator, window._unit_system, parent=window)
    window._t2fd_form.changed.connect(window._on_form_changed)
    window._t2fd_scroll = QScrollArea(window)
    window._t2fd_scroll.setWidgetResizable(True)
    window._t2fd_scroll.setWidget(window._t2fd_form)
    window._t2fd_scroll.setMinimumWidth(340)
    window._t2fd_scroll.setMaximumWidth(500)

    window._endfed_form = EndFedForm(window._translator, window._unit_system, parent=window)
    window._endfed_form.changed.connect(window._on_form_changed)
    window._endfed_form.matching_network_edit_requested.connect(window.configure_matching_network)
    window._endfed_form.matching_network_remove_requested.connect(window.remove_matching_network)
    window._endfed_form.design_matching_network_requested.connect(
        window._design_endfed_matching_network
    )
    window._endfed_scroll = QScrollArea(window)
    window._endfed_scroll.setWidgetResizable(True)
    window._endfed_scroll.setWidget(window._endfed_form)
    window._endfed_scroll.setMinimumWidth(340)
    window._endfed_scroll.setMaximumWidth(480)

    window._j_pole_form = JPoleForm(window._translator, window._unit_system, parent=window)
    window._j_pole_form.changed.connect(window._on_form_changed)
    window._j_pole_scroll = QScrollArea(window)
    window._j_pole_scroll.setWidgetResizable(True)
    window._j_pole_scroll.setWidget(window._j_pole_form)
    window._j_pole_scroll.setMinimumWidth(340)
    window._j_pole_scroll.setMaximumWidth(480)

    window._ringo_form = RingoForm(window._translator, window._unit_system, parent=window)
    window._ringo_form.changed.connect(window._on_form_changed)
    window._ringo_scroll = QScrollArea(window)
    window._ringo_scroll.setWidgetResizable(True)
    window._ringo_scroll.setWidget(window._ringo_form)
    window._ringo_scroll.setMinimumWidth(340)
    window._ringo_scroll.setMaximumWidth(480)

    window._flower_pot_form = FlowerPotForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._flower_pot_form.changed.connect(window._on_form_changed)
    window._flower_pot_scroll = QScrollArea(window)
    window._flower_pot_scroll.setWidgetResizable(True)
    window._flower_pot_scroll.setWidget(window._flower_pot_form)
    window._flower_pot_scroll.setMinimumWidth(340)
    window._flower_pot_scroll.setMaximumWidth(480)

    window._cobweb_form = CobwebForm(window._translator, window._unit_system, parent=window)
    window._cobweb_form.changed.connect(window._on_form_changed)
    window._cobweb_form.active_band_changed.connect(window._on_cobweb_active_band_changed)
    window._cobweb_scroll = QScrollArea(window)
    window._cobweb_scroll.setWidgetResizable(True)
    window._cobweb_scroll.setWidget(window._cobweb_form)
    window._cobweb_scroll.setMinimumWidth(480)
    window._cobweb_scroll.setMaximumWidth(680)

    window._scv_form = ScvForm(window._translator, window._unit_system, parent=window)
    window._scv_form.changed.connect(window._on_form_changed)
    window._scv_scroll = QScrollArea(window)
    window._scv_scroll.setWidgetResizable(True)
    window._scv_scroll.setWidget(window._scv_form)
    window._scv_scroll.setMinimumWidth(340)
    window._scv_scroll.setMaximumWidth(480)

    window._biquad_form = BiquadForm(window._translator, window._unit_system, parent=window)
    window._biquad_form.changed.connect(window._on_form_changed)
    window._biquad_scroll = QScrollArea(window)
    window._biquad_scroll.setWidgetResizable(True)
    window._biquad_scroll.setWidget(window._biquad_form)
    window._biquad_scroll.setMinimumWidth(340)
    window._biquad_scroll.setMaximumWidth(480)

    window._beverage_form = BeverageForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._beverage_form.changed.connect(window._on_form_changed)
    window._beverage_scroll = QScrollArea(window)
    window._beverage_scroll.setWidgetResizable(True)
    window._beverage_scroll.setWidget(window._beverage_form)
    window._beverage_scroll.setMinimumWidth(340)
    window._beverage_scroll.setMaximumWidth(480)

    window._loaded_dipole_form = LoadedDipoleForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._loaded_dipole_form.changed.connect(window._on_form_changed)
    window._loaded_dipole_scroll = QScrollArea(window)
    window._loaded_dipole_scroll.setWidgetResizable(True)
    window._loaded_dipole_scroll.setWidget(window._loaded_dipole_form)
    window._loaded_dipole_scroll.setMinimumWidth(340)
    window._loaded_dipole_scroll.setMaximumWidth(480)

    window._phased_vertical_form = PhasedVerticalForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._phased_vertical_form.changed.connect(window._on_form_changed)
    window._phased_vertical_scroll = QScrollArea(window)
    window._phased_vertical_scroll.setWidgetResizable(True)
    window._phased_vertical_scroll.setWidget(window._phased_vertical_form)
    window._phased_vertical_scroll.setMinimumWidth(340)
    window._phased_vertical_scroll.setMaximumWidth(480)

    window._quad_beam_form = QuadBeamForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._quad_beam_form.changed.connect(window._on_form_changed)
    window._quad_beam_scroll = QScrollArea(window)
    window._quad_beam_scroll.setWidgetResizable(True)
    window._quad_beam_scroll.setWidget(window._quad_beam_form)
    window._quad_beam_scroll.setMinimumWidth(340)
    window._quad_beam_scroll.setMaximumWidth(480)

    window._quagi_form = QuagiForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._quagi_form.changed.connect(window._on_form_changed)
    window._quagi_scroll = QScrollArea(window)
    window._quagi_scroll.setWidgetResizable(True)
    window._quagi_scroll.setWidget(window._quagi_form)
    window._quagi_scroll.setMinimumWidth(340)
    window._quagi_scroll.setMaximumWidth(520)

    window._phased_beam_form = PhasedBeamForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._phased_beam_form.changed.connect(window._on_form_changed)
    window._phased_beam_scroll = QScrollArea(window)
    window._phased_beam_scroll.setWidgetResizable(True)
    window._phased_beam_scroll.setWidget(window._phased_beam_form)
    window._phased_beam_scroll.setMinimumWidth(340)
    window._phased_beam_scroll.setMaximumWidth(520)

    window._terminated_loop_form = TerminatedLoopForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._terminated_loop_form.changed.connect(window._on_form_changed)
    window._terminated_loop_scroll = QScrollArea(window)
    window._terminated_loop_scroll.setWidgetResizable(True)
    window._terminated_loop_scroll.setWidget(window._terminated_loop_form)
    window._terminated_loop_scroll.setMinimumWidth(340)
    window._terminated_loop_scroll.setMaximumWidth(520)

    window._eggbeater_form = EggbeaterForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._eggbeater_form.changed.connect(window._on_form_changed)
    window._eggbeater_scroll = QScrollArea(window)
    window._eggbeater_scroll.setWidgetResizable(True)
    window._eggbeater_scroll.setWidget(window._eggbeater_form)
    window._eggbeater_scroll.setMinimumWidth(340)
    window._eggbeater_scroll.setMaximumWidth(520)

    window._trapped_vertical_form = TrappedVerticalForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._trapped_vertical_form.changed.connect(window._on_form_changed)
    window._trapped_vertical_scroll = QScrollArea(window)
    window._trapped_vertical_scroll.setWidgetResizable(True)
    window._trapped_vertical_scroll.setWidget(window._trapped_vertical_form)
    window._trapped_vertical_scroll.setMinimumWidth(340)
    window._trapped_vertical_scroll.setMaximumWidth(560)

    window._log_periodic_form = LogPeriodicForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._log_periodic_form.changed.connect(window._on_form_changed)
    window._log_periodic_scroll = QScrollArea(window)
    window._log_periodic_scroll.setWidgetResizable(True)
    window._log_periodic_scroll.setWidget(window._log_periodic_form)
    window._log_periodic_scroll.setMinimumWidth(340)
    window._log_periodic_scroll.setMaximumWidth(520)

    window._discone_form = DisconeForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._discone_form.changed.connect(window._on_form_changed)
    window._discone_scroll = QScrollArea(window)
    window._discone_scroll.setWidgetResizable(True)
    window._discone_scroll.setWidget(window._discone_form)
    window._discone_scroll.setMinimumWidth(340)
    window._discone_scroll.setMaximumWidth(480)

    window._trap_yagi_form = TrapYagiForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._trap_yagi_form.changed.connect(window._on_form_changed)
    window._trap_yagi_scroll = QScrollArea(window)
    window._trap_yagi_scroll.setWidgetResizable(True)
    window._trap_yagi_scroll.setWidget(window._trap_yagi_form)
    window._trap_yagi_scroll.setMinimumWidth(340)
    window._trap_yagi_scroll.setMaximumWidth(520)

    window._hexbeam_form = HexbeamForm(
        window._translator,
        window._unit_system,
        parent=window,
    )
    window._hexbeam_form.changed.connect(window._on_form_changed)
    window._hexbeam_form.active_band_changed.connect(window._on_hexbeam_active_band_changed)
    window._hexbeam_scroll = QScrollArea(window)
    window._hexbeam_scroll.setWidgetResizable(True)
    window._hexbeam_scroll.setWidget(window._hexbeam_form)
    window._hexbeam_scroll.setMinimumWidth(340)
    window._hexbeam_scroll.setMaximumWidth(520)

    window._doublet_form = TransmissionLineDoubletForm(
        window._translator,
        window._unit_system,
        parent=window,
        preset=DoubletPreset.G5RV,
    )
    window._doublet_form.changed.connect(window._on_form_changed)
    window._doublet_scroll = QScrollArea(window)
    window._doublet_scroll.setWidgetResizable(True)
    window._doublet_scroll.setWidget(window._doublet_form)
    window._doublet_scroll.setMinimumWidth(340)
    window._doublet_scroll.setMaximumWidth(480)

    window._zepp_form = ZeppForm(window._translator, window._unit_system, parent=window)
    window._zepp_form.changed.connect(window._on_form_changed)
    window._zepp_scroll = QScrollArea(window)
    window._zepp_scroll.setWidgetResizable(True)
    window._zepp_scroll.setWidget(window._zepp_form)
    window._zepp_scroll.setMinimumWidth(340)
    window._zepp_scroll.setMaximumWidth(480)

    dipole_panel = form_panel(
        window._form_scroll,
        window._form,
        base_max_width=480,
        reset_sweep=True,
        refresh_attachments_on_apply=False,
        clear_last_result_on_apply=True,
    )
    panels = (
        dipole_panel,
        form_panel(window._ocfd_scroll, window._ocfd_form, base_max_width=480),
        form_panel(
            window._vertical_scroll,
            window._vertical_form,
            base_max_width=480,
        ),
        form_panel(
            window._inverted_v_scroll,
            window._inverted_v_form,
            base_max_width=480,
        ),
        form_panel(
            window._inverted_l_scroll,
            window._inverted_l_form,
            base_max_width=480,
        ),
        form_panel(
            window._magnetic_loop_scroll,
            window._magnetic_loop_form,
            base_max_width=480,
        ),
        form_panel(window._yagi_scroll, window._yagi_form, base_max_width=520),
        form_panel(
            window._stacked_yagi_scroll,
            window._stacked_yagi_form,
            base_max_width=560,
        ),
        form_panel(
            window._dual_polarization_yagi_scroll,
            window._dual_polarization_yagi_form,
            base_max_width=560,
        ),
        form_panel(window._moxon_scroll, window._moxon_form, base_max_width=480),
        form_panel(
            window._fan_dipole_scroll,
            window._fan_dipole_form,
            base_max_width=480,
        ),
        form_panel(
            window._trap_dipole_scroll,
            window._trap_dipole_form,
            base_max_width=500,
        ),
        form_panel(window._t2fd_scroll, window._t2fd_form, base_max_width=500),
        form_panel(window._endfed_scroll, window._endfed_form, base_max_width=480),
        form_panel(window._j_pole_scroll, window._j_pole_form, base_max_width=480),
        form_panel(window._ringo_scroll, window._ringo_form, base_max_width=480),
        form_panel(
            window._flower_pot_scroll,
            window._flower_pot_form,
            base_max_width=480,
        ),
        form_panel(window._cobweb_scroll, window._cobweb_form, base_max_width=640),
        form_panel(window._scv_scroll, window._scv_form, base_max_width=480),
        form_panel(window._biquad_scroll, window._biquad_form, base_max_width=480),
        form_panel(
            window._beverage_scroll,
            window._beverage_form,
            base_max_width=480,
        ),
        form_panel(
            window._loaded_dipole_scroll,
            window._loaded_dipole_form,
            base_max_width=480,
        ),
        form_panel(
            window._phased_vertical_scroll,
            window._phased_vertical_form,
            base_max_width=480,
        ),
        form_panel(
            window._quad_beam_scroll,
            window._quad_beam_form,
            base_max_width=480,
        ),
        form_panel(
            window._log_periodic_scroll,
            window._log_periodic_form,
            base_max_width=520,
        ),
        form_panel(
            window._discone_scroll,
            window._discone_form,
            base_max_width=480,
        ),
        form_panel(
            window._trap_yagi_scroll,
            window._trap_yagi_form,
            base_max_width=520,
        ),
        form_panel(
            window._hexbeam_scroll,
            window._hexbeam_form,
            base_max_width=520,
        ),
        form_panel(
            window._doublet_scroll,
            window._doublet_form,
            base_max_width=480,
        ),
        form_panel(window._zepp_scroll, window._zepp_form, base_max_width=480),
        form_panel(window._quagi_scroll, window._quagi_form, base_max_width=520),
        form_panel(
            window._phased_beam_scroll,
            window._phased_beam_form,
            base_max_width=520,
        ),
        form_panel(
            window._terminated_loop_scroll,
            window._terminated_loop_form,
            base_max_width=520,
        ),
        form_panel(
            window._trapped_vertical_scroll,
            window._trapped_vertical_form,
            base_max_width=560,
        ),
        form_panel(
            window._eggbeater_scroll,
            window._eggbeater_form,
            base_max_width=520,
        ),
    )
    window._form_panels = panels
    window._form_registry = {
        DipoleParameters: dipole_panel,
        FoldedDipoleParameters: dipole_panel,
        LoopParameters: dipole_panel,
        OCFDParameters: panels[1],
        VerticalParameters: panels[2],
        InvertedVParameters: panels[3],
        InvertedLParameters: panels[4],
        MagneticLoopParameters: panels[5],
        YagiParameters: panels[6],
        StackedYagiParameters: panels[7],
        DualPolarizationYagiParameters: panels[8],
        MoxonParameters: panels[9],
        FanDipoleParameters: panels[10],
        TrapDipoleParameters: panels[11],
        T2FDParameters: panels[12],
        EndFedParameters: panels[13],
        JPoleParameters: panels[14],
        RingoParameters: panels[15],
        FlowerPotParameters: panels[16],
        CobwebParameters: panels[17],
        ScvParameters: panels[18],
        BiquadParameters: panels[19],
        BeverageParameters: panels[20],
        LoadedDipoleParameters: panels[21],
        PhasedVerticalParameters: panels[22],
        QuadBeamParameters: panels[23],
        LogPeriodicParameters: panels[24],
        DisconeParameters: panels[25],
        TrapYagiParameters: panels[26],
        HexbeamParameters: panels[27],
        TransmissionLineDoubletParameters: panels[28],
        ZeppParameters: panels[29],
        QuagiParameters: panels[30],
        PhasedBeamParameters: panels[31],
        TerminatedLoopParameters: panels[32],
        TrappedVerticalParameters: panels[33],
        EggbeaterParameters: panels[34],
    }
    window._update_form_panel_widths()
    window._form_bindings = window._build_form_bindings()

    window._sweep_group = QGroupBox(window)
    window._sweep_group.setTitle(window._translator.t("sweep.group_title"))
    window._sweep_mode_label = QLabel(window._sweep_group)
    window._sweep_mode_label.setObjectName("sweep.mode")
    window._sweep_mode = QComboBox(window._sweep_group)
    window._sweep_mode.addItem(window._translator.t("sweep.auto"), None)
    window._sweep_mode.addItem(window._translator.t("sweep.custom"), "custom")
    window._sweep_mode.currentIndexChanged.connect(window._on_sweep_mode_changed)
    window._sweep_start_label = QLabel(window._sweep_group)
    window._sweep_start_label.setObjectName("field.sweep_start")
    window._sweep_start = QDoubleSpinBox(window._sweep_group)
    window._sweep_start.setRange(0.1, 100_000.0)
    window._sweep_start.setDecimals(6)
    window._sweep_start.setSuffix(" MHz")
    window._sweep_start.setValue(7.0)
    window._sweep_stop_label = QLabel(window._sweep_group)
    window._sweep_stop_label.setObjectName("field.sweep_stop")
    window._sweep_stop = QDoubleSpinBox(window._sweep_group)
    window._sweep_stop.setRange(0.1, 100_000.0)
    window._sweep_stop.setDecimals(6)
    window._sweep_stop.setSuffix(" MHz")
    window._sweep_stop.setValue(7.3)
    window._sweep_points_label = QLabel(window._sweep_group)
    window._sweep_points_label.setObjectName("field.sweep_points")
    window._sweep_points = QSpinBox(window._sweep_group)
    window._sweep_points.setRange(2, 10_000)
    window._sweep_points.setValue(DEFAULT_GENERATED_SWEEP_POINTS)
    sweep_layout = QFormLayout(window._sweep_group)
    window._sweep_layout = sweep_layout
    sweep_layout.addRow(window._sweep_mode_label, window._sweep_mode)
    sweep_layout.addRow(window._sweep_start_label, window._sweep_start)
    sweep_layout.addRow(window._sweep_stop_label, window._sweep_stop)
    sweep_layout.addRow(window._sweep_points_label, window._sweep_points)
    window._sweep_hint = QLabel(window._sweep_group)
    window._sweep_hint.setWordWrap(True)
    window._sweep_hint.setStyleSheet("font-style: italic;")
    sweep_layout.addRow(window._sweep_hint)
    window._update_sweep_controls()

    window._pattern_group = QGroupBox(window)
    window._pattern_group.setTitle(window._translator.t("pattern.settings_title"))
    window._custom_pattern_label = QLabel(
        window._translator.t("custom.pattern_resolution"),
        window._pattern_group,
    )
    window._custom_pattern_label.setObjectName("custom.pattern_resolution")
    window._custom_pattern_resolution = QComboBox(window._pattern_group)
    window._custom_pattern_resolution.addItem(window._translator.t("custom.pattern_auto"), None)
    for step in PATTERN_STEPS_DEG:
        window._custom_pattern_resolution.addItem(f"{step:g}°", step)
    window._custom_pattern_resolution.setCurrentIndex(
        window._custom_pattern_resolution.findData(window._custom_run_pattern_step_deg)
    )
    window._custom_pattern_resolution.currentIndexChanged.connect(window._custom_pattern_changed)
    window._custom_pattern_frequency_label = QLabel(
        window._translator.t("custom.pattern_frequencies"),
        window._pattern_group,
    )
    window._custom_pattern_frequency_label.setObjectName("custom.pattern_frequencies")
    window._custom_pattern_frequency_mode = QComboBox(window._pattern_group)
    window._custom_pattern_frequency_mode.addItem(
        window._translator.t("custom.pattern_frequencies_auto"),
        None,
    )
    for count in (5, 9, 13, 17, 21):
        window._custom_pattern_frequency_mode.addItem(
            window._translator.t("custom.pattern_frequencies_option", count=count),
            count,
        )
    window._custom_pattern_frequency_mode.setCurrentIndex(
        window._custom_pattern_frequency_mode.findData(window._custom_pattern_frequency_count)
    )
    window._custom_pattern_frequency_mode.currentIndexChanged.connect(
        window._custom_pattern_frequency_changed
    )
    window._custom_pattern_status = QLabel(window._pattern_group)
    window._custom_pattern_status.setWordWrap(True)
    pattern_layout = QFormLayout(window._pattern_group)
    window._custom_pattern_layout = pattern_layout
    pattern_layout.addRow(
        window._custom_pattern_label,
        window._custom_pattern_resolution,
    )
    pattern_layout.addRow(
        window._custom_pattern_frequency_label,
        window._custom_pattern_frequency_mode,
    )
    pattern_layout.addRow(window._custom_pattern_status)

    window._band_group = QGroupBox(window)
    window._band_group.setTitle(window._translator.t("band.group_title"))
    window._band_plan_label = QLabel(window._band_group)
    window._band_plan_label.setWordWrap(True)
    window._analyze_bands_button = QPushButton(window._band_group)
    window._analyze_bands_button.clicked.connect(lambda: window.analyze_bands())
    band_layout = QHBoxLayout(window._band_group)
    band_layout.addWidget(window._band_plan_label, 1)
    band_layout.addWidget(window._analyze_bands_button)

    window._solver_group = QGroupBox(window)
    window._solver_timeout_label = QLabel(window._solver_group)
    window._solver_timeout = QSpinBox(window._solver_group)
    window._solver_timeout.setRange(10, int(MAX_TIMEOUT_S))
    window._solver_timeout.setSuffix(" s")
    window._solver_timeout.setValue(int(DEFAULT_TIMEOUT_S))
    window._solver_timeout_hint = QLabel(window._solver_group)
    window._solver_timeout_hint.setWordWrap(True)
    solver_layout = QFormLayout(window._solver_group)
    solver_layout.addRow(window._solver_timeout_label, window._solver_timeout)
    solver_layout.addRow(window._solver_timeout_hint)

    window._advanced_body = QWidget(window)
    advanced_layout = QVBoxLayout(window._advanced_body)
    advanced_layout.setContentsMargins(0, 0, 0, 0)
    advanced_layout.addWidget(window._solver_group)
    advanced_layout.addWidget(window._sweep_group)
    advanced_layout.addWidget(window._pattern_group)
    advanced_layout.addWidget(window._band_group)
    advanced_layout.addStretch(1)

    window._custom_panel = QWidget(window)
    custom_layout = QVBoxLayout(window._custom_panel)
    window._custom_title = QLabel(window._custom_panel)
    window._custom_title.setStyleSheet("font-weight: bold;")
    window._custom_summary = QLabel(window._custom_panel)
    window._custom_summary.setWordWrap(True)
    window._custom_family = QLabel(window._custom_panel)
    window._custom_family.setWordWrap(True)
    window._custom_generator = QLabel(window._custom_panel)
    window._custom_generator.setWordWrap(True)
    window._custom_generator.setStyleSheet("font-style: italic;")
    window._custom_edit = QPushButton(window._custom_panel)
    window._custom_edit.clicked.connect(lambda: window.edit_custom_wires())
    window._custom_generator_edit = QPushButton(window._custom_panel)
    window._custom_generator_edit.clicked.connect(lambda: window.edit_generator())
    window._custom_sweep_group = QGroupBox(window._custom_panel)
    window._custom_sweep = QCheckBox(window._custom_sweep_group)
    window._custom_sweep.setChecked(True)
    window._custom_sweep.toggled.connect(window._update_custom_sweep_controls)
    window._custom_sweep_start = QDoubleSpinBox(window._custom_sweep_group)
    window._custom_sweep_stop = QDoubleSpinBox(window._custom_sweep_group)
    for spin in (window._custom_sweep_start, window._custom_sweep_stop):
        spin.setRange(0.1, 100_000.0)
        spin.setDecimals(6)
        spin.setSuffix(" MHz")
    window._custom_sweep_points = QSpinBox(window._custom_sweep_group)
    window._custom_sweep_points.setRange(2, 10_000)
    window._custom_sweep_points.setValue(100)
    window._custom_sweep_center_hz = None
    custom_sweep_layout = QFormLayout(window._custom_sweep_group)
    custom_sweep_layout.addRow(window._custom_sweep)
    custom_sweep_layout.addRow(
        window._translator.t("field.sweep_start"), window._custom_sweep_start
    )
    custom_sweep_layout.addRow(window._translator.t("field.sweep_stop"), window._custom_sweep_stop)
    custom_sweep_layout.addRow(
        window._translator.t("field.sweep_points"), window._custom_sweep_points
    )
    custom_layout.addWidget(window._custom_title)
    custom_layout.addWidget(window._custom_family)
    custom_layout.addWidget(window._custom_generator)
    custom_layout.addWidget(window._custom_summary)
    custom_layout.addWidget(window._custom_generator_edit)
    custom_layout.addWidget(window._custom_edit)
    custom_layout.addWidget(window._custom_sweep_group)
    custom_layout.addStretch(1)
    window._design_stack = QStackedWidget(window)
    for panel in window._form_panels:
        window._design_stack.addWidget(panel.scroll)
    window._design_stack.addWidget(window._custom_panel)
    window._apply_button = QPushButton(window)
    window._apply_button.clicked.connect(lambda: window.apply_design())
    window._estimate_button = QPushButton(window)
    window._estimate_button.clicked.connect(lambda: window.design_from_frequency())
    window._optimize_button = QPushButton(window)
    window._optimize_button.clicked.connect(lambda: window.optimize_current_design())
    window._provenance_label = QLabel(window)
    window._provenance_label.setWordWrap(True)
    window._provenance_label.setVisible(False)
    window._feed_matching_summary = FeedMatchingSummary(
        window._translator,
        window._unit_system,
        window,
    )
    window._feed_matching_summary.edit_network_requested.connect(window.configure_matching_network)
    window._feed_matching_summary.remove_network_requested.connect(window.remove_matching_network)
    window._feed_matching_summary.current_balun_changed.connect(window.set_current_balun)
    window._feed_matching_summary.feed_connection_requested.connect(window.show_feed_connection)
    window._workflow_panel = NextStepPanel(window._translator, window)
    window._workflow_panel.action_requested.connect(window._on_next_step_action)
    window._workflow_panel.advanced_requested.connect(
        lambda: window._set_workflow_mode(WorkflowMode.ADVANCED)
    )
    window._sidebar_tabs = QTabWidget(window)
    window._sidebar_tabs.setDocumentMode(True)
    window._sidebar_tabs.setUsesScrollButtons(False)

    window._design_tab = QWidget(window._sidebar_tabs)
    design_tab_layout = QVBoxLayout(window._design_tab)
    design_tab_layout.setContentsMargins(0, 0, 0, 0)
    design_tab_layout.addWidget(window._workflow_panel)
    design_actions = QHBoxLayout()
    design_actions.addWidget(window._apply_button)
    design_actions.addWidget(window._estimate_button)
    design_actions.addWidget(window._optimize_button)
    design_tab_layout.addLayout(design_actions)
    design_tab_layout.addWidget(window._design_stack, 1)
    design_tab_layout.addWidget(window._feed_matching_summary)
    window._installation_label = QLabel(window)
    window._installation_label.setWordWrap(True)
    window._installation_edit = QPushButton(window)
    window._installation_edit.clicked.connect(lambda: window.edit_installation_profile())
    installation_layout = QHBoxLayout()
    installation_layout.setContentsMargins(0, 0, 0, 0)
    installation_layout.addWidget(window._installation_label, 1)
    installation_layout.addWidget(window._installation_edit)
    design_tab_layout.addLayout(installation_layout)
    design_tab_layout.addWidget(window._provenance_label)

    window._simulation_tab = QWidget(window._sidebar_tabs)
    simulation_tab_layout = QVBoxLayout(window._simulation_tab)
    simulation_tab_layout.setContentsMargins(0, 0, 0, 0)
    window._simulation_scroll = QScrollArea(window._simulation_tab)
    window._simulation_scroll.setWidgetResizable(True)
    window._simulation_scroll.setFrameShape(QFrame.Shape.NoFrame)
    window._simulation_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    window._simulation_scroll.setWidget(window._advanced_body)
    simulation_tab_layout.addWidget(window._simulation_scroll, 1)

    window._design_tab_index = window._sidebar_tabs.addTab(window._design_tab, "")
    window._simulation_tab_index = window._sidebar_tabs.addTab(window._simulation_tab, "")
    design_panel = QWidget(window)
    design_layout = QVBoxLayout(design_panel)
    design_layout.setContentsMargins(0, 0, 0, 0)
    design_layout.addWidget(window._sidebar_tabs)
    window._design_panel = design_panel
    window._update_form_panel_widths()

    window._geometry = GeometryView(
        window._translator,
        window._unit_system,
        display_units=DisplayUnits(window._unit_system, window._length_policy),
    )
    window._geometry.setMinimumHeight(100)
    window._hidden_dimension_texts = ()
    window._geometry_hidden_label = QLabel(window)
    window._geometry_hidden_label.setWordWrap(True)
    window._geometry_hidden_label.setTextFormat(Qt.TextFormat.PlainText)
    window._geometry_hidden_label.hide()
    window._geometry.hidden_dimensions_changed.connect(window._on_hidden_dimensions_changed)
    window._results = ResultsView(
        window._translator,
        display_units=DisplayUnits(window._unit_system, window._length_policy),
    )
    window._results.measurement_edit_requested.connect(window.edit_measurement)
    window._results.measurement_delete_requested.connect(window.delete_measurement)
    window._results.measurement_sessions_requested.connect(window.edit_measurement_sessions)
    window._results.measurement_compare_requested.connect(window.compare_measurements)
    window._results.measurement_tune_requested.connect(window.tune_measurement)
    window._results.band_selected.connect(window._on_band_selected)
    window._results.matching_network_requested.connect(window.create_matching_network_from_point)
    window._results.tab_changed.connect(window._on_results_tab_changed)

    window._geometry_body = QWidget(window)
    geometry_layout = QVBoxLayout(window._geometry_body)
    geometry_layout.setContentsMargins(0, 0, 0, 0)
    geometry_controls = QHBoxLayout()
    window._view_label = QLabel(window)
    window._view_combo = QComboBox(window)
    window._view_combo.addItem("", GeometryViewMode.CONSTRUCTION.value)
    window._view_combo.addItem("", GeometryViewMode.THREE_D.value)
    window._link_3d_views = QCheckBox(window)
    window._height_label = QLabel(window)
    window._height_combo = QComboBox(window)
    for factor in (1.0, 1.5, 2.0, 3.0):
        window._height_combo.addItem(f"{factor:g}x", factor)
    window._zoom_label = QLabel(window)
    window._zoom_combo = QComboBox(window)
    for factor in (0.5, 1.0, 2.0, 4.0, 8.0):
        window._zoom_combo.addItem(f"{factor:g}x", factor)
    window._zoom_combo.setCurrentIndex(1)
    window._zoom_combo.setToolTip(window._translator.t("geometry.zoom_hint"))
    window._geometry_collapse_button = QToolButton(window)
    window._geometry_collapse_button.setArrowType(Qt.ArrowType.UpArrow)
    window._geometry_collapse_button.setAutoRaise(True)
    window._geometry_collapse_button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
    window._geometry_collapse_button.setFixedSize(24, 24)
    window._geometry_collapse_button.clicked.connect(window._collapse_geometry_panel)
    geometry_controls.addStretch(1)
    geometry_controls.addWidget(window._view_label)
    geometry_controls.addWidget(window._view_combo)
    geometry_controls.addWidget(window._link_3d_views)
    geometry_controls.addWidget(window._height_label)
    geometry_controls.addWidget(window._height_combo)
    geometry_controls.addWidget(window._zoom_label)
    geometry_controls.addWidget(window._zoom_combo)
    geometry_controls.addWidget(window._geometry_collapse_button)
    geometry_layout.addLayout(geometry_controls)
    geometry_layout.addWidget(window._geometry, 1)
    geometry_layout.addWidget(window._geometry_hidden_label)
    window._geometry_body.setMinimumHeight(130)
    window._geometry_collapsed_bar = QToolButton(window)
    window._geometry_collapsed_bar.setArrowType(Qt.ArrowType.DownArrow)
    window._geometry_collapsed_bar.setAutoRaise(True)
    window._geometry_collapsed_bar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
    window._geometry_collapsed_bar.setFixedHeight(_GEOMETRY_COLLAPSED_HEIGHT)
    window._geometry_collapsed_bar.setSizePolicy(
        QSizePolicy.Policy.Expanding,
        QSizePolicy.Policy.Fixed,
    )
    window._geometry_collapsed_bar.clicked.connect(window._expand_geometry_panel)
    window._geometry_region = QWidget(window)
    geometry_region_layout = QVBoxLayout(window._geometry_region)
    geometry_region_layout.setContentsMargins(0, 0, 0, 0)
    geometry_region_layout.setSpacing(0)
    geometry_region_layout.addWidget(window._geometry_collapsed_bar)
    geometry_region_layout.addWidget(window._geometry_body, 1)
    window._view_combo.currentIndexChanged.connect(window._on_view_mode_changed)
    window._height_combo.currentIndexChanged.connect(window._on_height_scale_changed)
    window._zoom_combo.currentIndexChanged.connect(window._on_zoom_changed)
    window._geometry.zoom_changed.connect(window._sync_zoom_combo)
    window._link_3d_views.toggled.connect(window._on_camera_link_toggled)
    window._geometry.camera_changed.connect(window._on_geometry_camera_changed)
    window._results.pattern_camera_changed.connect(window._on_pattern_camera_changed)

    window._right_splitter = QSplitter(Qt.Orientation.Vertical, window)
    right_splitter = window._right_splitter
    right_splitter.addWidget(window._geometry_region)
    right_splitter.addWidget(window._results)
    right_splitter.setStretchFactor(0, 1)
    right_splitter.setStretchFactor(1, 2)
    initial_results_height = max(650, 1000 - window._geometry_panel_height)
    right_splitter.setSizes([window._geometry_panel_height, initial_results_height])
    right_splitter.splitterMoved.connect(window._on_right_splitter_moved)
    window._apply_geometry_panel_visibility(
        window._geometry_panel_visible,
        persist=False,
        restore_height=False,
        capture_height=False,
    )

    main_splitter = QSplitter(Qt.Orientation.Horizontal, window)
    main_splitter.addWidget(design_panel)
    main_splitter.addWidget(right_splitter)
    main_splitter.setStretchFactor(0, 0)
    main_splitter.setStretchFactor(1, 1)
    window._main_splitter = main_splitter
    main_splitter.setSizes([window._preferred_form_panel_width(), 900])

    window._start_page = StartPage(window._translator, window)
    window._start_page.new_requested.connect(lambda: window.new_antenna())
    window._start_page.advise_requested.connect(lambda: window.show_antenna_advisor())
    window._start_page.open_requested.connect(lambda: window.open_project())
    window._start_page.example_requested.connect(lambda kind: window.open_example(kind))
    window._start_page.reference_requested.connect(lambda: window.show_reference_library())
    window._start_page.recent_requested.connect(lambda path: window.open_recent_project(path))
    window._start_page.recent_remove_requested.connect(
        lambda path: window.remove_recent_project(path)
    )
    window._editor_panel = main_splitter
    window._main_stack = QStackedWidget(window)
    window._main_stack.addWidget(window._start_page)
    window._main_stack.addWidget(window._editor_panel)
    window.setCentralWidget(window._main_stack)

    toolbar = QToolBar(window)
    toolbar.setMovable(False)
    toolbar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
    window._toolbar = toolbar
    window.addToolBar(toolbar)
    window._project_name_label = QLabel(window)
    toolbar.addWidget(window._project_name_label)
    window._project_name = QLineEdit(window)
    window._project_name.setMinimumWidth(220)
    window._project_name.textChanged.connect(window._project_name_changed)
    toolbar.addWidget(window._project_name)
    toolbar.addSeparator()
    window._variant_label = QLabel(window)
    toolbar.addWidget(window._variant_label)
    window._variant_combo = QComboBox(window)
    window._variant_combo.setMinimumWidth(170)
    window._variant_combo.currentIndexChanged.connect(window._on_variant_changed)
    toolbar.addWidget(window._variant_combo)
    toolbar.addAction(window._new_variant_action)
    toolbar.addSeparator()
    toolbar.addAction(window._undo_action)
    toolbar.addAction(window._redo_action)
    toolbar.addSeparator()
    toolbar.addAction(window._simulate_action)
    toolbar.addAction(window._cancel_action)
    toolbar.addSeparator()
    window._workflow_label = QLabel(window)
    toolbar.addWidget(window._workflow_label)
    window._workflow_combo = QComboBox(window)
    for mode in WorkflowMode:
        window._workflow_combo.addItem("", mode.value)
    window._workflow_combo.currentIndexChanged.connect(window._on_workflow_combo_changed)
    toolbar.addWidget(window._workflow_combo)

    window._file_menu = window.menuBar().addMenu("")
    window._file_menu.addAction(window._new_action)
    window._file_menu.addAction(window._advisor_action)
    window._file_menu.addAction(window._reference_library_action)
    window._file_menu.addAction(window._open_action)
    window._file_menu.addAction(window._save_action)
    window._file_menu.addAction(window._save_as_action)
    window._file_menu.addAction(window._save_design_only_action)
    window._file_menu.addAction(window._export_bundle_action)
    window._file_menu.addAction(window._import_bundle_action)
    window._file_menu.addSeparator()
    window._import_menu = window._file_menu.addMenu("")
    window._import_menu.addAction(window._import_nec_action)
    window._import_menu.addAction(window._import_mmana_action)
    window._import_separator = window._import_menu.addSeparator()
    window._import_menu.addAction(window._import_vna_action)
    window._export_menu = window._file_menu.addMenu("")
    window._export_menu.addAction(window._export_csv_action)
    window._export_menu.addAction(window._export_touchstone_action)
    window._export_menu.addAction(window._export_nec_action)
    window._export_menu.addAction(window._copy_nec_action)
    window._export_menu.addAction(window._export_sources_csv_action)
    window._export_menu.addAction(window._export_wire_schedule_csv_action)
    window._export_menu.addAction(window._export_bom_csv_action)
    window._export_menu.addAction(window._export_pattern_csv_action)
    window._export_menu.addSeparator()
    window._export_menu.addAction(window._export_pattern_png_action)
    window._export_menu.addAction(window._export_geometry_png_action)
    window._export_menu.addAction(window._export_geometry_svg_action)
    window._export_menu.addAction(window._export_geometry_pdf_action)
    window._export_menu.addAction(window._export_geometry_dxf_action)
    window._export_menu.addSeparator()
    window._export_menu.addAction(window._export_html_action)
    window._export_menu.addAction(window._export_pdf_action)
    window._file_menu.addSeparator()
    window._file_menu.addAction(window._exit_action)

    window._edit_menu = window.menuBar().addMenu("")
    window._edit_menu.addAction(window._undo_action)
    window._edit_menu.addAction(window._redo_action)
    window._edit_menu.addSeparator()
    window._edit_menu.addAction(window._preferences_action)

    window._view_menu = window.menuBar().addMenu("")
    window._workflow_menu = window._view_menu.addMenu("")
    for mode in WorkflowMode:
        window._workflow_menu.addAction(window._workflow_actions[mode])
    window._view_menu.addSeparator()
    window._view_menu.addAction(window._show_geometry_panel_action)

    window._design_menu = window.menuBar().addMenu("")
    window._variants_menu = window._design_menu.addMenu("")
    window._variants_menu.addAction(window._new_variant_action)
    window._variants_menu.addAction(window._rename_variant_action)
    window._variants_menu.addAction(window._delete_variant_action)
    window._variants_menu.addSeparator()
    window._variants_menu.addAction(window._compare_action)
    window._design_menu.addSeparator()
    window._design_menu.addAction(window._change_template_action)
    window._design_menu.addAction(window._installation_profile_action)
    window._design_menu.addAction(window._design_from_frequency_action)
    window._design_menu.addAction(window._scale_frequency_action)
    window._design_menu.addAction(window._optimize_action)
    window._design_menu.addSeparator()
    window._design_menu.addAction(window._preflight_action)
    window._design_menu.addAction(window._feed_connection_action)
    window._design_menu.addAction(window._construction_action)
    window._design_menu.addAction(window._construction_record_action)
    window._design_menu.addAction(window._bom_costs_action)
    window._design_menu.addAction(window._loads_action)
    window._design_menu.addAction(window._transmission_lines_action)
    window._custom_menu = window._design_menu.addMenu("")
    window._custom_menu.addAction(window._edit_custom_action)
    window._custom_menu.addAction(window._convert_custom_action)

    window._simulation_menu = window.menuBar().addMenu("")
    window._simulation_menu.addAction(window._simulate_action)
    window._simulation_menu.addAction(window._analyze_bands_action)
    window._simulation_menu.addAction(window._convergence_action)
    window._simulation_menu.addAction(window._cancel_action)
    window._simulation_feed_separator = window._simulation_menu.addSeparator()
    window._simulation_menu.addAction(window._feed_line_action)
    window._simulation_menu.addAction(window._matching_network_action)
    window._simulation_menu.addAction(window._balun_loss_action)
    window._simulation_menu.addAction(window._feed_chain_action)

    window._tools_menu = window.menuBar().addMenu("")
    window._tools_menu.addAction(window._locate_solver_action)
    window._tools_menu.addAction(window._calculator_action)
    window._tools_menu.addAction(window._materials_action)
    window._tools_menu.addAction(window._site_ground_action)
    window._tools_menu.addAction(window._tuner_match_action)
    window._tools_menu.addAction(window._live_tuning_action)
    window._tools_menu.addAction(window._measurement_sessions_action)
    window._tools_menu.addAction(window._journal_action)
    window._tools_menu.addAction(window._tuning_action)
    window._tools_menu.addAction(window._sweep_action)
    window._tools_menu.addAction(window._guided_experiments_action)
    window._tools_menu.addAction(window._robustness_action)
    window._tools_menu.addAction(window._compact_history_action)

    window._help_menu = window.menuBar().addMenu("")
    window._help_menu.addAction(window._whats_this_action)
    window._help_menu.addAction(window._about_action)

    window._status_label = QLabel(window)
    window._solver_label = QLabel(window)
    window._task_progress = TaskProgressBar(window._translator, window)
    window.statusBar().addWidget(window._status_label, 1)
    window.statusBar().addPermanentWidget(window._task_progress)
    window.statusBar().addPermanentWidget(window._solver_label)
