# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Persistent UI preferences and application font sizing."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol, TypeVar

from PySide6.QtCore import QLocale, QSettings
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication

from .fonts import set_current_font_scale
from .i18n import Language
from .theme import ThemePreference
from .units import LengthPolicy, UnitSystem
from .workflow import WorkflowMode

FONT_SIZE_KEY = "ui/font_size"
LANGUAGE_KEY = "ui/language"
UNIT_SYSTEM_KEY = "ui/units"
LENGTH_POLICY_KEY = "ui/length_policy"
WORKFLOW_MODE_KEY = "ui/workflow_mode"
THEME_KEY = "ui/theme"
REPORT_3D_KEY = "ui/report_3d"
REPORT_BAND_3D_KEY = "ui/report_band_3d"
RESTORE_LAST_PROJECT_KEY = "ui/restore_last_project"
AUTOSAVE_KEY = "ui/autosave"
SOLVER_KEY = "ui/solver"
GEOMETRY_PANEL_VISIBLE_KEY = "ui/geometry_panel_visible"
GEOMETRY_PANEL_HEIGHT_KEY = "ui/geometry_panel_height"
DEFAULT_GEOMETRY_PANEL_HEIGHT = 350
MIN_GEOMETRY_PANEL_HEIGHT = 200
MAX_GEOMETRY_PANEL_HEIGHT = 2000
_MIN_POINT_SIZE = 6.0
_MIN_PIXEL_SIZE = 8


class FontSize(StrEnum):
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"


class LanguagePreference(StrEnum):
    SYSTEM = "system"
    ENGLISH = "en"
    SPANISH = "es"


class SolverPreference(StrEnum):
    NEC2C = "nec2c"
    MOMWIRE = "momwire"


_FONT_SCALE: dict[FontSize, float] = {
    FontSize.SMALL: 0.9,
    FontSize.MEDIUM: 1.0,
    FontSize.LARGE: 1.2,
}
_PreferenceEnum = TypeVar(
    "_PreferenceEnum",
    FontSize,
    LanguagePreference,
    LengthPolicy,
    UnitSystem,
    WorkflowMode,
    ThemePreference,
    SolverPreference,
)


def clamp_geometry_panel_height(value: int) -> int:
    """Clamp a saved geometry-panel height to the documented range."""

    return max(
        MIN_GEOMETRY_PANEL_HEIGHT,
        min(MAX_GEOMETRY_PANEL_HEIGHT, int(value)),
    )


def resolve_language(preference: LanguagePreference) -> Language:
    if preference is LanguagePreference.ENGLISH:
        return Language.ENGLISH
    if preference is LanguagePreference.SPANISH:
        return Language.SPANISH
    system = QLocale.system().language()
    return Language.SPANISH if system == QLocale.Language.Spanish else Language.ENGLISH


@dataclass(frozen=True, slots=True)
class UiPreferences:
    font_size: FontSize = FontSize.MEDIUM
    language: LanguagePreference = LanguagePreference.SYSTEM
    unit_system: UnitSystem = UnitSystem.METRIC
    length_policy: LengthPolicy = LengthPolicy.AUTO
    workflow_mode: WorkflowMode = WorkflowMode.STANDARD
    theme: ThemePreference = ThemePreference.SYSTEM
    report_include_3d: bool = True
    report_include_band_3d: bool = False
    restore_last_project: bool = False
    autosave_enabled: bool = True
    solver: SolverPreference = SolverPreference.NEC2C
    geometry_panel_visible: bool = True
    geometry_panel_height: int = DEFAULT_GEOMETRY_PANEL_HEIGHT


class PreferencesStore(Protocol):
    """Minimal persistence port for UI preferences."""

    def load(
        self,
        *,
        default_language: LanguagePreference = LanguagePreference.SYSTEM,
        default_unit_system: UnitSystem = UnitSystem.METRIC,
    ) -> UiPreferences: ...

    def save(self, preferences: UiPreferences) -> None: ...


