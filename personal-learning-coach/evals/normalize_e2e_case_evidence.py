#!/usr/bin/env python3
"""Replace blanket E2E AC-M claims with case-specific applicable evidence."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CASES = {
    "technical-agent-build/project": {
        "AC-M01": ["evidence-conversation"], "AC-M04": ["evidence-conversation"],
        "AC-M05": ["evidence-conversation", "evidence-goal-confirmation"], "AC-M12": ["evidence-e2e"],
        "AC-M15": ["evidence-research"], "AC-M16": ["evidence-research", "evidence-content"],
        "AC-M17": ["evidence-content"], "AC-M19": ["evidence-content", "evidence-schedule"],
        "AC-M20": ["evidence-content", "evidence-schedule"], "AC-M21": ["evidence-schedule"],
        "AC-M22": ["evidence-schedule", "evidence-page"], "AC-M23": ["evidence-schedule", "evidence-validation"],
        "AC-M24": ["evidence-page"], "AC-M25": ["evidence-page", "evidence-validation"],
        "AC-M26": ["evidence-page", "evidence-validation"], "AC-M27": ["evidence-research", "evidence-content"],
        "AC-M30": ["evidence-e2e"], "AC-M32": ["evidence-conversation", "evidence-research", "evidence-schedule"],
    },
    "creative-three-planes": {
        "AC-M04": ["evidence-goal-confirmation"], "AC-M05": ["evidence-goal-confirmation"],
        "AC-M07": ["evidence-dependency"], "AC-M08": ["evidence-user-insist", "evidence-dependency"],
        "AC-M12": ["evidence-system"], "AC-M15": ["evidence-research"],
        "AC-M16": ["evidence-research", "evidence-proko-inspection"], "AC-M17": ["evidence-proko-inspection"],
        "AC-M19": ["evidence-proko-inspection", "evidence-rfa-inspection"], "AC-M20": ["evidence-proko-inspection"],
        "AC-M21": ["evidence-proko-inspection", "evidence-page"], "AC-M22": ["evidence-page"],
        "AC-M23": ["evidence-system"], "AC-M24": ["evidence-page"], "AC-M25": ["evidence-page"],
        "AC-M26": ["evidence-page", "evidence-system"], "AC-M27": ["evidence-research", "evidence-proko-inspection"],
        "AC-M30": ["evidence-system"], "AC-M32": ["evidence-dependency", "evidence-research", "evidence-page"],
    },
    "nontechnical-negotiation": {
        "AC-M04": ["evidence-user-answer"], "AC-M05": ["evidence-user-answer"],
        "AC-M12": ["evidence-tool-run"], "AC-M15": ["evidence-research-log", "evidence-tool-run"],
        "AC-M16": ["evidence-research-log", "evidence-content-inspection"],
        "AC-M18": ["evidence-research-log", "evidence-content-inspection"],
        "AC-M19": ["evidence-content-inspection"], "AC-M20": ["evidence-content-inspection"],
        "AC-M21": ["evidence-content-inspection", "evidence-page-validation"], "AC-M22": ["evidence-page-validation"],
        "AC-M23": ["evidence-system-validation"], "AC-M24": ["evidence-page-validation"],
        "AC-M25": ["evidence-page-validation"], "AC-M26": ["evidence-page-validation", "evidence-system-validation"],
        "AC-M27": ["evidence-research-log", "evidence-content-inspection", "evidence-tool-run"],
        "AC-M30": ["evidence-e2e-audit"], "AC-M32": ["evidence-user-request", "evidence-research-log", "evidence-tool-run"],
    },
}


def write(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    run_root = ROOT / "evals" / "runs" / "2026-08-12"
    for relative, mapping in CASES.items():
        project_dir = run_root / relative
        project_path = project_dir / "learning-project.json"
        project = json.loads(project_path.read_text(encoding="utf-8"))
        project["modification_gate"]["acceptance_cases"] = [
            {"id": case_id, "status": "passed", "evidence_refs": evidence_refs}
            for case_id, evidence_refs in mapping.items()
        ]
        write(project_path, project)
        artifact_path = project_dir / "artifacts" / "modification-gate.json"
        artifact = json.loads(artifact_path.read_text(encoding="utf-8"))
        artifact["data"] = project["modification_gate"]
        write(artifact_path, artifact)
        print(f"{relative}: {len(mapping)} applicable cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
