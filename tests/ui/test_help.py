# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Help-resolution and tooltip application tests."""

from __future__ import annotations

from PySide6.QtWidgets import QFormLayout, QLabel, QLineEdit, QMenu, QToolButton, QWidget
from pytestqt.qtbot import QtBot

from antennadesk.ui import main_window as main_window_module
from antennadesk.ui.dialogs.balun_loss_dialog import BalunLossDialog
from antennadesk.ui.dialogs.feed_line_dialog import FeedLineDialog
from antennadesk.ui.dialogs.loads_dialog import LoadsDialog
from antennadesk.ui.dialogs.matching_network_dialog import MatchingNetworkDialog
from antennadesk.ui.dialogs.measurement_details_dialog import MeasurementDetailsDialog
from antennadesk.ui.help import apply_form_help, apply_help, apply_menu_help, help_text
from antennadesk.ui.i18n import Language, Translator
from antennadesk.ui.units import UnitSystem
from antennadesk.ui.widgets.dipole_form import DipoleForm
from antennadesk.ui.widgets.form_i18n import FormLabels
from antennadesk.ui.widgets.results_view import ResultsView


def test_help_resolution_order_and_missing_keys() -> None:
    translator = Translator(Language.ENGLISH)

    explicit = help_text(
        translator,
        "field.height",
        explicit_key="help.wire_dipole.field.height",
    )
    family = help_text(translator, "field.height", family="wire_dipole")
    shared = help_text(translator, "field.height")
    yagi_height = help_text(translator, "field.height", family="yagi")
    dipole_spacing = help_text(translator, "field.spacing", family="dipole")
    dipole_transformer = help_text(translator, "field.transformer_ratio", family="dipole")
    hint = help_text(translator, "yagi.polarization")
    missing = help_text(translator, "field.unknown")
    full_key = help_text(translator, "help.field.height")
    missing_full_key = help_text(translator, "help.field.unknown")

    assert explicit == family
    assert "horizontal wire" in (explicit or "")
    assert "selected ground model" in (shared or "")
    assert "Boom centerline" in (yagi_height or "")
    assert "folded-dipole" in (dipole_spacing or "")
    assert "4:1" in (dipole_transformer or "")
    assert "2:1" in (dipole_transformer or "")
    assert "polarization" in (hint or "").lower()
    assert missing is None
    assert full_key == shared
    assert missing_full_key is None


def test_family_specific_labels_resolve_help() -> None:
    translator = Translator(Language.ENGLISH)

    assert "Termination resistor" in (
        help_text(translator, "beverage.termination_resistance") or ""
    )
    assert "9:1" in (help_text(translator, "beverage.transformer_ratio") or "")
    assert "Trap resonant" in (help_text(translator, "trap_dipole.trap_frequency") or "")
    assert "Progressive phase" in (help_text(translator, "phased_vertical.phase_step") or "")
    assert "Number of identical Yagi levels" in (
        help_text(translator, "stacked_yagi.level_count") or ""
    )
    assert "mechanical ceiling" in (help_text(translator, "stacked_yagi.max_top_height") or "")
    assert "loading-coil" in (help_text(translator, "endfed.loading_coil_inductance") or "")
    assert "matching line" in (help_text(translator, "g5rv.line_impedance") or "")
    assert "Vertical polarization" in (
        help_text(translator, "field.polarization", family="yagi") or ""
    )


def test_vertical_length_help_distinguishes_installation_height() -> None:
    translator = Translator(Language.ENGLISH)
    vertical = help_text(translator, "vertical.height") or ""
    ringo = help_text(translator, "ringo.radiator_height") or ""
    scv = help_text(translator, "scv.vertical_height") or ""
    phased = help_text(translator, "phased_vertical.height") or ""

    assert "Physical length" in vertical
    assert "top height" in vertical
    assert "installation dimension" in ringo
    assert "installation dimensions" in scv
    assert "array pattern" in phased


