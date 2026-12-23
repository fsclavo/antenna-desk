# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""N-port feed-network solver tests."""

from __future__ import annotations

import cmath
import math

import pytest

from antennadesk.domain.antennas.feed_network import (
    IsolationResistorBranch,
    NPortNetwork,
    SeriesBranch,
    SeriesRlBranch,
    ShuntBranch,
    TransmissionLineBranch,
    TwoPortBranch,
    _solve,
    branch_line_hybrid,
    n_way_wilkinson,
    solve_feed_network,
    two_way_wilkinson,
)
from antennadesk.domain.antennas.matching_network import (
    LNetwork,
    PiNetwork,
    TransformerNetwork,
    design_l_network,
    design_pi_network,
    design_t_network,
)

FREQUENCY_HZ = 14_100_000.0
SPEED_OF_LIGHT = 299_792_458.0


def _wilkinson_s() -> list[list[complex]]:
    network = two_way_wilkinson(frequency_hz=FREQUENCY_HZ)
    return network.s_matrix(FREQUENCY_HZ)


def test_two_way_wilkinson_s_matrix_is_ideal() -> None:
    s = _wilkinson_s()

    assert s[0][0] == pytest.approx(0.0, abs=1e-12)
    assert s[1][1] == pytest.approx(0.0, abs=1e-12)
    assert s[2][2] == pytest.approx(0.0, abs=1e-12)
    assert s[1][2] == pytest.approx(0.0, abs=1e-12)
    assert s[2][1] == pytest.approx(0.0, abs=1e-12)
    assert abs(s[1][0]) == pytest.approx(1.0 / math.sqrt(2.0))
    assert abs(s[2][0]) == pytest.approx(1.0 / math.sqrt(2.0))
    assert s[1][0] == pytest.approx(-1j / math.sqrt(2.0))
    assert s[2][0] == pytest.approx(-1j / math.sqrt(2.0))
    assert s[1][0] == pytest.approx(s[2][0])
    assert s[0][1] == pytest.approx(s[1][0])
    assert s[0][2] == pytest.approx(s[2][0])


def test_two_way_wilkinson_matches_scikit_rf() -> None:
    skrf = pytest.importorskip("skrf")
    from skrf.circuit import Circuit

    frequency = skrf.Frequency.from_f([FREQUENCY_HZ], unit="Hz")
    media = skrf.media.DefinedGammaZ0(
        frequency,
        z0=50.0,
        gamma=1j * math.tau * FREQUENCY_HZ / SPEED_OF_LIGHT,
    )
    length = SPEED_OF_LIGHT / FREQUENCY_HZ / 4.0
    line_1 = media.line(d=length, unit="m", z0=70.71067811865476)
    line_1.name = "line-1"
    line_2 = media.line(d=length, unit="m", z0=70.71067811865476)
    line_2.name = "line-2"
    port_0 = Circuit.Port(frequency, "input")
    port_1 = Circuit.Port(frequency, "output-1")
    port_2 = Circuit.Port(frequency, "output-2")
    isolation = Circuit.SeriesImpedance(frequency, 100.0, "isolation")
    circuit = Circuit(
        [
            [(port_0, 0), (line_1, 0), (line_2, 0)],
            [(line_1, 1), (port_1, 0), (isolation, 0)],
            [(line_2, 1), (port_2, 0), (isolation, 1)],
        ]
    )
    reference = circuit.s_external[0]
    ours = _wilkinson_s()

    for row in range(3):
        for column in range(3):
            assert ours[row][column] == pytest.approx(
                reference[row, column],
                abs=1e-9,
            )


def test_branch_line_hybrid_s_matrix_is_ideal() -> None:
    network = branch_line_hybrid(frequency_hz=FREQUENCY_HZ)
    s = network.s_matrix(FREQUENCY_HZ)

    assert s[0][0] == pytest.approx(0.0, abs=1e-12)
    assert s[1][1] == pytest.approx(0.0, abs=1e-12)
    assert s[2][2] == pytest.approx(0.0, abs=1e-12)
    assert abs(s[1][0]) == pytest.approx(1.0 / math.sqrt(2.0))
    assert abs(s[2][0]) == pytest.approx(1.0 / math.sqrt(2.0))
    assert s[1][0] == pytest.approx(-1.0 / math.sqrt(2.0))
    assert s[2][0] == pytest.approx(-1j / math.sqrt(2.0))
    assert cmath.phase(s[2][0] / s[1][0]) == pytest.approx(math.pi / 2.0)
    assert s[1][2] == pytest.approx(0.0, abs=1e-12)
    assert s[2][1] == pytest.approx(0.0, abs=1e-12)


