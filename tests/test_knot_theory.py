from typing import Any, cast

import pytest

from agent_knot_theory import (
    AgentCoordinationTopology,
    Braid,
    CrossingSign,
    Knot,
    Link,
)


@pytest.mark.parametrize("count", [0, -1, True, 1.5])
def test_braid_rejects_invalid_strand_counts(count):
    with pytest.raises(ValueError):
        Braid(count)


@pytest.mark.parametrize("strand1,strand2", [(-1, 0), (0, -1), (0, 3), (3, 0), (1, 1)])
def test_crossing_rejects_invalid_or_identical_strands(strand1, strand2):
    with pytest.raises(ValueError):
        Braid(3).add_crossing(strand1, strand2, CrossingSign.OVER)


def test_crossing_rejects_invalid_sign():
    with pytest.raises(ValueError, match="CrossingSign"):
        Braid(2).add_crossing(0, 1, cast(Any, 1))


def test_braid_inverse_reverses_order_and_signs():
    braid = Braid(3)
    braid.sigma(0, CrossingSign.OVER)
    braid.sigma(1, CrossingSign.UNDER)

    inverse = braid.inverse()

    assert inverse.generators == [
        (1, CrossingSign.OVER),
        (0, CrossingSign.UNDER),
    ]
    assert braid.concatenate(inverse).writhe() == 0


def test_concatenate_rejects_different_strand_counts():
    with pytest.raises(ValueError, match="same number"):
        Braid(2).concatenate(Braid(3))


def test_simplification_preserves_unmatched_trailing_crossing():
    coordination = AgentCoordinationTopology(3)
    coordination.add_communication(0, 1)

    simplified = coordination.simplify_coordination()

    assert simplified.generators == [(0, CrossingSign.OVER)]
    assert len(simplified.crossings) == 1


def test_simplification_cancels_inverse_pair_and_keeps_tail():
    coordination = AgentCoordinationTopology(3)
    coordination.add_communication(0, 1)
    coordination.add_communication(1, 0)
    coordination.add_communication(1, 2)

    simplified = coordination.simplify_coordination()

    assert simplified.generators == [(1, CrossingSign.OVER)]


def test_simplification_preserves_nonadjacent_crossing():
    coordination = AgentCoordinationTopology(3)
    coordination.add_communication(0, 2)

    simplified = coordination.simplify_coordination()

    assert len(simplified.crossings) == 1
    assert (simplified.crossings[0].strand1, simplified.crossings[0].strand2) == (0, 2)


@pytest.mark.parametrize(
    "agent1,agent2,comm_type",
    [(-1, 0, "message"), (0, 3, "message"), (1, 1, "message"), (0, 1, "")],
)
def test_communication_rejects_invalid_inputs(agent1, agent2, comm_type):
    with pytest.raises(ValueError):
        AgentCoordinationTopology(3).add_communication(agent1, agent2, comm_type)


def test_analysis_and_deadlock_heuristic_are_deterministic():
    coordination = AgentCoordinationTopology(2)
    coordination.add_communication(0, 1)
    coordination.add_communication(0, 1)

    analysis = coordination.analyze_coordination_pattern()

    assert analysis == {
        "num_agents": 2,
        "num_communications": 2,
        "writhe": 2,
        "is_trivial": False,
        "deadlocks": [(0, 1, 1)],
        "coordination_complexity": 2,
    }


def test_knot_and_link_zero_crossing_baseline():
    knot = Knot([])
    link = Link([knot], {})

    assert knot.is_unknot()
    assert link.total_linking() == 0
    assert link.is_split()