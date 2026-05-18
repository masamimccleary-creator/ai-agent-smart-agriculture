import json
import sys
from dataclasses import asdict
from pathlib import Path

from smart_agri_agents.agents import FarmCoordinator
from smart_agri_agents.models import FarmSnapshot


def load_snapshot(path: Path) -> FarmSnapshot:
    data = json.loads(path.read_text(encoding="utf-8"))
    return FarmSnapshot(**data)


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print("Usage: python -m smart_agri_agents.cli data/sample_farm_snapshot.json", file=sys.stderr)
        return 2

    snapshot = load_snapshot(Path(args[0]))
    report = FarmCoordinator().run(snapshot)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
