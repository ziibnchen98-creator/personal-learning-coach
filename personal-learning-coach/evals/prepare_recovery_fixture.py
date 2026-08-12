#!/usr/bin/env python3
"""Prepare a reproducible post-YouTube interruption from the technical E2E case."""

from __future__ import annotations

import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "evals" / "runs" / "2026-08-12" / "technical-agent-build" / "project"
DESTINATION = ROOT / "evals" / "runs" / "2026-08-12" / "recovery-youtube" / "project"
STAMP = "2026-08-12T04:10:00Z"


def write(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    if DESTINATION.exists():
        raise SystemExit(f"refusing to overwrite {DESTINATION}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, DESTINATION)
    project_path = DESTINATION / "learning-project.json"
    project = json.loads(project_path.read_text(encoding="utf-8"))
    project["project_meta"].update({"status": "researching", "current_node": "N09", "updated_at": STAMP})
    project["project_state"].update({
        "current_objective": "Evaluate candidates after the completed YouTube content inspection",
        "unknowns": [], "blockers": [],
        "next_action": "Read the saved YouTube inspection, then evaluate candidate roles and rejection reasons without repeating target discovery",
        "completed_artifacts": [
            "artifacts/goal-hypothesis.json", "artifacts/sufficiency-decision.json",
            "artifacts/research-runs.json", "artifacts/inspection-evidence.json",
        ],
        "updated_at": STAMP,
    })
    project["decision_trace"].append({
        "id": "decision-interrupted-after-youtube", "timestamp": STAMP,
        "observation": "YouTube chapters, duration, access, and representative content were inspected and saved",
        "goal_hypothesis_version": project["goal_hypothesis"]["version"],
        "evidence_ids": ["evidence-content"], "action": "VERIFY",
        "reason": "Persist the exact recovery boundary before candidate evaluation",
        "result": "Research and inspection artifacts are complete; downstream evaluation is not yet resumed",
        "judgement_update": "The target remains confirmed and must not be asked again",
        "next_action": project["project_state"]["next_action"], "trigger": "tool_result",
    })
    project["render_manifest"]["status"] = "pending"
    project["quality_gate"].update({"status": "BLOCK", "checked_at": None, "blockers": [{"id": "B-18", "reason": "Recovery run has not rerun downstream gates"}]})
    project["modification_gate"].update({"status": "BLOCK", "checked_at": None, "hard_blockers": ["recovery-not-complete"]})
    write(project_path, project)

    summary_path = DESTINATION / "user-summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    summary["status"] = "researching"
    write(summary_path, summary)
    mirrors = {
        "decision-trace.json": "decision_trace", "render-manifest.json": "render_manifest",
        "quality-gate.json": "quality_gate", "modification-gate.json": "modification_gate",
    }
    for filename, key in mirrors.items():
        path = DESTINATION / "artifacts" / filename
        artifact = json.loads(path.read_text(encoding="utf-8"))
        artifact.update({"status": "passed" if key == "decision_trace" else "not_started", "updated_at": STAMP, "data": project[key]})
        write(path, artifact)
    print(DESTINATION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
