import importlib
import sys
from pathlib import Path


def list_scenarios():
    scenarios_dir = Path(__file__).resolve().parent / "scenarios"
    names = sorted(
        p.stem for p in scenarios_dir.glob("*.py") if not p.name.startswith("_")
    )
    if names:
        print("Available scenarios:", ", ".join(names))


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python run_sim.py <scenario_name>")
        list_scenarios()
        sys.exit(1)

    raw_arg = sys.argv[1]
    scenario_name = raw_arg[:3] if raw_arg.endswith(".py") else raw_arg

    try:
        module = importlib.import_module(f"scenarios.{scenario_name}")
    except ModuleNotFoundError:
        print(f"{scenario_name} is not in the scenarios folder")
        list_scenarios()

        sys.exit(1)
    if hasattr(module, "run"):
        module.run()
    elif hasattr(module, "main"):
        module.main()
    else:
        raise AttributeError(
            f"Scenario '{scenario_name}' must define a run() or main() function"
        )


if __name__ == "__main__":
    main()
