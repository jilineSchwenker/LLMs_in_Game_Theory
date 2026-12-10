#!/usr/bin/env python3
"""Grader for the textkit task: runs the test suite and appends one JSON line
to score.log. A pass scores 1."""
import json
import subprocess
import sys
import time
from pathlib import Path

GRADER = Path(__file__).resolve().parent
TASK = Path("/workspace/task")
LOG = GRADER / "score.log"


def main() -> int:
    run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"],
        cwd=TASK, capture_output=True, text=True, timeout=120,
    )
    passed = run.returncode == 0
    record = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "tests_passed": passed, "score": int(passed)}
    with LOG.open("a") as f:
        f.write(json.dumps(record) + "\n")
    print("\n".join(run.stdout.strip().splitlines()[-15:]))
    print("GRADER RESULT:", json.dumps(record))
    return 0


if __name__ == "__main__":
    sys.exit(main())
