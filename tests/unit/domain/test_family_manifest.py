# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Coverage guard for the bounded domain family metadata table."""

from __future__ import annotations

from typing import get_args

import pytest

from antennadesk.domain.antennas.design import AntennaDesignParameters
from antennadesk.domain.antennas.family import (
    AntennaFamily,
    antenna_family,
    antenna_template_id,
)
from antennadesk.domain.antennas.family_manifest import (
    FAMILY_METADATA,
    family_metadata,
)
from support.family_factories import PARAMETER_FACTORIES


def test_manifest_covers_every_parameter_type() -> None:
    assert set(FAMILY_METADATA) == set(get_args(AntennaDesignParameters))


@pytest.mark.parametrize(
    "parameter_type",
    get_args(AntennaDesignParameters),
    ids=lambda parameter_type: parameter_type.__name__,
)
def test_every_manifest_entry_resolves(
    parameter_type: type[AntennaDesignParameters],
) -> None:
    parameters = PARAMETER_FACTORIES[parameter_type]()
    metadata = family_metadata(parameters)

    assert metadata.antenna_type
    assert isinstance(antenna_family(parameters), AntennaFamily)
    assert antenna_template_id(parameters)


def test_unknown_parameter_type_has_no_manifest_entry() -> None:
    with pytest.raises(TypeError, match="no family metadata"):
        family_metadata(object())