def test_branch_line_hybrid_matches_scikit_rf() -> None:
    skrf = pytest.importorskip("skrf")
    from skrf.circuit import Circuit

    frequency = skrf.Frequency.from_f([FREQUENCY_HZ], unit="Hz")
    media = skrf.media.DefinedGammaZ0(
        frequency,
        z0=50.0,
        gamma=1j * math.tau * FREQUENCY_HZ / SPEED_OF_LIGHT,
    )
    length = SPEED_OF_LIGHT / FREQUENCY_HZ / 4.0
    series_z = 50.0 / math.sqrt(2.0)
    input_v = media.line(d=length, unit="m", z0=series_z)
    input_v.name = "input-v"
    isolated_h = media.line(d=length, unit="m", z0=series_z)
    isolated_h.name = "isolated-h"
    input_isolated = media.line(d=length, unit="m", z0=50.0)
    input_isolated.name = "input-isolated"
    h_v = media.line(d=length, unit="m", z0=50.0)
    h_v.name = "h-v"
    port_input = Circuit.Port(frequency, "input")
    port_h = Circuit.Port(frequency, "h")
    port_v = Circuit.Port(frequency, "v")
    ground = Circuit.Ground(frequency, "ground")
    load = Circuit.SeriesImpedance(frequency, 50.0, "isolated-load")
    circuit = Circuit(
        [
            [(port_input, 0), (input_v, 0), (input_isolated, 0)],
            [(port_v, 0), (input_v, 1), (h_v, 1)],
            [(port_h, 0), (isolated_h, 1), (h_v, 0)],
            [(input_isolated, 1), (isolated_h, 0), (load, 0)],
            [(load, 1), (ground, 0)],
        ]
    )
    reference = circuit.s_external[0]
    ours = branch_line_hybrid(frequency_hz=FREQUENCY_HZ).s_matrix(FREQUENCY_HZ)
    # skrf reports the external ports as input, v, h for this circuit.
    permutation = (0, 2, 1)

    for row in range(3):
        for column in range(3):
            assert ours[row][column] == pytest.approx(
                reference[permutation[row], permutation[column]],
                abs=1e-9,
            )


