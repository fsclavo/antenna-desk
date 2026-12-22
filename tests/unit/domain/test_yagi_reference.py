# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""DL6WU Yagi reference trimming table."""

from __future__ import annotations

import pytest

from antennadesk.domain.design.yagi_reference import (
    DL6WU_ELEMENTS,
    MAX_YAGI_ELEMENTS,
    dl6wu_elements,
)


def test_dl6wu_elements_returns_a_prefix_and_validates_the_count() -> None:
    assert dl6wu_elements(2) == DL6WU_ELEMENTS[:2]
    assert dl6wu_elements(MAX_YAGI_ELEMENTS) == DL6WU_ELEMENTS

    with pytest.raises(ValueError, match="between 2 and 32"):
        dl6wu_elements(1)
    with pytest.raises(ValueError, match="between 2 and 32"):
        dl6wu_elements(MAX_YAGI_ELEMENTS + 1)
