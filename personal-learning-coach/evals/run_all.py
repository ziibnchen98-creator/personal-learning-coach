#!/usr/bin/env python3
"""Run structural validation and deterministic acceptance tests."""

from __future__ import annotations

import subprocess
import sys
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CODEX_ROOT = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
QUICK_VALIDATE = CODEX_ROOT / "skills" / ".system" / "skill-creator" / "scripts" / "quick_validate.py"


def main() -> int:
    commands = [
        [sys.executable, str(QUICK_VALIDATE), str(ROOT)],
        [sys.executable, "-m", "unittest", "-v", "evals/test_contract.py", "evals/test_scripts.py"],
    ]
    e2e = ROOT / "evals" / "runs" / "2026-08-11" / "end-to-end-git-project"
    if e2e.is_dir():
        commands.append([sys.executable, str(ROOT / "scripts" / "validate_project.py"), str(e2e / "learning-project.json"), "--summary", str(e2e / "user-summary.json")])
    for command in commands:
        result = subprocess.run(command, cwd=ROOT)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
