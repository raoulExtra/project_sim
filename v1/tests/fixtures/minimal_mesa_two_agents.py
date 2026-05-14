"""Minimal Mesa example with two interacting agents.

Behavior:
- Agent A and Agent B each start with some energy.
- Both agents move randomly each step.
- If they land on the same grid cell, A transfers 1 energy to B.
"""

from __future__ import annotations

import random

try:
    from mesa import Agent, Model
    from mesa.space import MultiGrid
    from mesa.time import RandomActivation
except ModuleNotFoundError:
    # Minimal fallback to keep this fixture runnable in environments
    # where Mesa is not installed.
    class Model:
        def __init__(self) -> None:
            self.random = random.Random()

    class Agent:
        def __init__(self, unique_id: str, model: "MinimalEnergyModel") -> None:
            self.unique_id = unique_id
            self.model = model
            self.random = model.random
            self.pos = None

        def step(self) -> None:  # pragma: no cover - overridden in subclass
            pass

    class MultiGrid:
        def __init__(self, width: int, height: int, torus: bool = True) -> None:
            self.width = width
            self.height = height
            self.torus = torus

        def place_agent(self, agent: Agent, pos: tuple[int, int]) -> None:
            agent.pos = self._normalize(pos)

        def move_agent(self, agent: Agent, pos: tuple[int, int]) -> None:
            agent.pos = self._normalize(pos)

        def get_neighborhood(
            self,
            pos: tuple[int, int],
            moore: bool = True,
            include_center: bool = True,
        ) -> list[tuple[int, int]]:
            x, y = pos
            neighbors: list[tuple[int, int]] = []
            if moore:
                deltas = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
            else:
                deltas = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            if not include_center:
                deltas = [(dx, dy) for dx, dy in deltas if not (dx == 0 and dy == 0)]
            for dx, dy in deltas:
                neighbors.append(self._normalize((x + dx, y + dy)))
            return neighbors

        def _normalize(self, pos: tuple[int, int]) -> tuple[int, int]:
            x, y = pos
            if self.torus:
                return x % self.width, y % self.height
            return max(0, min(x, self.width - 1)), max(0, min(y, self.height - 1))

    class RandomActivation:
        def __init__(self, model: "MinimalEnergyModel") -> None:
            self.model = model
            self.agents: list[Agent] = []

        def add(self, agent: Agent) -> None:
            self.agents.append(agent)

        def step(self) -> None:
            # Maintain insertion order so examples/tests can be deterministic.
            for agent in list(self.agents):
                agent.step()


class EnergyAgent(Agent):
    def __init__(self, unique_id: str, model: "MinimalEnergyModel", energy: int) -> None:
        super().__init__(unique_id, model)
        self.energy = energy

    def step(self) -> None:
        # Move to a random neighboring cell (including current cell).
        possible_steps = self.model.grid.get_neighborhood(
            self.pos,
            moore=True,
            include_center=True,
        )
        new_position = self.random.choice(possible_steps)
        self.model.grid.move_agent(self, new_position)


class MinimalEnergyModel(Model):
    def __init__(
        self,
        width: int = 5,
        height: int = 5,
        energy_a: int = 5,
        energy_b: int = 3,
    ) -> None:
        super().__init__()
        self.grid = MultiGrid(width, height, torus=True)
        self.schedule = RandomActivation(self)

        self.agent_a = EnergyAgent("A", self, energy=energy_a)
        self.agent_b = EnergyAgent("B", self, energy=energy_b)

        self.schedule.add(self.agent_a)
        self.schedule.add(self.agent_b)

        # Place both agents at random start positions.
        self.grid.place_agent(self.agent_a, (self.random.randrange(width), self.random.randrange(height)))
        self.grid.place_agent(self.agent_b, (self.random.randrange(width), self.random.randrange(height)))

    def step(self) -> None:
        # Evaluate transfer after each move, so "land on same cell" is captured.
        for agent in self.schedule.agents:
            agent.step()
            self._transfer_energy_if_same_cell()

    def _transfer_energy_if_same_cell(self) -> None:
        # If A and B share a cell and A has energy, transfer 1 from A to B.
        if self.agent_a.pos == self.agent_b.pos and self.agent_a.energy > 0:
            self.agent_a.energy -= 1
            self.agent_b.energy += 1


if __name__ == "__main__":
    model = MinimalEnergyModel()
    print(
        f"Initial: A(pos={model.agent_a.pos}, energy={model.agent_a.energy}) | "
        f"B(pos={model.agent_b.pos}, energy={model.agent_b.energy})"
    )

    for tick in range(1, 6):
        model.step()
        print(
            f"Step {tick}: A(pos={model.agent_a.pos}, energy={model.agent_a.energy}) | "
            f"B(pos={model.agent_b.pos}, energy={model.agent_b.energy})"
        )
