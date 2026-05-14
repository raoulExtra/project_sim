import random
import unittest
import json
from pathlib import Path

from simulation_runner import run_activity, simulate_day_json


FIXTURES_DIR = Path(__file__).parent / "fixtures"


def load_fixture(name: str) -> dict:
    return json.loads((FIXTURES_DIR / name).read_text(encoding="utf-8"))


class TestSimulationRunner(unittest.TestCase):
    def test_run_activity_respects_entity_state_bounds_from_json_config(self):
        fixture = load_fixture("activity_state_bounds.json")
        state = fixture["state"]
        variability = fixture["variability"]
        item = fixture["activity"]

        result = run_activity(item, state, variability, random.Random(1))

        self.assertEqual(result["energy"], fixture["expected"]["energy"])
        self.assertEqual(result["happiness"], fixture["expected"]["happiness"])
        self.assertEqual(result["productivity"], fixture["expected"]["productivity"])

    def test_simulate_day_json_uses_person_state_bounds_not_variability(self):
        fixture = load_fixture("day_json_person_bounds.json")
        config = fixture["config"]

        result = simulate_day_json(config, 0, random.Random(1))

        self.assertEqual(result["end"]["energy"], fixture["expected_end"]["energy"])
        self.assertEqual(result["end"]["happiness"], fixture["expected_end"]["happiness"])
        self.assertEqual(result["end"]["productivity"], fixture["expected_end"]["productivity"])


if __name__ == "__main__":
    unittest.main()
