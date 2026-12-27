#!/usr/bin/env python3
"""
Agent Knot Theory — Entanglement and braiding of agent processes.

Knot theory studies closed loops in 3D space and their topological properties.
For agent systems, knots model:
- Entanglement of concurrent processes
- Braiding of communication channels
- Topological invariants of multi-agent coordination
- Linking numbers for dependency analysis

Key concepts:
- Knots: single closed loops
- Links: multiple interlinked loops
- Braids: strands that weave over/under each other
- Invariants: properties preserved under deformation (writhe, linking number)

Applications to agents:
- Model concurrent process entanglement
- Analyze communication channel topology
- Detect deadlocks via linking numbers
- Classify coordination patterns
"""

from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, List, Tuple


class CrossingSign(Enum):
    """Sign of a crossing in a knot diagram."""
    OVER = 1
    UNDER = -1


@dataclass
class Crossing:
    """A crossing in a knot diagram where two strands intersect."""
    strand1: int
    strand2: int
    sign: CrossingSign
    position: Tuple[float, float]
    
    def __hash__(self):
        return hash((self.strand1, self.strand2, self.position))


@dataclass
class Strand:
    """A strand in a braid or knot."""
    id: int
    start_point: Tuple[float, float, float]
    end_point: Tuple[float, float, float]
    crossings: List[Crossing]
    
    def __hash__(self):
        return hash(self.id)


class Braid:
    """
    A braid: n strands woven together.
    
    Braids form a group under concatenation.
    The braid group B_n has generators σ_1, ..., σ_{n-1}
    where σ_i represents strand i crossing over strand i+1.
    """
    
    def __init__(self, num_strands: int):
        if isinstance(num_strands, bool) or not isinstance(num_strands, int) or num_strands < 1:
            raise ValueError("num_strands must be a positive integer")
        self.num_strands = num_strands
        self.strands: List[Strand] = []
        self.crossings: List[Crossing] = []
        self.generators: List[Tuple[int, CrossingSign]] = []  # (strand_index, sign)
        
        # Initialize strands
        for i in range(num_strands):
            strand = Strand(
                id=i,
                start_point=(0.0, float(i), 0.0),
                end_point=(1.0, float(i), 0.0),
                crossings=[]
            )
            self.strands.append(strand)
    
    def add_crossing(self, strand1: int, strand2: int, sign: CrossingSign, 
                     position: Tuple[float, float] = (0.5, 0.5)):
        """Add a crossing between two strands."""
        if any(isinstance(index, bool) or not isinstance(index, int) for index in (strand1, strand2)):
            raise ValueError("Strand indices must be integers")
        if not 0 <= strand1 < self.num_strands or not 0 <= strand2 < self.num_strands:
            raise ValueError(f"Strand index out of range (max {self.num_strands-1})")
        if strand1 == strand2:
            raise ValueError("A crossing requires two distinct strands")
        if not isinstance(sign, CrossingSign):
            raise ValueError("sign must be a CrossingSign")
        
        crossing = Crossing(strand1, strand2, sign, position)
        self.crossings.append(crossing)
        self.strands[strand1].crossings.append(crossing)
        self.strands[strand2].crossings.append(crossing)
        
        # Record generator
        if abs(strand1 - strand2) == 1:
            idx = min(strand1, strand2)
            self.generators.append((idx, sign))
    
    def sigma(self, i: int, sign: CrossingSign = CrossingSign.OVER):
        """Apply braid generator σ_i: strand i crosses over/under strand i+1."""
        if isinstance(i, bool) or not isinstance(i, int) or i < 0 or i >= self.num_strands - 1:
            raise ValueError(f"Generator index out of range (max {self.num_strands-2})")
        self.add_crossing(i, i + 1, sign)
    
    def writhe(self) -> int:
        """
        Compute the writhe: sum of crossing signs.
        
        The writhe is a knot invariant (for oriented knots).
        """
        return sum(c.sign.value for c in self.crossings)
    
    def linking_number(self, strand1: int, strand2: int) -> int:
        """
        Compute linking number between two strands.
        
        linking_number = (1/2) * Σ(signs of crossings between strand1 and strand2)
        """
        relevant_crossings = [
            c for c in self.crossings
            if (c.strand1 == strand1 and c.strand2 == strand2) or
               (c.strand1 == strand2 and c.strand2 == strand1)
        ]
        return sum(c.sign.value for c in relevant_crossings) // 2
    
    def is_trivial(self) -> bool:
        """Check if braid is trivial (can be untangled to parallel strands)."""
        # A braid is trivial if it has no crossings
        return len(self.crossings) == 0
    
    def concatenate(self, other: 'Braid') -> 'Braid':
        """Concatenate two braids (place one after the other)."""
        if self.num_strands != other.num_strands:
            raise ValueError("Braids must have same number of strands")
        
        result = Braid(self.num_strands)
        
        # Add crossings from self
        for c in self.crossings:
            result.add_crossing(c.strand1, c.strand2, c.sign, 
                              (c.position[0] / 2, c.position[1]))
        
        # Add crossings from other (shifted right)
        for c in other.crossings:
            result.add_crossing(c.strand1, c.strand2, c.sign,
                              (0.5 + c.position[0] / 2, c.position[1]))
        
        return result
    
    def inverse(self) -> 'Braid':
        """Compute inverse braid (reverse all crossings)."""
        result = Braid(self.num_strands)
        for c in reversed(self.crossings):
            # Reverse sign and position
            inv_sign = CrossingSign.OVER if c.sign == CrossingSign.UNDER else CrossingSign.UNDER
            result.add_crossing(c.strand1, c.strand2, inv_sign,
                              (1.0 - c.position[0], c.position[1]))
        return result
    
    def closure(self) -> 'Knot':
        """Close the braid to form a knot/link by connecting top to bottom."""
        return Knot.from_braid(self)
    
    def __repr__(self):
        gen_str = " ".join([
            f"σ_{i}{'⁻¹' if s == CrossingSign.UNDER else ''}"
            for i, s in self.generators
        ])
        return f"Braid(n={self.num_strands}, writhe={self.writhe()}, generators=[{gen_str}])"


