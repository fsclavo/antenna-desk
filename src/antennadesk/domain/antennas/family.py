# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Antenna families and template identifiers.

The metadata itself lives in :mod:`family_manifest`; this module keeps the
public names and the thin lookup API used by the rest of the application.
"""

from __future__ import annotations

from .design import AntennaDesignParameters
from .family_manifest import (
    AntennaFamily,
    family_for_parameters,
    template_id_for_parameters,
)

__all__ = [
    "AntennaFamily",
    "antenna_family",
    "antenna_template_id",
]


def antenna_family(parameters: AntennaDesignParameters) -> AntennaFamily:
    return family_for_parameters(parameters)


def antenna_template_id(parameters: AntennaDesignParameters) -> str:
    return template_id_for_parameters(parameters)
