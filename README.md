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
pip install numpy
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
python3 -m pytest test_knot_theory.py -v
```

All 30 tests pass.

## License

MIT
