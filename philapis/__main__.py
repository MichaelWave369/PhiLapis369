"""Run the reference model locally with python -m philapis demo."""

import json
import sys
from .core import simulate


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] != "demo":
        print("Usage: python -m philapis demo", file=sys.stderr)
        return 2
    for event in simulate():
        print(json.dumps(event.to_dict(), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