class QSettingsPreferencesStore:
    """Store UI preferences with the platform-native QSettings backend."""

    def __init__(self, settings: QSettings | None = None) -> None:
        self._settings = settings if settings is not None else QSettings()

    def load(
        self,
        *,
        default_language: LanguagePreference = LanguagePreference.SYSTEM,
        default_unit_system: UnitSystem = UnitSystem.METRIC,
    ) -> UiPreferences:
        report_include_3d = self._load_bool(REPORT_3D_KEY, True)
        report_include_band_3d = report_include_3d and self._load_bool(
            REPORT_BAND_3D_KEY,
            False,
        )
        return UiPreferences(
            font_size=self._load_enum(FONT_SIZE_KEY, FontSize, FontSize.MEDIUM),
            language=self._load_enum(
                LANGUAGE_KEY,
                LanguagePreference,
                default_language,
            ),
            unit_system=self._load_enum(
                UNIT_SYSTEM_KEY,
                UnitSystem,
                default_unit_system,
            ),
            length_policy=self._load_enum(
                LENGTH_POLICY_KEY,
                LengthPolicy,
                LengthPolicy.AUTO,
            ),
            workflow_mode=self._load_enum(
                WORKFLOW_MODE_KEY,
                WorkflowMode,
                WorkflowMode.STANDARD,
            ),
            theme=self._load_enum(
                THEME_KEY,
                ThemePreference,
                ThemePreference.SYSTEM,
            ),
            report_include_3d=report_include_3d,
            report_include_band_3d=report_include_band_3d,
            restore_last_project=self._load_bool(RESTORE_LAST_PROJECT_KEY, False),
            autosave_enabled=self._load_bool(AUTOSAVE_KEY, True),
            solver=self._load_enum(SOLVER_KEY, SolverPreference, SolverPreference.NEC2C),
            geometry_panel_visible=self._load_bool(GEOMETRY_PANEL_VISIBLE_KEY, True),
            geometry_panel_height=self._load_geometry_panel_height(),
        )

    def save(self, preferences: UiPreferences) -> None:
        self._settings.setValue(FONT_SIZE_KEY, preferences.font_size.value)
        self._settings.setValue(LANGUAGE_KEY, preferences.language.value)
        self._settings.setValue(UNIT_SYSTEM_KEY, preferences.unit_system.value)
        self._settings.setValue(LENGTH_POLICY_KEY, preferences.length_policy.value)
        self._settings.setValue(WORKFLOW_MODE_KEY, preferences.workflow_mode.value)
        self._settings.setValue(THEME_KEY, preferences.theme.value)
        self._settings.setValue(REPORT_3D_KEY, preferences.report_include_3d)
        self._settings.setValue(REPORT_BAND_3D_KEY, preferences.report_include_band_3d)
        self._settings.setValue(
            RESTORE_LAST_PROJECT_KEY,
            preferences.restore_last_project,
        )
        self._settings.setValue(AUTOSAVE_KEY, preferences.autosave_enabled)
        self._settings.setValue(SOLVER_KEY, preferences.solver.value)
        self._settings.setValue(
            GEOMETRY_PANEL_VISIBLE_KEY,
            preferences.geometry_panel_visible,
        )
        self._settings.setValue(
            GEOMETRY_PANEL_HEIGHT_KEY,
            clamp_geometry_panel_height(preferences.geometry_panel_height),
        )
        self._settings.sync()

    def _load_geometry_panel_height(self) -> int:
        raw = self._settings.value(
            GEOMETRY_PANEL_HEIGHT_KEY,
            DEFAULT_GEOMETRY_PANEL_HEIGHT,
        )
        if isinstance(raw, bool):
            return DEFAULT_GEOMETRY_PANEL_HEIGHT
        if isinstance(raw, int):
            value = raw
        elif isinstance(raw, str):
            try:
                value = int(raw.strip())
            except ValueError:
                return DEFAULT_GEOMETRY_PANEL_HEIGHT
        else:
            return DEFAULT_GEOMETRY_PANEL_HEIGHT
        return clamp_geometry_panel_height(value)

    def _load_bool(self, key: str, default: bool) -> bool:
        raw = self._settings.value(key, default)
        if isinstance(raw, bool):
            return raw
        if isinstance(raw, str):
            normalized = raw.strip().lower()
            if normalized in {"1", "true", "yes", "on"}:
                return True
            if normalized in {"0", "false", "no", "off"}:
                return False
        return default

    def _load_enum(
        self,
        key: str,
        enum_type: type[_PreferenceEnum],
        default: _PreferenceEnum,
    ) -> _PreferenceEnum:
        raw = self._settings.value(key, default.value)
        if isinstance(raw, str):
            try:
                return enum_type(raw)
            except ValueError:
                pass
        return default


class InMemoryPreferencesStore:
    """In-memory store used by tests and by windows without persistence."""

    def __init__(self, preferences: UiPreferences | None = None) -> None:
        self._preferences = preferences

    def load(
        self,
        *,
        default_language: LanguagePreference = LanguagePreference.SYSTEM,
        default_unit_system: UnitSystem = UnitSystem.METRIC,
    ) -> UiPreferences:
        if self._preferences is not None:
            return self._preferences
        return UiPreferences(
            language=default_language,
            unit_system=default_unit_system,
        )

    def save(self, preferences: UiPreferences) -> None:
        self._preferences = preferences


class FontSizeController:
    """Apply S/M/L font sizes relative to the application's original font."""

    def __init__(self, base_font: QFont) -> None:
        self._base_font = QFont(base_font)
        self._size = FontSize.MEDIUM

    @property
    def size(self) -> FontSize:
        return self._size

    def font_for(self, size: FontSize) -> QFont:
        if size is FontSize.MEDIUM:
            return QFont(self._base_font)

        font = QFont(self._base_font)
        factor = _FONT_SCALE[size]
        if font.pointSizeF() > 0:
            font.setPointSizeF(max(_MIN_POINT_SIZE, font.pointSizeF() * factor))
        elif font.pixelSize() > 0:
            font.setPixelSize(max(_MIN_PIXEL_SIZE, round(font.pixelSize() * factor)))
        return font

    def apply(self, size: FontSize) -> None:
        set_current_font_scale(_FONT_SCALE[size])
        app = QApplication.instance()
        if isinstance(app, QApplication):
            app.setFont(self.font_for(size))
        self._size = size