def test_apply_form_help_sets_and_retranslates_label_and_control(
    qtbot: QtBot,
) -> None:
    translator = Translator(Language.ENGLISH)
    parent = QWidget()
    qtbot.addWidget(parent)
    form = QFormLayout(parent)
    label = QLabel(parent)
    label.setObjectName("field.height")
    control = QLineEdit(parent)
    form.addRow(label, control)

    apply_form_help(form, translator)

    assert label.toolTip() == control.toolTip()
    assert label.whatsThis() == label.toolTip()
    assert label.accessibleDescription() == label.toolTip()
    assert "selected ground model" in label.toolTip()

    translator.set_language(Language.SPANISH)
    apply_form_help(form, translator)

    assert "modelo de suelo" in label.toolTip()
    assert label.toolTip() == control.toolTip()


def test_form_labels_sets_family_help_and_refreshes(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    parent = QWidget()
    qtbot.addWidget(parent)
    control = QLineEdit(parent)
    labels = FormLabels(translator, parent, family="wire_dipole")

    label = labels.label("field.height", control)

    assert "horizontal wire" in label.toolTip()
    assert control.toolTip() == label.toolTip()

    translator.set_language(Language.SPANISH)
    labels.retranslate()

    assert "hilo horizontal" in label.toolTip()
    assert control.toolTip() == label.toolTip()


def test_form_labels_binds_controls_from_a_form(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    parent = QWidget()
    qtbot.addWidget(parent)
    form = QFormLayout(parent)
    labels = FormLabels(translator, parent)
    label = labels.label("field.height")
    control = QLineEdit(parent)
    form.addRow(label, control)

    labels.bind_form(form)

    assert "selected ground model" in label.toolTip()
    assert control.toolTip() == label.toolTip()

    control.setEnabled(False)
    labels.retranslate()

    assert "selected ground model" in label.toolTip()


def test_yagi_form_applies_help_to_shared_fields(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.yagi_form import YagiForm

    form = YagiForm(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    labels = {
        label.objectName(): label
        for label in form.findChildren(QLabel)
        if label.objectName().startswith("field.")
    }

    assert "Boom centerline" in labels["field.height"].toolTip()
    assert form._height.toolTip() == labels["field.height"].toolTip()
    assert "Vertical polarization" in form._polarization.toolTip()
    assert "Design frequency" in labels["field.frequency"].toolTip()
    assert form._frequency.toolTip() == labels["field.frequency"].toolTip()

    gamma_index = form._match_type.findData("gamma")
    assert gamma_index >= 0
    form._match_type.setCurrentIndex(gamma_index)
    assert "Gamma rod length" in form._match_length_label.toolTip()
    assert form._match_length.toolTip() == form._match_length_label.toolTip()
    assert "center-to-center spacing" in form._match_spacing_label.toolTip().lower()
    assert "parallel gamma rod" in form._match_rod_diameter.toolTip()
    assert form._match_rod_diameter_label.toolTip() == form._match_rod_diameter.toolTip()
    assert "Series capacitance" in form._match_capacitance.toolTip()
    assert form._match_capacitance_label.toolTip() == form._match_capacitance.toolTip()


def test_biquad_form_applies_transformer_help(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.biquad_form import BiquadForm

    form = BiquadForm(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    assert "Ideal feed transformer" in form._transformer.toolTip()
    assert "does not change the wire geometry" in form._transformer.toolTip()


def test_quad_beam_form_applies_transformer_help(qtbot: QtBot) -> None:
    from antennadesk.ui.widgets.quad_beam_form import QuadBeamForm

    form = QuadBeamForm(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    assert "Ideal feed transformer" in form._transformer.toolTip()
    assert "does not change the wire geometry" in form._transformer.toolTip()
    assert "quarter wave" in form._starting.toolTip()
    assert "installation height" in form._starting.toolTip()


def test_apply_help_clears_a_missing_key_instead_of_showing_it(
    qtbot: QtBot,
) -> None:
    parent = QWidget()
    qtbot.addWidget(parent)
    label = QLabel(parent)
    label.setToolTip("stale")

    apply_help(label, Translator(Language.ENGLISH), "field.unknown")

    assert label.toolTip() == ""
    assert label.whatsThis() == ""
    assert label.accessibleDescription() == ""


def test_apply_help_accepts_a_full_help_key(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    parent = QWidget()
    qtbot.addWidget(parent)
    label = QLabel(parent)

    apply_help(label, translator, "help.field.height")

    assert label.toolTip() == help_text(translator, "field.height")
    assert "selected ground model" in label.toolTip()
    assert label.whatsThis() == label.toolTip()
    assert label.accessibleDescription() == label.toolTip()


def test_apply_menu_help_sets_menu_and_menu_action_text(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    menu = QMenu()
    menu.setTitle("File")
    qtbot.addWidget(menu)

    apply_menu_help(menu, translator, "menu.file")

    assert "Project" in menu.toolTip()
    assert menu.whatsThis() == menu.toolTip()
    assert menu.accessibleDescription() == menu.toolTip()
    assert menu.accessibleName() == "File"
    assert menu.menuAction().toolTip() == menu.toolTip()
    assert menu.menuAction().whatsThis() == menu.toolTip()

    translator.set_language(Language.SPANISH)
    menu.setTitle("Archivo")
    apply_menu_help(menu, translator, "menu.file")
    assert "proyecto" in menu.toolTip().lower()
    assert menu.accessibleName() == "Archivo"


def test_main_window_menus_and_actions_expose_help(window) -> None:  # type: ignore[no-untyped-def]
    menus = (
        window._file_menu,
        window._import_menu,
        window._export_menu,
        window._edit_menu,
        window._view_menu,
        window._workflow_menu,
        window._design_menu,
        window._variants_menu,
        window._custom_menu,
        window._simulation_menu,
        window._tools_menu,
        window._help_menu,
    )

    def actions() -> tuple[object, ...]:
        collected: dict[int, object] = {}
        for menu in menus:
            for action in menu.actions():
                if action.isSeparator() or action.menu() is not None:
                    continue
                collected[id(action)] = action
        return tuple(collected.values())

    def assert_all_help() -> None:
        for menu in menus:
            assert menu.title()
            assert menu.toolTip(), menu.title()
            assert menu.whatsThis() == menu.toolTip(), menu.title()
            assert menu.accessibleDescription() == menu.toolTip(), menu.title()
            assert menu.accessibleName() == menu.title(), menu.title()
            assert menu.menuAction().toolTip() == menu.toolTip(), menu.title()
            assert menu.menuAction().whatsThis() == menu.toolTip(), menu.title()
        for action in actions():
            assert action.text()
            assert action.toolTip(), action.text()
            assert action.toolTip() != action.text(), action.text()
            assert action.whatsThis() == action.toolTip(), action.text()
        for action in (
            window._new_variant_action,
            window._undo_action,
            window._redo_action,
            window._simulate_action,
            window._cancel_action,
        ):
            button = window._toolbar.widgetForAction(action)
            assert isinstance(button, QToolButton)
            assert button.accessibleName() == action.text()
            assert button.toolTip() == action.toolTip()
            assert button.whatsThis() == action.toolTip()
            assert button.accessibleDescription() == action.toolTip()

    assert_all_help()
    window._set_language(Language.SPANISH)
    assert window._file_menu.title() == "Archivo"
    assert "proyecto" in window._file_menu.toolTip().lower()
    assert_all_help()


def test_main_window_sections_actions_and_tabs_have_help(window) -> None:  # type: ignore[no-untyped-def]
    assert "Antenna type" in window._design_panel.toolTip()
    assert "solver timeout" in window._solver_group.toolTip()
    assert "Frequency range" in window._sweep_group.toolTip()
    assert "Far-field" in window._pattern_group.toolTip()
    assert "amateur bands" in window._band_group.toolTip()
    assert "Dimensioned construction" in window._geometry.toolTip()
    assert "EFHW" in window._feed_matching_summary.toolTip()
    assert "amateur bands" in window._analyze_bands_action.toolTip()
    assert "form values" in window._apply_button.toolTip()
    assert "family optimizer" in window._optimize_button.toolTip()
    assert "recommendation" in window._workflow_panel.toolTip()
    assert "Advanced" in window._workflow_combo.toolTip()
    assert "profile" in window._installation_label.toolTip()
    assert "installation profile" in window._installation_edit.toolTip().lower()
    assert "shortlist" in window._advisor_action.toolTip()
    assert "feed-chain" in window._feed_chain_action.toolTip()
    assert "as-built" in window._construction_record_action.toolTip().lower()
    assert "calculators" in window._calculator_action.toolTip().lower()
    assert "source-backed" in window._materials_action.toolTip().lower()
    assert "pre-flight" in window._preflight_action.toolTip().lower()
    assert "sessions" in window._measurement_sessions_action.toolTip().lower()
    assert "dimension" in window._tuning_action.toolTip().lower()
    assert "documentation" in window._results._uncertainty_group.toolTip().lower()
    assert "sweep" in window._sweep_action.toolTip().lower()
    assert "corner" in window._robustness_action.toolTip().lower()
    assert "snapshots" in window._journal_action.toolTip().lower()
    assert "resonance" in window._guided_experiments_action.toolTip().lower()
    assert "source-backed" in window._reference_library_action.toolTip().lower()

    design_tab = window._sidebar_tabs.indexOf(window._design_tab)
    simulation_tab = window._sidebar_tabs.indexOf(window._simulation_tab)
    assert "parameters" in window._sidebar_tabs.tabToolTip(design_tab).lower()
    assert "sweep" in window._sidebar_tabs.tabToolTip(simulation_tab).lower()

    tabs = window._results._tabs
    impedance = tabs.indexOf(window._results._impedance_tab)
    pattern = tabs.indexOf(window._results._pattern_tab)
    assert "Impedance" in tabs.tabToolTip(impedance)
    assert "radiation" in tabs.tabToolTip(pattern)

    window._set_language(Language.SPANISH)
    assert "Tiempo límite" in window._solver_group.toolTip()
    assert "bandas" in window._analyze_bands_action.toolTip()
    assert "Recomendación" in window._workflow_panel.toolTip()
    assert "perfil" in window._installation_label.toolTip().lower()
    assert "preselección" in window._advisor_action.toolTip()
    assert "cadena" in window._feed_chain_action.toolTip()
    assert "as-built" in window._construction_record_action.toolTip().lower()
    assert "calculadoras" in window._calculator_action.toolTip().lower()
    assert "fuentes" in window._materials_action.toolTip().lower()
    assert "construir" in window._preflight_action.toolTip().lower()
    assert "sesiones" in window._measurement_sessions_action.toolTip().lower()
    assert "dimensión" in window._tuning_action.toolTip().lower()
    assert "documentación" in window._results._uncertainty_group.toolTip().lower()
    assert "barrido" in window._sweep_action.toolTip().lower()
    assert "tolerancia" in window._robustness_action.toolTip().lower()
    assert "instantáneas" in window._journal_action.toolTip().lower()
    assert "resonancia" in window._guided_experiments_action.toolTip().lower()
    assert "fuente" in window._reference_library_action.toolTip().lower()

    assert "parámetros" in window._sidebar_tabs.tabToolTip(design_tab).lower()
    assert "barrido" in window._sidebar_tabs.tabToolTip(simulation_tab).lower()


def test_feed_line_dialog_applies_row_help(qtbot: QtBot) -> None:
    dialog = FeedLineDialog(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(dialog)

    assert "Characteristic impedance" in dialog._label_impedance.toolTip()
    assert dialog._impedance.toolTip() == dialog._label_impedance.toolTip()
    assert "feed-line length" in dialog._length.toolTip()


def test_balun_loss_dialog_applies_row_help(qtbot: QtBot) -> None:
    dialog = BalunLossDialog(Translator(Language.ENGLISH))
    qtbot.addWidget(dialog)

    assert "reference insertion loss" in dialog._reference_frequency.toolTip()
    assert "insertion loss" in dialog._reference_loss.toolTip()
    assert "exponent" in dialog._exponent.toolTip()


def test_loads_dialog_applies_row_help(qtbot: QtBot) -> None:
    dialog = LoadsDialog(
        Translator(Language.ENGLISH),
        UnitSystem.METRIC,
        {"radiator": 20.0},
        (),
    )
    qtbot.addWidget(dialog)

    assert "Distance" in dialog._offset.toolTip()
    assert "resistance" in dialog._resistance.toolTip()
    assert "trap" in dialog._trap_frequency.toolTip()


def test_matching_network_dialog_applies_row_help(qtbot: QtBot) -> None:
    dialog = MatchingNetworkDialog(Translator(Language.ENGLISH))
    qtbot.addWidget(dialog)

    assert "topology" in dialog._topology.toolTip().lower()
    assert "reactance" in dialog._load_x.toolTip().lower()
    assert "Shunt" in dialog._input_shunt_l.toolTip()
    assert "source impedance" in dialog._source_impedance.toolTip().lower()
    assert "simulation" in dialog._use_current_point.toolTip().lower()


def test_measurement_details_dialog_applies_help(qtbot: QtBot) -> None:
    dialog = MeasurementDetailsDialog(Translator(Language.ENGLISH), "run")
    qtbot.addWidget(dialog)

    assert "Calibration" in dialog._calibration.toolTip()
    assert "reference plane" in dialog._reference_plane.toolTip().lower()
    assert "notes" in dialog._notes.toolTip().lower()


def test_whats_this_action_enters_qt_mode(
    window,  # type: ignore[no-untyped-def]
    monkeypatch,
) -> None:  # type: ignore[no-untyped-def]
    calls: list[bool] = []
    monkeypatch.setattr(
        main_window_module.QWhatsThis,
        "enterWhatsThisMode",
        lambda: calls.append(True),
    )

    window._whats_this_action.trigger()

    assert calls == [True]
    assert window._whats_this_action.shortcut().toString() == "Shift+F1"


def test_results_view_exposes_help_and_accessibility(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    view = ResultsView(translator)
    qtbot.addWidget(view)

    assert "Resistance" in view._impedance_plot.toolTip()
    assert view._impedance_plot.whatsThis() == view._impedance_plot.toolTip()
    assert view._impedance_plot.accessibleDescription() == view._impedance_plot.toolTip()
    assert "Frequency" in view._table.horizontalHeader().toolTip()
    assert "band" in view._band_selector.toolTip().lower()
    assert "Evidence" in view._confidence_group.toolTip()
    assert "topic" in view._confidence_topic.toolTip().lower()
    assert view._pattern_view_tabs.accessibleDescription()
    assert view._raw_tab.tabs.accessibleDescription()

    translator.set_language(Language.SPANISH)
    view.retranslate()

    assert "Resistencia" in view._impedance_plot.toolTip()
    assert "Evidencia" in view._confidence_group.toolTip()


def test_pattern_help_covers_cp_overlay_and_axial_ratio(qtbot: QtBot) -> None:
    translator = Translator(Language.ENGLISH)
    view = ResultsView(translator)
    qtbot.addWidget(view)

    for widget in (
        view._cp_gain_overlay,
        view._ar_azimuth_plot,
        view._ar_elevation_plot,
    ):
        assert widget.toolTip()
        assert widget.whatsThis() == widget.toolTip()
        assert widget.accessibleDescription() == widget.toolTip()

    assert "same-sense" in view._cp_gain_overlay.toolTip()
    assert "0 dB is circular" in view._ar_azimuth_plot.toolTip()
    assert "0 dB is circular" in view._ar_elevation_plot.toolTip()

    translator.set_language(Language.SPANISH)
    view.retranslate()

    assert "mismo sentido" in view._cp_gain_overlay.toolTip()
    assert "0 dB es circular" in view._ar_azimuth_plot.toolTip()
    assert "0 dB es circular" in view._ar_elevation_plot.toolTip()


def test_estimate_dimensions_help_tracks_enabled_and_disabled(
    window,  # type: ignore[no-untyped-def]
    monkeypatch,  # type: ignore[no-untyped-def]
) -> None:
    enabled = window._estimate_button.toolTip()
    assert "Estimate the current template" in enabled
    assert "frequency-first estimator" in enabled
    assert window._estimate_button.whatsThis() == enabled
    assert window._estimate_button.accessibleDescription() == enabled
    assert window._design_from_frequency_action.toolTip() == enabled
    assert window._design_from_frequency_action.whatsThis() == enabled

    monkeypatch.setattr(main_window_module, "supports_estimation", lambda _params: False)
    window._update_actions()

    disabled = window._estimate_button.toolTip()
    assert "Estimate the current template" in disabled
    assert "no frequency-first estimator" in disabled
    assert window._estimate_button.whatsThis() == disabled
    assert window._design_from_frequency_action.toolTip() == disabled

    window._set_language(Language.SPANISH)

    spanish = window._estimate_button.toolTip()
    assert "Estimá las dimensiones" in spanish
    assert "estimador desde frecuencia" in spanish


def test_simulation_geometry_toolbar_and_status_help(
    window,  # type: ignore[no-untyped-def]
) -> None:
    for label, control in (
        (window._sweep_mode_label, window._sweep_mode),
        (window._sweep_start_label, window._sweep_start),
        (window._sweep_stop_label, window._sweep_stop),
        (window._sweep_points_label, window._sweep_points),
    ):
        assert control.toolTip()
        assert label.toolTip() == control.toolTip()
        assert control.whatsThis() == control.toolTip()
        assert control.accessibleDescription() == control.toolTip()
    assert "Auto follows" in window._sweep_mode.toolTip()
    assert "start, stop" in window._sweep_mode.toolTip()
    assert not window._sweep_start.isEnabled()
    assert window._sweep_start.toolTip()

    assert window._custom_pattern_resolution.toolTip()
    assert window._custom_pattern_label.toolTip() == (window._custom_pattern_resolution.toolTip())
    assert "angular step" in window._custom_pattern_resolution.toolTip().lower()
    assert window._custom_pattern_frequency_label.toolTip() == (
        window._custom_pattern_frequency_mode.toolTip()
    )
    assert "snapshot" in window._custom_pattern_frequency_mode.toolTip().lower()

    for label, control in (
        (window._view_label, window._view_combo),
        (window._height_label, window._height_combo),
        (window._zoom_label, window._zoom_combo),
    ):
        assert control.toolTip()
        assert label.toolTip() == control.toolTip()
        assert control.whatsThis() == control.toolTip()
        assert control.accessibleDescription() == control.toolTip()
    assert "dimensioned sketch" in window._view_combo.toolTip()
    assert "display only" in window._height_combo.toolTip()
    assert "mouse wheel" in window._zoom_combo.toolTip().lower()
    assert "double-click" in window._zoom_combo.toolTip().lower()

    assert window._project_name_label.toolTip() == window._project_name.toolTip()
    assert "project title" in window._project_name.toolTip()
    assert window._variant_label.toolTip() == window._variant_combo.toolTip()
    assert "variant" in window._variant_combo.toolTip().lower()
    assert "status" in window._status_label.toolTip().lower()
    assert window._status_label.whatsThis() == window._status_label.toolTip()

    window._set_language(Language.SPANISH)

    assert "plantilla" in window._sweep_mode.toolTip().lower()
    assert "paso angular" in window._custom_pattern_resolution.toolTip().lower()
    assert "instantánea" in window._custom_pattern_frequency_mode.toolTip().lower()
    assert "croquis" in window._view_combo.toolTip().lower()
    assert "rueda" in window._zoom_combo.toolTip().lower()
    assert "proyecto" in window._project_name.toolTip().lower()
    assert "variante" in window._variant_combo.toolTip().lower()
    assert "estado" in window._status_label.toolTip().lower()


def test_dipole_form_applies_help_to_its_labels_and_controls(qtbot: QtBot) -> None:
    form = DipoleForm(Translator(Language.ENGLISH), UnitSystem.METRIC)
    qtbot.addWidget(form)
    form.retranslate()

    labels = {
        label.objectName(): label
        for label in form.findChildren(QLabel)
        if label.objectName().startswith("field.")
    }

    assert "Design frequency" in labels["field.frequency"].toolTip()
    assert form._frequency.toolTip() == labels["field.frequency"].toolTip()
    assert "selected ground model" in labels["field.height"].toolTip()
    assert form._height.toolTip() == labels["field.height"].toolTip()
    assert "folded-dipole" in form._spacing.toolTip()
    assert "frequency sweep" in form._sweep.toolTip()
    assert "custom sweep" in form._sweep_start.toolTip()
    assert "custom sweep" in form._sweep_stop.toolTip()
