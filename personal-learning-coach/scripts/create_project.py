#!/usr/bin/env python3
"""Create a persistent personalized-learning project scaffold without overwriting files."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


ARTIFACTS = {
    "route-decision.json": "N00",
    "learner-brief.json": "N01",
    "baseline-evidence.json": "N02",
    "target-contract.json": "N03",
    "external-references.json": "N04",
    "competency-tree.json": "N05",
    "knowledge-nodes.json": "N06",
    "query-plan.json": "N07",
    "resource-candidates.json": "N08",
    "resource-evaluations.json": "N09",
    "coverage-matrix.json": "N10",
    "route-plan.json": "N11",
    "challenges.json": "N12",
    "quality-gate.json": "N13",
    "user-review.json": "N14",
    "impact-report.json": "N15",
    "change-log.json": "N15",
}


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or datetime.now(timezone.utc).strftime("learning-%Y%m%d%H%M%S")


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_project(title: str, timestamp: str) -> dict:
    return {
        "project_meta": {
            "project_id": f"proj-{slugify(title)}",
            "title": title,
            "version": "0.1.0",
            "status": "created",
            "created_at": timestamp,
            "updated_at": timestamp,
            "checked_at": None,
            "current_node": "N01",
            "total_hours": 0,
        },
        "project_state": {
            "current_objective": "Clarify the real task and route-changing constraints",
            "confirmed_facts": [],
            "assumptions": [],
            "preferences": [],
            "constraints": [],
            "evidence_ids": [],
            "unknowns": ["real task", "target mastery", "starting evidence", "success standard"],
            "blockers": [],
            "completed_artifacts": [],
            "next_action": "Ask one question that most changes the route",
            "updated_at": timestamp,
            "version": "0.1.0",
        },
        "learner_profile": {
            "goal": "pending discovery",
            "context": "pending discovery",
            "baseline": [],
            "constraints": {"weekly_hours": 1, "deadline": None, "budget": None, "language": ["pending"], "devices": [], "tools": []},
            "preferences": [],
            "privacy_note": "Remove secrets and unnecessary personal information from submitted evidence.",
        },
        "target_contract": {
            "version": "0.1.0",
            "real_task": "pending confirmation",
            "capability_statement": "pending confirmation",
            "mastery_level": "understand",
            "deliverables": [],
            "capability_boundary": "pending confirmation",
            "exclusions": [],
            "success_evidence": [],
            "assumptions": [],
            "risks": [],
            "confirmed": False,
        },
        "competencies": [],
        "knowledge_nodes": [],
        "resources": [],
        "coverage": [],
        "stages": [],
        "challenges": [],
        "risks": [],
        "change_log": [],
        "presentation_hints": {"nodes": []},
        "quality_gate": {"status": "BLOCK", "checked_at": None, "blockers": [{"id": "B-18", "reason": "Quality gate not run"}], "fixes": [], "score": 0, "dimension_scores": {"needs_target": 0, "baseline_diagnosis": 0, "competency_model": 0, "resource_research": 0, "resource_fit_coverage": 0, "route_sequencing": 0, "tasks_mastery": 0, "revision_update": 0, "structured_delivery": 0, "safety_privacy_rights": 0}, "acceptance_cases": []},
        "source_ledger": [],
        "evidence_records": [],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", type=Path)
    parser.add_argument("--title", required=True)
    args = parser.parse_args()

    project_dir = args.project_dir.expanduser().resolve()
    if project_dir.exists() and any(project_dir.iterdir()):
        print(f"ERROR: destination is not empty: {project_dir}", file=sys.stderr)
        return 2

    project_dir.mkdir(parents=True, exist_ok=True)
    artifacts_dir = project_dir / "artifacts"
    artifacts_dir.mkdir()
    timestamp = now()
    project = build_project(args.title, timestamp)
    write_json(project_dir / "learning-project.json", project)
    write_json(
        project_dir / "user-summary.json",
        {
            "project_id": project["project_meta"]["project_id"],
            "project_version": "0.1.0",
            "status": "created",
            "can_do": "pending confirmation",
            "capability_boundary": "pending confirmation",
            "total_hours": 0,
            "weekly_hours": 1,
            "estimated_weeks": 0,
            "stages": [],
            "main_resource_ids": [],
            "gaps": [],
            "conflicts": [],
            "exclusions": [],
            "user_skipped": [],
            "access_issues": [],
            "unverified_resources": [],
            "risks": [],
            "change_request_instructions": "Describe the changed goal, constraint, node, or resource preference.",
        },
    )
    for filename, node in ARTIFACTS.items():
        payload = {"node": node, "status": "not_started", "updated_at": timestamp, "data": {}}
        if filename == "quality-gate.json":
            payload["data"] = project["quality_gate"]
        if filename == "change-log.json":
            payload["data"] = []
        write_json(artifacts_dir / filename, payload)

    print(project_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
