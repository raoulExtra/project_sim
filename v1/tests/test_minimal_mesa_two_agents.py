import unittest
import importlib.util
from pathlib import Path


def load_minimal_energy_model_class():
    fixture_path = Path(__file__).parent / "fixtures" / "minimal_mesa_two_agents.py"
    spec = importlib.util.spec_from_file_location("minimal_mesa_two_agents", fixture_path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module.MinimalEnergyModel


MinimalEnergyModel = load_minimal_energy_model_class()


class TestMinimalMesaTwoAgents(unittest.TestCase):
    def test_transfer_when_agents_end_step_on_same_cell(self):
        model = MinimalEnergyModel(width=3, height=3, energy_a=5, energy_b=3)

        model.grid.move_agent(model.agent_a, (1, 1))
        model.grid.move_agent(model.agent_b, (1, 1))

        model._transfer_energy_if_same_cell()

        self.assertEqual(model.agent_a.energy, 4)
        self.assertEqual(model.agent_b.energy, 4)

    def test_only_one_transfer_happens_per_model_step(self):
        model = MinimalEnergyModel(width=3, height=3, energy_a=5, energy_b=3)

        model.grid.move_agent(model.agent_a, (0, 0))
        model.grid.move_agent(model.agent_b, (0, 0))

        original_a_step = model.agent_a.step
        original_b_step = model.agent_b.step

        def scripted_a_step():
            model.grid.move_agent(model.agent_a, (1, 1))

        def scripted_b_step():
            model.grid.move_agent(model.agent_b, (1, 1))

        model.agent_a.step = scripted_a_step
        model.agent_b.step = scripted_b_step

        try:
            model.step()
        finally:
            model.agent_a.step = original_a_step
            model.agent_b.step = original_b_step

        self.assertEqual(model.agent_a.energy, 4)
        self.assertEqual(model.agent_b.energy, 4)

    def test_transfer_occurs_when_a_lands_on_b_cell_during_step_even_if_b_moves_after(self):
        model = MinimalEnergyModel(width=3, height=3, energy_a=5, energy_b=3)

        model.grid.move_agent(model.agent_a, (0, 0))
        model.grid.move_agent(model.agent_b, (1, 0))

        original_a_step = model.agent_a.step
        original_b_step = model.agent_b.step

        def scripted_a_step():
            model.grid.move_agent(model.agent_a, (1, 0))

        def scripted_b_step():
            model.grid.move_agent(model.agent_b, (2, 0))

        model.agent_a.step = scripted_a_step
        model.agent_b.step = scripted_b_step

        try:
            model.step()
        finally:
            model.agent_a.step = original_a_step
            model.agent_b.step = original_b_step

        self.assertEqual(model.agent_a.energy, 4)
        self.assertEqual(model.agent_b.energy, 4)


if __name__ == "__main__":
    unittest.main()
