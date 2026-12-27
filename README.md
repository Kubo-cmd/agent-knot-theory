# Agent Knot Theory

Entanglement and braiding of agent processes.

## Overview

Knot theory studies closed loops in 3D space and their topological properties. For agent systems, knots model entanglement of concurrent processes, braiding of communication channels, and topological invariants of multi-agent coordination.

## Core Concepts

### Braids
- **n strands** woven together
- **Generators** σ_i: strand i crosses over strand i+1
- **Group structure**: braids compose, have inverses, identity

### Knots
- **Closed loops** in 3D space
- **Invariants**: writhe, crossing number, linking number
- **Classification**: unknot, trefoil, figure-eight, etc.

### Links
- **Multiple components** intertwined
- **Linking matrix**: pairwise linking numbers
- **Split links**: components can be separated

## Installation

```bash
python3 -m pip install -e .
```

## Usage

```python
from agent_knot_theory import Braid, CrossingSign, Knot

# Create a braid with 3 strands
b = Braid(3)

# Apply generators
b.sigma(0, CrossingSign.OVER)   # σ_0
b.sigma(1, CrossingSign.UNDER)  # σ_1⁻¹

print(f"Writhe: {b.writhe()}")
print(f"Is trivial: {b.is_trivial()}")

# Close to form knot
knot = b.closure()
print(f"Crossing number: {knot.crossing_number()}")
```

## Agent Coordination

```python
from agent_knot_theory import AgentCoordinationTopology

# Model 3-agent system
coord = AgentCoordinationTopology(3)

# Add communications
coord.add_communication(0, 1, "request")
coord.add_communication(1, 2, "forward")
coord.add_communication(2, 0, "response")

# Analyze
analysis = coord.analyze_coordination_pattern()
print(f"Complexity: {analysis['coordination_complexity']}")

# Detect deadlocks
deadlocks = coord.detect_deadlocks()
```

## Testing

```bash
python3 -m pip install -e ".[test]"
python3 -m pytest -q
```

The suite exercises production braid operations, validation boundaries, and coordination simplification. Treat the deadlock output as a deterministic structural heuristic, not proof of a runtime deadlock.

## License

MIT

## Agent Math Series

Part of a 12-repo series applying advanced mathematics to agent systems:

- [agent-category-theory](https://github.com/Kubo-cmd/agent-category-theory) - Composition algebra
- [agent-lie-groups](https://github.com/Kubo-cmd/agent-lie-groups) - Continuous symmetry
- [agent-knot-theory](https://github.com/Kubo-cmd/agent-knot-theory) - Entanglement invariants
- [agent-tqft](https://github.com/Kubo-cmd/agent-tqft) - Topological QFT
- [agent-operad-theory](https://github.com/Kubo-cmd/agent-operad-theory) - Multi-input composition
- [agent-homotopy-type-theory](https://github.com/Kubo-cmd/agent-homotopy-type-theory) - Identity types
- [agent-topos-theory](https://github.com/Kubo-cmd/agent-topos-theory) - Logic and geometry
- [agent-sheaf-theory](https://github.com/Kubo-cmd/agent-sheaf-theory) - Local-to-global data
- [agent-representation-theory](https://github.com/Kubo-cmd/agent-representation-theory) - Symmetry representations
- [agent-information-geometry](https://github.com/Kubo-cmd/agent-information-geometry) - Fisher information
- [agent-wasserstein-geometry](https://github.com/Kubo-cmd/agent-wasserstein-geometry) - Optimal transport
- [agent-memory-topology](https://github.com/Kubo-cmd/agent-memory-topology) - Persistent homology