class Knot:
    """
    A knot: a closed loop in 3D space.
    
    Knots are classified by invariants:
    - Crossing number
    - Writhe
    - Jones polynomial (not implemented)
    - Knot group (not implemented)
    """
    
    def __init__(self, crossings: List[Crossing]):
        self.crossings = crossings
        self.num_components = 1  # Single closed loop
    
    @classmethod
    def from_braid(cls, braid: Braid) -> 'Knot':
        """Create knot by closing a braid."""
        return cls(braid.crossings.copy())
    
    def writhe(self) -> int:
        """Compute writhe of the knot."""
        return sum(c.sign.value for c in self.crossings)
    
    def crossing_number(self) -> int:
        """Minimum number of crossings in any diagram of this knot."""
        return len(self.crossings)
    
    def is_unknot(self) -> bool:
        """Check if this is the unknot (trivial knot)."""
        # Simplified: unknot has 0 crossings
        return self.crossing_number() == 0
    
    def __repr__(self):
        return f"Knot(crossings={self.crossing_number()}, writhe={self.writhe()})"


class Link:
    """
    A link: multiple closed loops intertwined.
    
    Links generalize knots to multiple components.
    """
    
    def __init__(self, components: List[Knot], linking_matrix: Dict[Tuple[int, int], int]):
        self.components = components
        self.linking_matrix = linking_matrix
        self.num_components = len(components)
    
    @classmethod
    def from_braid(cls, braid: Braid) -> 'Link':
        """Create link by closing a braid."""
        # Simplified: treat as single component
        knot = Knot.from_braid(braid)
        return cls([knot], {})
    
    def linking_number(self, i: int, j: int) -> int:
        """Get linking number between component i and j."""
        if i == j:
            return 0
        key = (min(i, j), max(i, j))
        return self.linking_matrix.get(key, 0)
    
    def total_linking(self) -> int:
        """Sum of all pairwise linking numbers."""
        return sum(self.linking_matrix.values())
    
    def is_split(self) -> bool:
        """Check if link is split (components can be separated)."""
        return self.total_linking() == 0
    
    def __repr__(self):
        return f"Link(components={self.num_components}, total_linking={self.total_linking()})"


