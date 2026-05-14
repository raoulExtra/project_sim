#!/usr/bin/env python3
"""Simulation runner for schedule-based JSON files.

Usage:
    python run_normal_workday.py normal_workday.json
    python run_normal_workday.py any_simulation.json --format text
    python run_normal_workday.py any_simulation.json --format json --out output.json
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import TextIO


def clamp(value: float, low: float = 0, high: float = 100) -> float:
    return max(low, min(high, value))


def clamp_with_bounds(value: float, bounds: dict | None, key: str) -> float:
    if not bounds or key not in bounds:
        return clamp(value)
    low = float(bounds[key].get("min", 0))
    high = float(bounds[key].get("max", 100))
    return clamp(value, low, high)


def activity_title(name: str) -> str:
    return name.replace("_", " ").title()


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def run_activity(item: dict, state: dict, variability: dict, rng: random.Random) -> dict:
    activity = item["activity"]
    duration = int(item.get("duration_minutes", 0))
    energy_change = float(item.get("energy_change", 0))
    happiness_change = float(item.get("happiness_change", 0))
    prod_mult = float(item.get("productivity_multiplier", 1.0))

    mood_variation = float(variability.get("mood_variation", 0))
    energy_drain_factor = float(variability.get("energy_drain_factor", 1.0))
    commute_delay_probability = float(variability.get("commute_delay_probability", 0))
    commute_delay_min, commute_delay_max = variability.get("commute_delay_minutes", [0, 0])

    delay = 0
    if "commute" in activity and rng.random() < commute_delay_probability:
        delay = rng.randint(int(commute_delay_min), int(commute_delay_max))
        duration += delay
        energy_change -= delay * 0.15
        happiness_change -= delay * 0.2

    if energy_change < 0:
        energy_change *= energy_drain_factor

    if mood_variation > 0:
        happiness_change += rng.uniform(-mood_variation, mood_variation)

    state_bounds = variability.get("state_bounds", {})

    state["energy"] = clamp_with_bounds(state["energy"] + energy_change, state_bounds, "energy")
    state["happiness"] = clamp_with_bounds(state["happiness"] + happiness_change, state_bounds, "happiness")
    state["productivity"] = clamp_with_bounds(state["productivity"] * prod_mult, state_bounds, "productivity")

    return {
        "activity": activity,
        "start_time": item.get("start_time"),
        "location": item.get("location", "unknown"),
        "duration_minutes": duration,
        "commute_delay_minutes": delay,
        "energy_change": round(energy_change, 2),
        "happiness_change": round(happiness_change, 2),
        "productivity_multiplier": prod_mult,
        "energy": round(state["energy"], 2),
        "happiness": round(state["happiness"], 2),
        "productivity": round(state["productivity"], 2),
    }


def simulate_day(config: dict, day_index: int, rng: random.Random, stream: TextIO) -> None:
    sim = config["simulation"]
    person = config["person"]
    schedule = sorted(config["schedule"], key=lambda item: item["start_time"])
    variability = config.get("variability", {})
    effective_variability = {
        **variability,
        "state_bounds": person.get("state_bounds", variability.get("state_bounds", {})),
    }

    name = person.get("name", "Person")
    energy = float(person.get("energy", 100))
    happiness = float(person.get("happiness", 50))
    productivity = float(person.get("productivity", 50))

    print(f"\n{'=' * 72}", file=stream)
    print(f"Day {day_index + 1}/{sim.get('days_to_simulate', 1)} — {name}'s Workday", file=stream)
    print(f"Start stats: Energy {energy:.0f} | Happiness {happiness:.0f} | Productivity {productivity:.0f}", file=stream)
    print(f"{'=' * 72}", file=stream)

    for item in schedule:
        result = run_activity(
            item,
            {"energy": energy, "happiness": happiness, "productivity": productivity},
            effective_variability,
            rng,
        )
        activity = result["activity"]
        start_time = result["start_time"]
        location = result["location"]
        duration = result["duration_minutes"]
        energy_change = result["energy_change"]
        happiness_change = result["happiness_change"]
        prod_mult = result["productivity_multiplier"]
        energy = result["energy"]
        happiness = result["happiness"]
        productivity = result["productivity"]
        extra_note = f" (delay +{result['commute_delay_minutes']}m)" if result["commute_delay_minutes"] else ""

        print(
            f"[{start_time}] {activity_title(activity):<20} @ {location:<8} "
            f"for {duration:>3}m{extra_note}",
            file=stream,
        )
        print(
            f"    ΔEnergy {energy_change:+6.1f} | ΔHappiness {happiness_change:+6.1f} | "
            f"Prod x{prod_mult:.2f}",
            file=stream,
        )
        print(f"    -> Energy {energy:>5.1f} | Happiness {happiness:>5.1f} | Productivity {productivity:>5.1f}", file=stream)

    print("-" * 72, file=stream)
    print(
        f"End of day {day_index + 1}: Energy {energy:.1f}, "
        f"Happiness {happiness:.1f}, Productivity {productivity:.1f}",
        file=stream,
    )


def simulate_day_json(config: dict, day_index: int, rng: random.Random) -> dict:
    sim = config["simulation"]
    person = config["person"]
    schedule = sorted(config["schedule"], key=lambda item: item["start_time"])
    variability = config.get("variability", {})
    effective_variability = {
        **variability,
        "state_bounds": person.get("state_bounds", variability.get("state_bounds", {})),
    }

    state = {
        "energy": float(person.get("energy", 100)),
        "happiness": float(person.get("happiness", 50)),
        "productivity": float(person.get("productivity", 50)),
    }
    start_state = state.copy()
    activities = []

    for item in schedule:
        result = run_activity(item, state, effective_variability, rng)
        activities.append(result)

    return {
        "day": day_index + 1,
        "total_days": int(sim.get("days_to_simulate", 1)),
        "person": person.get("name", "Person"),
        "start": {k: round(v, 2) for k, v in start_state.items()},
        "activities": activities,
        "end": {k: round(v, 2) for k, v in state.items()},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run and print a textual normal workday simulation.")
    parser.add_argument("config", help="Path to simulation JSON file")
    parser.add_argument(
        "--out",
        default=None,
        help="Write output to file (text or json based on --format)",
    )
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format: text (default) or json",
    )
    args = parser.parse_args()

    config_path = Path(args.config)
    config = load_config(config_path)
    seed = int(config.get("simulation", {}).get("random_seed", 42))
    rng = random.Random(seed)

    days = int(config.get("simulation", {}).get("days_to_simulate", 1))

    if args.format == "json":
        payload = {
            "simulation": config.get("simulation", {}),
            "person": config.get("person", {}),
            "days": [simulate_day_json(config, day_index, rng) for day_index in range(days)],
        }
        text = json.dumps(payload, indent=2)
        if args.out:
            out_path = Path(args.out)
            out_path.write_text(text, encoding="utf-8")
            print(f"Wrote simulation output to: {out_path}")
        else:
            print(text)
    else:
        import sys

        if args.out:
            out_path = Path(args.out)
            with out_path.open("w", encoding="utf-8") as stream:
                for day_index in range(days):
                    simulate_day(config, day_index, rng, stream)
            print(f"Wrote simulation output to: {out_path}")
        else:
            for day_index in range(days):
                simulate_day(config, day_index, rng, sys.stdout)


if __name__ == "__main__":
    main()