def test_branch_line_hybrid_power_balance_with_matched_loads() -> None:
    network = branch_line_hybrid(frequency_hz=FREQUENCY_HZ)
    solution = solve_feed_network(
        network,
        [[1.0 / 50.0 + 0.0j, 0.0j], [0.0j, 1.0 / 50.0 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=1e-9)
    assert solution.antenna_port_powers_w[0] == pytest.approx(
        solution.antenna_port_powers_w[1],
        rel=1e-12,
    )
    assert sum(solution.antenna_port_powers_w) == pytest.approx(
        solution.input_power_w,
        rel=1e-12,
    )
    assert solution.network_loss_w == pytest.approx(0.0, abs=1e-9)


def test_branch_line_hybrid_power_balance_with_mismatched_loads() -> None:
    network = branch_line_hybrid(frequency_hz=FREQUENCY_HZ)
    solution = solve_feed_network(
        network,
        [
            [1.0 / 50.0 + 0.0j, 0.0j],
            [0.0j, 1.0 / 50.0 + 1.0j / 50.0],
        ],
        frequency_hz=FREQUENCY_HZ,
    )

    assert solution.input_impedance_ohm != pytest.approx(50.0 + 0.0j, abs=1.0)
    assert sum(solution.antenna_port_powers_w) < solution.input_power_w
    assert solution.network_loss_w > 0.0
    assert sum(solution.antenna_port_powers_w) + solution.network_loss_w == pytest.approx(
        solution.input_power_w,
        rel=1e-9,
        abs=1e-9,
    )


def test_branch_line_hybrid_branch_loss_appears_in_network_loss() -> None:
    network = branch_line_hybrid(
        frequency_hz=FREQUENCY_HZ,
        branch_loss_db_per_100m=10.0,
    )
    solution = solve_feed_network(
        network,
        [[1.0 / 50.0 + 0.0j, 0.0j], [0.0j, 1.0 / 50.0 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
    )

    assert solution.network_loss_w > 0.0
    assert sum(solution.antenna_port_powers_w) < solution.input_power_w


def test_branch_line_hybrid_is_narrowband_at_the_design_frequency() -> None:
    network = branch_line_hybrid(frequency_hz=FREQUENCY_HZ)
    at_design = network.s_matrix(FREQUENCY_HZ)
    off_design = network.s_matrix(FREQUENCY_HZ * 0.8)

    assert abs(at_design[0][0]) == pytest.approx(0.0, abs=1e-12)
    assert abs(off_design[0][0]) > 0.1


def test_branch_line_hybrid_branch_scales_create_a_deterministic_imbalance() -> None:
    nominal = branch_line_hybrid(frequency_hz=FREQUENCY_HZ)
    perturbed = branch_line_hybrid(
        frequency_hz=FREQUENCY_HZ,
        branch_length_scales=(1.01, 1.0, 1.0, 1.0),
        branch_impedance_scales=(1.0, 1.02, 1.0, 1.0),
    )
    nominal_s = nominal.s_matrix(FREQUENCY_HZ)
    perturbed_s = perturbed.s_matrix(FREQUENCY_HZ)

    assert abs(nominal_s[0][0]) == pytest.approx(0.0, abs=1e-12)
    assert abs(perturbed_s[0][0]) > 0.001
    assert abs(perturbed_s[1][0]) != pytest.approx(abs(perturbed_s[2][0]), rel=1e-6)
    assert cmath.phase(perturbed_s[2][0] / perturbed_s[1][0]) != pytest.approx(
        math.pi / 2.0,
        abs=1e-3,
    )


def test_branch_line_hybrid_validates_branch_scales() -> None:
    with pytest.raises(ValueError, match="four arms"):
        branch_line_hybrid(
            frequency_hz=FREQUENCY_HZ,
            branch_length_scales=(1.0, 1.0, 1.0),
        )
    with pytest.raises(ValueError, match="four arms"):
        branch_line_hybrid(
            frequency_hz=FREQUENCY_HZ,
            branch_impedance_scales=(1.0, 1.0, 1.0, 1.0, 1.0),
        )
    with pytest.raises(ValueError, match="positive and finite"):
        branch_line_hybrid(
            frequency_hz=FREQUENCY_HZ,
            branch_length_scales=(1.0, 0.0, 1.0, 1.0),
        )
    with pytest.raises(ValueError, match="positive and finite"):
        branch_line_hybrid(
            frequency_hz=FREQUENCY_HZ,
            branch_impedance_scales=(1.0, 1.0, -1.0, 1.0),
        )


def test_branch_line_hybrid_validates_its_parameters() -> None:
    with pytest.raises(ValueError, match="frequency_hz"):
        branch_line_hybrid(frequency_hz=0.0)
    with pytest.raises(ValueError, match="velocity_factor"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, velocity_factor=1.1)
    with pytest.raises(ValueError, match="branch_loss"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, branch_loss_db_per_100m=-1.0)
    with pytest.raises(ValueError, match="length_m"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, length_m=0.0)
    with pytest.raises(ValueError, match="isolated_load_ohm"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, isolated_load_ohm=0.0)


def test_branch_line_hybrid_exposes_the_isolated_node_dissipation() -> None:
    network = branch_line_hybrid(frequency_hz=FREQUENCY_HZ)
    solution = solve_feed_network(
        network,
        [
            [1.0 / 50.0 + 0.0j, 0.0j],
            [0.0j, 1.0 / 50.0 + 1.0j / 50.0],
        ],
        frequency_hz=FREQUENCY_HZ,
    )
    internal = network.internal_node_voltages(
        FREQUENCY_HZ,
        solution.port_voltages_v,
    )
    isolated_power = 0.5 * abs(internal[0]) ** 2 / 50.0

    assert len(internal) == 1
    assert isolated_power == pytest.approx(solution.network_loss_w, rel=1e-9)


def test_branch_line_hybrid_feed_lines_and_matching_deliver_a_matched_load() -> None:
    matching = design_l_network(100.0 + 0.0j, FREQUENCY_HZ)
    assert matching is not None
    network = branch_line_hybrid(
        frequency_hz=FREQUENCY_HZ,
        feed_line_lengths_m=(0.2, 0.2),
        feed_line_velocity_factor=0.8,
        level_matching_networks=(matching, matching),
    )
    solution = solve_feed_network(
        network,
        [[1.0 / 100.0 + 0.0j, 0.0j], [0.0j, 1.0 / 100.0 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
    )

    assert solution.input_impedance_ohm == pytest.approx(complex(50.0, 0.0), abs=1e-9)
    assert solution.network_loss_w == pytest.approx(0.0, abs=1e-9)
    assert len(network.internal_node_voltages(FREQUENCY_HZ, solution.port_voltages_v)) == 5


def test_branch_line_hybrid_loss_groups_reconstruct_the_network_loss() -> None:
    network = branch_line_hybrid(
        frequency_hz=FREQUENCY_HZ,
        branch_loss_db_per_100m=10.0,
        feed_line_lengths_m=(0.2, 0.2),
        feed_line_loss_db_per_100m=5.0,
    )
    solution = solve_feed_network(
        network,
        [[1.0 / 25.0 + 0.0j, 0.0j], [0.0j, 1.0 / 25.0 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
    )
    node_voltages = (
        *solution.port_voltages_v,
        *network.internal_node_voltages(FREQUENCY_HZ, solution.port_voltages_v),
    )
    assert network.loss_group_power_w("missing", FREQUENCY_HZ, node_voltages) == 0.0
    hybrid_loss = network.loss_group_power_w("hybrid", FREQUENCY_HZ, node_voltages)
    feed_loss = network.loss_group_power_w("feed_lines", FREQUENCY_HZ, node_voltages)
    isolated_loss = network.loss_group_power_w("isolated", FREQUENCY_HZ, node_voltages)

    assert hybrid_loss > 0.0
    assert feed_loss > 0.0
    assert isolated_loss > 0.0
    assert hybrid_loss + feed_loss + isolated_loss == pytest.approx(
        solution.network_loss_w,
        rel=1e-9,
        abs=1e-12,
    )


def test_branch_line_hybrid_validates_feed_line_and_matching_inputs() -> None:
    with pytest.raises(ValueError, match="feed_line_lengths_m"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, feed_line_lengths_m=(0.2,))
    with pytest.raises(ValueError, match="feed_line_lengths_m"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, feed_line_lengths_m=(0.2, -0.1))
    with pytest.raises(ValueError, match="feed_line_velocity_factor"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, feed_line_velocity_factor=0.0)
    with pytest.raises(ValueError, match="feed_line_loss"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, feed_line_loss_db_per_100m=-1.0)
    with pytest.raises(ValueError, match="level_matching_networks"):
        branch_line_hybrid(frequency_hz=FREQUENCY_HZ, level_matching_networks=(None,))


def test_single_line_into_a_matched_load_is_matched() -> None:
    quarter = SPEED_OF_LIGHT / FREQUENCY_HZ / 4.0
    network = NPortNetwork(
        port_names=("input", "output"),
        branches=(
            TransmissionLineBranch(
                node_a=0,
                node_b=1,
                characteristic_impedance_ohm=50.0,
                length_m=quarter,
            ),
        ),
    )

    solution = solve_feed_network(
        network,
        [[1.0 / 50.0 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=1e-9)
    assert solution.antenna_port_powers_w[0] == pytest.approx(
        solution.input_power_w,
        rel=1e-12,
    )


def test_quarter_wave_transformer_impedance() -> None:
    quarter = SPEED_OF_LIGHT / FREQUENCY_HZ / 4.0
    network = NPortNetwork(
        port_names=("input", "output"),
        branches=(
            TransmissionLineBranch(
                node_a=0,
                node_b=1,
                characteristic_impedance_ohm=70.71067811865476,
                length_m=quarter,
            ),
        ),
    )

    solution = solve_feed_network(
        network,
        [[1.0 / 50.0 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
    )

    assert solution.input_impedance_ohm == pytest.approx(100.0 + 0.0j, abs=1e-9)


def test_wilkinson_with_matched_loads_has_no_extra_loss() -> None:
    network = two_way_wilkinson(frequency_hz=FREQUENCY_HZ)
    load = [[1.0 / 50.0 + 0.0j, 0.0j], [0.0j, 1.0 / 50.0 + 0.0j]]

    solution = solve_feed_network(
        network,
        load,
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=1e-9)
    assert solution.input_power_w == pytest.approx(25.0, rel=1e-12)
    assert solution.antenna_port_powers_w[0] == pytest.approx(12.5, rel=1e-12)
    assert solution.antenna_port_powers_w[1] == pytest.approx(12.5, rel=1e-12)
    assert solution.network_loss_w == pytest.approx(0.0, abs=1e-9)


def test_wilkinson_power_balance_with_mismatched_loads() -> None:
    network = two_way_wilkinson(frequency_hz=FREQUENCY_HZ)
    load = [[1.0 / 50.0 + 0.0j, 0.0j], [0.0j, 1.0 / 100.0 + 0.0j]]

    solution = solve_feed_network(
        network,
        load,
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
    )

    delivered = sum(solution.antenna_port_powers_w)
    assert solution.network_loss_w > 0.0
    assert solution.input_power_w == pytest.approx(
        delivered + solution.network_loss_w,
        rel=1e-12,
    )


@pytest.mark.parametrize("port_count", [2, 3, 4])
def test_n_way_wilkinson_is_matched_and_splits_equally(port_count: int) -> None:
    quarter = SPEED_OF_LIGHT / FREQUENCY_HZ / 4.0
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=port_count,
        feed_line_lengths_m=(quarter,) * port_count,
    )
    s = network.s_matrix(FREQUENCY_HZ)

    assert s[0][0] == pytest.approx(0.0, abs=1e-5)
    for output in range(1, port_count + 1):
        assert s[output][output] == pytest.approx(0.0, abs=1e-5)
        assert abs(s[output][0]) == pytest.approx(1.0 / math.sqrt(port_count), abs=1e-5)
        for other in range(1, port_count + 1):
            if other != output:
                assert s[output][other] == pytest.approx(0.0, abs=1e-5)

    load = [[0.0j for _ in range(port_count)] for _ in range(port_count)]
    for index in range(port_count):
        load[index][index] = 1.0 / 50.0 + 0.0j
    solution = solve_feed_network(
        network,
        load,
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=0.01)
    for power in solution.antenna_port_powers_w:
        assert power == pytest.approx(solution.input_power_w / port_count, rel=1e-5)
    assert solution.network_loss_w == pytest.approx(0.0, abs=1e-4)


@pytest.mark.parametrize(
    "network_factory",
    [
        lambda: design_l_network(100.0 + 0.0j, FREQUENCY_HZ, source_impedance_ohm=50.0),
        lambda: design_pi_network(
            100.0 + 0.0j,
            FREQUENCY_HZ,
            source_impedance_ohm=50.0,
            loaded_q=3.0,
        ),
        lambda: design_t_network(
            100.0 + 0.0j,
            FREQUENCY_HZ,
            source_impedance_ohm=50.0,
            loaded_q=3.0,
        ),
    ],
)
def test_level_matching_branch_transforms_a_100_ohm_load(network_factory) -> None:
    matching = network_factory()
    assert matching is not None
    quarter = SPEED_OF_LIGHT / FREQUENCY_HZ / 4.0
    feed = NPortNetwork(
        port_names=("input", "output"),
        branches=(
            TransmissionLineBranch(0, 2, 50.0, quarter),
            TwoPortBranch(2, 1, matching),
        ),
        internal_node_count=1,
    )

    solution = solve_feed_network(
        feed,
        [[1.0 / 100.0 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=1e-6)
    assert solution.antenna_port_powers_w[0] == pytest.approx(
        solution.input_power_w,
        rel=1e-6,
    )


def test_n_way_wilkinson_with_level_matching_is_matched_and_splits_equally() -> None:
    matching = design_l_network(
        100.0 + 0.0j,
        FREQUENCY_HZ,
        source_impedance_ohm=50.0,
    )
    assert matching is not None
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
        level_matching_network=matching,
    )
    load = [[0.01 + 0.0j, 0.0j], [0.0j, 0.01 + 0.0j]]

    solution = solve_feed_network(
        network,
        load,
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=0.001)
    for power in solution.antenna_port_powers_w:
        assert power == pytest.approx(solution.input_power_w / 2.0, rel=1e-4)
    assert solution.network_loss_w == pytest.approx(0.0, abs=1e-4)


def test_n_way_wilkinson_supports_a_different_network_per_level() -> None:
    matching_100 = design_l_network(
        100.0 + 0.0j,
        FREQUENCY_HZ,
        source_impedance_ohm=50.0,
    )
    matching_25 = design_l_network(
        25.0 + 0.0j,
        FREQUENCY_HZ,
        source_impedance_ohm=50.0,
    )
    assert matching_100 is not None
    assert matching_25 is not None
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
        level_matching_networks=(matching_100, matching_25),
    )

    solution = solve_feed_network(
        network,
        [[0.01 + 0.0j, 0.0j], [0.0j, 0.04 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=0.001)
    for power in solution.antenna_port_powers_w:
        assert power == pytest.approx(solution.input_power_w / 2.0, rel=1e-4)
    assert solution.network_loss_w == pytest.approx(0.0, abs=1e-4)


def test_n_way_wilkinson_rejects_ambiguous_or_incomplete_level_networks() -> None:
    matching = design_l_network(100.0 + 0.0j, FREQUENCY_HZ, source_impedance_ohm=50.0)
    assert matching is not None

    with pytest.raises(ValueError, match="not both"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            level_matching_network=matching,
            level_matching_networks=(matching, matching),
        )
    with pytest.raises(ValueError, match="one entry per output"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            level_matching_networks=(matching,),
        )


def test_n_way_wilkinson_supports_an_unmatched_level_between_matched_levels() -> None:
    matching = design_l_network(100.0 + 0.0j, FREQUENCY_HZ, source_impedance_ohm=50.0)
    assert matching is not None
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
        level_matching_networks=(matching, None),
    )

    solution = solve_feed_network(
        network,
        [[0.01 + 0.0j, 0.0j], [0.0j, 0.02 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
    )

    assert math.isfinite(solution.input_impedance_ohm.real)
    assert math.isfinite(solution.input_impedance_ohm.imag)
    assert len(solution.antenna_port_powers_w) == 2
    assert sum(solution.antenna_port_powers_w) <= solution.input_power_w + 1e-9


def test_n_way_wilkinson_level_transformers_match_different_loads() -> None:
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
    )

    solution = solve_feed_network(
        network,
        [[0.005 + 0.0j, 0.0j], [0.0j, 0.02 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
        level_transformer_ratios=(4.0, 1.0),
    )

    assert solution.input_impedance_ohm == pytest.approx(50.0 + 0.0j, abs=0.001)
    assert solution.antenna_port_impedances_ohm[0] == pytest.approx(200.0 + 0.0j, abs=0.01)
    assert solution.antenna_port_impedances_ohm[1] == pytest.approx(50.0 + 0.0j, abs=0.01)
    for power in solution.antenna_port_powers_w:
        assert power == pytest.approx(solution.input_power_w / 2.0, rel=1e-4)


def test_n_way_wilkinson_rejects_invalid_level_transformers() -> None:
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
    )

    with pytest.raises(ValueError, match="size"):
        solve_feed_network(
            network,
            [[0.01 + 0.0j, 0.0j], [0.0j, 0.01 + 0.0j]],
            frequency_hz=FREQUENCY_HZ,
            level_transformer_ratios=(4.0,),
        )
    with pytest.raises(ValueError, match="positive"):
        solve_feed_network(
            network,
            [[0.01 + 0.0j, 0.0j], [0.0j, 0.01 + 0.0j]],
            frequency_hz=FREQUENCY_HZ,
            level_transformer_ratios=(4.0, 0.0),
        )


def test_n_way_wilkinson_rejects_incomplete_component_scales() -> None:
    with pytest.raises(ValueError, match="one entry per output"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            branch_impedance_scales=(1.1,),
        )


def test_n_way_wilkinson_accepts_an_empty_per_level_network_sequence() -> None:
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
        level_matching_networks=(),
    )

    assert network.node_count == 6


def test_wilkinson_branch_loss_appears_in_network_loss() -> None:
    network = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
        branch_loss_db_per_100m=10.0,
    )

    solution = solve_feed_network(
        network,
        [[0.01 + 0.0j, 0.0j], [0.0j, 0.01 + 0.0j]],
        frequency_hz=FREQUENCY_HZ,
        source_current_a=1.0,
    )

    assert solution.network_loss_w > 0.0
    assert sum(solution.antenna_port_powers_w) < solution.input_power_w


def test_series_rl_branch_impedance_scales_with_frequency() -> None:
    branch = SeriesRlBranch(
        node_a=0,
        node_b=1,
        resistance_ohm=50.0,
        inductance_h=100e-9,
    )

    low = branch.impedance_ohm_at(FREQUENCY_HZ)
    high = branch.impedance_ohm_at(2.0 * FREQUENCY_HZ)

    assert low.real == pytest.approx(50.0)
    assert high.imag == pytest.approx(2.0 * low.imag)


def test_wilkinson_isolation_inductance_changes_the_s_matrix() -> None:
    ideal = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
    )
    inductive = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
        isolation_resistor_inductance_h=200e-9,
    )

    assert ideal.s_matrix(FREQUENCY_HZ) != inductive.s_matrix(FREQUENCY_HZ)


def test_isolation_resistor_parallel_capacitance_changes_the_s_matrix() -> None:
    without = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
    )
    with_capacitance = n_way_wilkinson(
        frequency_hz=FREQUENCY_HZ,
        port_count=2,
        feed_line_lengths_m=(0.01, 0.01),
        isolation_resistor_capacitance_f=2e-12,
    )

    assert without.s_matrix(FREQUENCY_HZ) != with_capacitance.s_matrix(FREQUENCY_HZ)


def test_isolation_resistor_branch_admittance_includes_both_parasitics() -> None:
    branch = IsolationResistorBranch(
        node_a=0,
        node_b=1,
        resistance_ohm=50.0,
        inductance_h=100e-9,
        capacitance_f=2e-12,
    )

    low = branch.admittance_s_at(FREQUENCY_HZ)
    high = branch.admittance_s_at(2.0 * FREQUENCY_HZ)

    assert low != high
    assert low.real > 0.0
    assert high.imag < low.imag


def test_solve_handles_an_empty_system_and_rejects_a_singular_one() -> None:
    assert _solve([], []) == []

    singular = NPortNetwork(
        port_names=("input",),
        branches=(),
        internal_node_count=1,
    )
    with pytest.raises(ValueError, match="singular"):
        singular.y_matrix(FREQUENCY_HZ)


def test_branch_value_objects_reject_invalid_geometry_and_values() -> None:
    with pytest.raises(ValueError, match="series branch"):
        SeriesBranch(-1, 1, complex(50.0, 0.0))
    with pytest.raises(ValueError, match="series branch"):
        SeriesBranch(0, 1, 0.0j)
    with pytest.raises(ValueError, match="series RL"):
        SeriesRlBranch(0, 0, resistance_ohm=50.0)
    with pytest.raises(ValueError, match="inductance_h"):
        SeriesRlBranch(0, 1, resistance_ohm=50.0, inductance_h=-1e-9)
    with pytest.raises(ValueError, match="isolation resistor"):
        IsolationResistorBranch(0, 0, resistance_ohm=50.0)
    with pytest.raises(ValueError, match="capacitance_f"):
        IsolationResistorBranch(0, 1, resistance_ohm=50.0, capacitance_f=-1e-12)
    with pytest.raises(ValueError, match="inductance_h"):
        IsolationResistorBranch(
            0,
            1,
            resistance_ohm=50.0,
            inductance_h=float("nan"),
        )
    with pytest.raises(ValueError, match="shunt branch"):
        ShuntBranch(-1, complex(50.0, 0.0))
    with pytest.raises(ValueError, match="shunt branch"):
        ShuntBranch(0, complex(0.0, 0.0))
    with pytest.raises(ValueError, match="transmission line"):
        TransmissionLineBranch(0, 0, 50.0, 1.0)
    with pytest.raises(ValueError, match="velocity_factor"):
        TransmissionLineBranch(0, 1, 50.0, 1.0, velocity_factor=1.1)
    with pytest.raises(ValueError, match="matched_loss"):
        TransmissionLineBranch(0, 1, 50.0, 1.0, matched_loss_db_per_100m=-1.0)


def test_transmission_line_branch_proxies_a_half_wave_connection() -> None:
    half_wave = SPEED_OF_LIGHT / FREQUENCY_HZ / 2.0
    branch = TransmissionLineBranch(0, 1, 50.0, half_wave)

    y11, y12, y21, y22 = branch.y_parameters(FREQUENCY_HZ)

    assert y11 == pytest.approx(complex(1e6, 0.0), rel=1e-12)
    assert y12 == pytest.approx(-y11, rel=1e-12)
    assert y21 == pytest.approx(-y11, rel=1e-12)
    assert y22 == pytest.approx(y11, rel=1e-12)


def test_two_port_branch_validates_nodes_activity_and_series_element() -> None:
    matching = design_l_network(100.0 + 0.0j, FREQUENCY_HZ)
    assert matching is not None
    with pytest.raises(ValueError, match="two-port branch"):
        TwoPortBranch(-1, 1, matching)
    with pytest.raises(ValueError, match="active network"):
        TwoPortBranch(0, 1, LNetwork())
    pure_shunt = TwoPortBranch(
        0,
        1,
        PiNetwork(input_shunt_capacitance_f=1e-12),
    )
    with pytest.raises(ValueError, match="non-zero series element"):
        pure_shunt.y_parameters(FREQUENCY_HZ)


def test_n_port_network_validates_ports_nodes_and_loss_groups() -> None:
    shunt = ShuntBranch(0, complex(50.0, 0.0))
    with pytest.raises(ValueError, match="at least one port"):
        NPortNetwork(port_names=(), branches=())
    with pytest.raises(ValueError, match="unique"):
        NPortNetwork(port_names=("p", "p"), branches=())
    with pytest.raises(ValueError, match="internal_node_count"):
        NPortNetwork(port_names=("p",), branches=(), internal_node_count=-1)
    with pytest.raises(ValueError, match="unknown node"):
        NPortNetwork(port_names=("p",), branches=(ShuntBranch(1, complex(50.0, 0.0)),))
    with pytest.raises(ValueError, match="unique and non-empty"):
        NPortNetwork(
            port_names=("p",),
            branches=(shunt,),
            branch_loss_groups=(("", (0,)),),
        )
    with pytest.raises(ValueError, match="unique and non-empty"):
        NPortNetwork(
            port_names=("p",),
            branches=(shunt,),
            branch_loss_groups=(("g", (0,)), ("g", ())),
        )
    with pytest.raises(ValueError, match="unknown branch"):
        NPortNetwork(
            port_names=("p",),
            branches=(shunt,),
            branch_loss_groups=(("g", (1,)),),
        )
    with pytest.raises(ValueError, match="only one loss group"):
        NPortNetwork(
            port_names=("p",),
            branches=(shunt,),
            branch_loss_groups=(("a", (0,)), ("b", (0,))),
        )


def test_internal_node_helpers_validate_sizes_and_handle_no_internal_nodes() -> None:
    network = NPortNetwork(
        port_names=("input", "output"),
        branches=(ShuntBranch(0, complex(50.0, 0.0)),),
    )

    assert network.internal_node_voltages(FREQUENCY_HZ, (1.0 + 0.0j, 0.0j)) == ()
    with pytest.raises(ValueError, match="port_voltages"):
        network.internal_node_voltages(FREQUENCY_HZ, (1.0 + 0.0j,))
    with pytest.raises(ValueError, match="node_voltages"):
        network.branch_power_losses_w(FREQUENCY_HZ, (1.0 + 0.0j,))


def test_branch_power_losses_cover_series_rl_isolation_and_series_branches() -> None:
    network = NPortNetwork(
        port_names=("p0", "p1", "p2", "p3"),
        branches=(
            SeriesBranch(0, 1, complex(50.0, 0.0)),
            SeriesRlBranch(1, 2, resistance_ohm=50.0, inductance_h=1e-6),
            IsolationResistorBranch(
                2,
                3,
                resistance_ohm=50.0,
                inductance_h=1e-6,
                capacitance_f=1e-12,
            ),
            ShuntBranch(3, complex(50.0, 0.0)),
        ),
    )

    admittance = network.y_matrix(FREQUENCY_HZ)
    losses = network.branch_power_losses_w(
        FREQUENCY_HZ,
        (10.0 + 0.0j, 5.0 + 0.0j, 0.0 + 0.0j, -5.0 + 0.0j),
    )

    assert len(admittance) == 4
    assert len(losses) == 4
    assert all(loss > 0.0 for loss in losses)


def test_solve_feed_network_validates_admittance_size_and_input_port() -> None:
    network = two_way_wilkinson(frequency_hz=FREQUENCY_HZ)
    with pytest.raises(ValueError, match="antenna_admittance"):
        solve_feed_network(
            network,
            [[1.0 / 50.0 + 0.0j]],
            frequency_hz=FREQUENCY_HZ,
        )
    with pytest.raises(ValueError, match="input_port_index"):
        solve_feed_network(
            network,
            [[1.0 / 50.0 + 0.0j, 0.0j], [0.0j, 1.0 / 50.0 + 0.0j]],
            frequency_hz=FREQUENCY_HZ,
            input_port_index=3,
        )


def test_feed_network_constructors_validate_their_options() -> None:
    with pytest.raises(ValueError, match="velocity_factor"):
        two_way_wilkinson(frequency_hz=FREQUENCY_HZ, velocity_factor=1.1)
    with pytest.raises(ValueError, match="feed_line_velocity_factor"):
        branch_line_hybrid(
            frequency_hz=FREQUENCY_HZ,
            feed_line_velocity_factor=1.1,
        )
    with pytest.raises(ValueError, match="per-port matching"):
        branch_line_hybrid(
            frequency_hz=FREQUENCY_HZ,
            level_matching_networks=(TransformerNetwork(series_inductance_h=1e-6), None),
        )
    with pytest.raises(ValueError, match="at least two outputs"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=1,
            feed_line_lengths_m=(0.01,),
        )
    with pytest.raises(ValueError, match="one length per output"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01,),
        )
    with pytest.raises(ValueError, match="branch_loss_db_per_100m"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            branch_loss_db_per_100m=-1.0,
        )
    with pytest.raises(ValueError, match="isolation_resistor_inductance_h"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            isolation_resistor_inductance_h=-1.0,
        )
    with pytest.raises(ValueError, match="velocity_factor"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            velocity_factor=1.1,
        )
    with pytest.raises(ValueError, match="branch_velocity_factor"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            branch_velocity_factor=1.1,
        )
    with pytest.raises(ValueError, match="per-level matching"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            level_matching_network=TransformerNetwork(series_inductance_h=1e-6),
        )
    with pytest.raises(ValueError, match="positive and finite"):
        n_way_wilkinson(
            frequency_hz=FREQUENCY_HZ,
            port_count=2,
            feed_line_lengths_m=(0.01, 0.01),
            branch_impedance_scales=(1.0, 0.0),
        )
