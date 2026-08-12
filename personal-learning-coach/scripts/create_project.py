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
    "goal-hypothesis.json": "AGENT",
    "sufficiency-decision.json": "AGENT",
    "decision-trace.json": "AGENT",
    "dependency-challenges.json": "AGENT",
    "research-runs.json": "N07",
    "inspection-evidence.json": "N08",
    "schedule-blocks.json": "N11",
    "render-manifest.json": "N15",
    "modification-gate.json": "N13",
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
        "goal_hypothesis": {
            "version": "0.1.0", "surface_request": title,
            "hypothesized_real_task": "pending discovery", "use_context": "pending discovery",
            "supporting_evidence_ids": [], "inference_notes": ["Initial scaffold assumption"],
            "highest_value_unknown_id": "unknown-real-task", "validation_action": "ASK",
            "confidence": 0, "updated_at": timestamp,
        },
        "route_changing_unknowns": [{
            "id": "unknown-real-task", "question": "What real outcome should this learning enable?",
            "decision_impacts": ["target", "scope", "resource", "acceptance"], "status": "open",
            "resolution": "", "evidence_ids": [], "updated_at": timestamp,
        }],
        "sufficiency_decision": {
            "status": "insufficient", "rationale": "Real task and success evidence are not known yet",
            "remaining_unknown_ids": ["unknown-real-task"], "route_safe_under_assumptions": False,
            "decided_at": timestamp,
        },
        "decision_trace": [{
            "id": "decision-initial-route", "timestamp": timestamp, "observation": title,
            "goal_hypothesis_version": "0.1.0", "evidence_ids": [], "action": "ASK",
            "reason": "The real task changes the entire route", "result": "Awaiting route-changing answer",
            "judgement_update": "Understanding remains insufficient", "next_action": "Ask one route-changing question",
            "trigger": "user_input",
        }],
        "dependency_challenges": [],
        "research_runs": [],
        "inspection_evidence": [],
        "schedule_blocks": [],
        "render_manifest": {
            "renderer_version": "1.0.0", "source_project_id": f"proj-{slugify(title)}",
            "source_project_version": "0.1.0", "source_summary_version": "0.1.0",
            "generated_at": timestamp,
            "html_filename": "learning-plan.html", "status": "pending",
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
        "modification_gate": {"status": "BLOCK", "checked_at": None, "hard_blockers": ["not_run"], "score": 0, "dimension_scores": {"active_understanding": 0, "question_sufficiency": 0, "dependency_correction": 0, "agent_autonomy": 0, "research_selection": 0, "schedule_actions": 0, "page_consistency": 0, "state_traceability": 0}, "acceptance_cases": []},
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
            "summary_version": "0.1.0",
            "status": "created",
            "goal": "pending discovery",
            "real_task": "pending confirmation",
            "assumptions": [],
            "can_do": "pending confirmation",
            "capability_boundary": "pending confirmation",
            "total_hours": 0,
            "weekly_hours": 1,
            "estimated_weeks": 0,
            "stages": [],
            "schedule_block_ids": [],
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
        mirrored = {
            "goal-hypothesis.json": "goal_hypothesis", "sufficiency-decision.json": "sufficiency_decision",
            "decision-trace.json": "decision_trace", "dependency-challenges.json": "dependency_challenges",
            "research-runs.json": "research_runs", "inspection-evidence.json": "inspection_evidence",
            "schedule-blocks.json": "schedule_blocks", "render-manifest.json": "render_manifest",
            "modification-gate.json": "modification_gate",
        }
        if filename in mirrored:
            payload["data"] = project[mirrored[filename]]
        if filename == "quality-gate.json":
            payload["data"] = project["quality_gate"]
        if filename == "change-log.json":
            payload["data"] = []
        write_json(artifacts_dir / filename, payload)

    print(project_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