class AgentCoordinationTopology:
    """
    Apply knot theory to analyze agent coordination patterns.
    
    Models:
    - Agents as strands in a braid
    - Communications as crossings
    - Deadlocks as non-trivial linking
    - Coordination patterns as knot types
    """
    
    def __init__(self, num_agents: int):
        self.num_agents = num_agents
        self.braid = Braid(num_agents)
        self.communications: List[Tuple[int, int, str]] = []  # (agent1, agent2, type)
    
    def add_communication(self, agent1: int, agent2: int, comm_type: str = "message"):
        """Record a communication between agents."""
        if any(isinstance(index, bool) or not isinstance(index, int) for index in (agent1, agent2)):
            raise ValueError("Agent indices must be integers")
        if not 0 <= agent1 < self.num_agents or not 0 <= agent2 < self.num_agents:
            raise ValueError(f"Agent index out of range (max {self.num_agents-1})")
        if agent1 == agent2:
            raise ValueError("Communication requires two distinct agents")
        if not isinstance(comm_type, str) or not comm_type.strip():
            raise ValueError("comm_type must be a non-empty string")
        
        self.communications.append((agent1, agent2, comm_type))
        
        # Model as crossing (agent1 over agent2)
        sign = CrossingSign.OVER if agent1 < agent2 else CrossingSign.UNDER
        idx1, idx2 = min(agent1, agent2), max(agent1, agent2)
        self.braid.add_crossing(idx1, idx2, sign)
    
    def detect_deadlocks(self) -> List[Tuple[int, int, int]]:
        """
        Detect potential deadlocks via linking numbers.
        
        High linking numbers indicate circular dependencies.
        """
        deadlocks = []
        for i in range(self.num_agents):
            for j in range(i + 1, self.num_agents):
                link_num = self.braid.linking_number(i, j)
                if abs(link_num) > 0:
                    deadlocks.append((i, j, link_num))
        return deadlocks
    
    def analyze_coordination_pattern(self) -> Dict[str, Any]:
        """Analyze the coordination pattern."""
        return {
            "num_agents": self.num_agents,
            "num_communications": len(self.communications),
            "writhe": self.braid.writhe(),
            "is_trivial": self.braid.is_trivial(),
            "deadlocks": self.detect_deadlocks(),
            "coordination_complexity": len(self.braid.crossings)
        }
    
    def simplify_coordination(self) -> Braid:
        """Cancel adjacent inverse crossings without dropping unmatched crossings."""
        simplified = Braid(self.num_agents)

        retained: List[Crossing] = []
        for crossing in self.braid.crossings:
            if retained and {
                retained[-1].strand1,
                retained[-1].strand2,
            } == {crossing.strand1, crossing.strand2} and retained[-1].sign != crossing.sign:
                retained.pop()
            else:
                retained.append(crossing)

        for crossing in retained:
            simplified.add_crossing(
                crossing.strand1,
                crossing.strand2,
                crossing.sign,
                crossing.position,
            )

        return simplified
    
    def __repr__(self):
        analysis = self.analyze_coordination_pattern()
        return (f"AgentCoordinationTopology(agents={analysis['num_agents']}, "
                f"comms={analysis['num_communications']}, "
                f"complexity={analysis['coordination_complexity']})")


def demo():
    """Demonstrate knot theory for agent coordination."""
    print("=== Agent Knot Theory Demo ===\n")
    
    # Create 3-agent system
    print("Creating 3-agent coordination system...")
    coord = AgentCoordinationTopology(3)
    
    # Add communications
    print("\nAdding communications:")
    coord.add_communication(0, 1, "request")
    print("  Agent 0 → Agent 1 (request)")
    
    coord.add_communication(1, 2, "forward")
    print("  Agent 1 → Agent 2 (forward)")
    
    coord.add_communication(2, 0, "response")
    print("  Agent 2 → Agent 0 (response)")
    
    # Analyze
    print("\nCoordination analysis:")
    analysis = coord.analyze_coordination_pattern()
    print(f"  Agents: {analysis['num_agents']}")
    print(f"  Communications: {analysis['num_communications']}")
    print(f"  Writhe: {analysis['writhe']}")
    print(f"  Is trivial: {analysis['is_trivial']}")
    print(f"  Complexity: {analysis['coordination_complexity']}")
    
    # Detect deadlocks
    print("\nDeadlock detection:")
    deadlocks = coord.detect_deadlocks()
    if deadlocks:
        for i, j, link in deadlocks:
            print(f"  Agents {i} ↔ {j}: linking number = {link}")
    else:
        print("  No deadlocks detected")
    
    # Simplify
    print("\nSimplifying coordination...")
    simplified = coord.simplify_coordination()
    print(f"  Original crossings: {len(coord.braid.crossings)}")
    print(f"  Simplified crossings: {len(simplified.crossings)}")
    
    # Demonstrate braid group operations
    print("\n=== Braid Group Operations ===\n")
    
    print("Creating braid σ_0 * σ_1...")
    b1 = Braid(3)
    b1.sigma(0, CrossingSign.OVER)
    b1.sigma(1, CrossingSign.OVER)
    print(f"  {b1}")
    
    print("\nCreating inverse braid...")
    b1_inv = b1.inverse()
    print(f"  {b1_inv}")
    
    print("\nConcatenating braid with inverse...")
    b_product = b1.concatenate(b1_inv)
    print(f"  {b_product}")
    print(f"  Writhe: {b_product.writhe()}")
    
    # Create a knot
    print("\n=== Knot Creation ===\n")
    print("Creating trefoil knot (3 crossings)...")
    trefoil = Braid(2)
    trefoil.sigma(0, CrossingSign.OVER)
    trefoil.sigma(0, CrossingSign.OVER)
    trefoil.sigma(0, CrossingSign.OVER)
    knot = trefoil.closure()
    print(f"  {knot}")
    print(f"  Is unknot: {knot.is_unknot()}")
    
    print("\n=== Demo Complete ===")


if __name__ == "__main__":
    demo()
