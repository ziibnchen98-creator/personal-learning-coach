#!/usr/bin/env python3
"""Persist one unresolved route fork so a later process can resume safely."""

from __future__ import annotations

import argparse
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def write_atomic(path: Path, value: object) -> None:
    descriptor, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except BaseException:
        Path(temporary_name).unlink(missing_ok=True)
        raise


def mirror(path: Path, node: str, data: object, timestamp: str) -> None:
    write_atomic(path, {"node": node, "status": "passed", "updated_at": timestamp, "data": data})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", type=Path)
    parser.add_argument("--surface-request", required=True)
    parser.add_argument("--hypothesis", required=True)
    parser.add_argument("--use-context", required=True)
    parser.add_argument("--question", required=True)
    parser.add_argument("--option", action="append", required=True)
    parser.add_argument("--impacts", default="target,scope,resource,acceptance")
    parser.add_argument("--next-action", required=True)
    args = parser.parse_args()

    if len(args.option) < 2:
        parser.error("at least two --option values are required for a genuine fork")
    impacts = [item.strip() for item in args.impacts.split(",") if item.strip()]
    allowed_impacts = {"target", "scope", "sequence", "resource", "workload", "acceptance"}
    if not impacts or any(item not in allowed_impacts for item in impacts):
        parser.error("--impacts contains an unsupported route impact")

    project_dir = args.project_dir.expanduser().resolve()
    project_path = project_dir / "learning-project.json"
    summary_path = project_dir / "user-summary.json"
    artifacts = project_dir / "artifacts"
    project = load(project_path)
    summary = load(summary_path)
    timestamp = now()
    evidence_id = "evidence-route-fork"
    unknown_id = "unknown-route-fork"
    trace_id = "decision-pause-route-fork"

    evidence_record = {
        "id": evidence_id, "type": "user_confirmation", "source": "current user request",
        "result": f"Two or more materially different endpoints remain: {' | '.join(args.option)}",
        "checked_at": timestamp, "confidence": 1.0,
    }
    required_evidence_fields = {"id", "type", "source", "result", "checked_at", "confidence"}
    evidence = [
        item for item in project.get("evidence_records", [])
        if item.get("id") != evidence_id and required_evidence_fields.issubset(item)
    ]
    evidence.append(evidence_record)
    hypothesis = {
        "version": "0.2.0", "surface_request": args.surface_request,
        "hypothesized_real_task": args.hypothesis, "use_context": args.use_context,
        "supporting_evidence_ids": [evidence_id],
        "inference_notes": ["The endpoint cannot be inferred because the saved options require different routes"],
        "highest_value_unknown_id": unknown_id, "validation_action": "ASK", "confidence": 0.5,
        "updated_at": timestamp,
    }
    unknown = {
        "id": unknown_id, "question": args.question, "decision_impacts": impacts,
        "status": "open", "resolution": "", "evidence_ids": [evidence_id], "updated_at": timestamp,
        "options": args.option,
    }
    sufficiency = {
        "status": "insufficient", "rationale": "The saved endpoint choice materially changes the route",
        "remaining_unknown_ids": [unknown_id], "route_safe_under_assumptions": False, "decided_at": timestamp,
    }
    trace = [item for item in project.get("decision_trace", []) if item.get("id") != trace_id]
    trace.append({
        "id": trace_id, "timestamp": timestamp, "observation": args.surface_request,
        "goal_hypothesis_version": "0.2.0", "evidence_ids": [evidence_id], "action": "ASK",
        "reason": "Each saved option changes target, resources, tasks, and acceptance",
        "result": "Checkpoint saved before asking one necessary decision",
        "judgement_update": "Understanding remains insufficient only at the endpoint fork",
        "next_action": args.next_action, "trigger": "user_input",
    })

    project["project_meta"].update({"status": "discovering", "updated_at": timestamp, "current_node": "N01"})
    project["project_state"].update({
        "current_objective": "Resolve the saved route-changing endpoint fork",
        "confirmed_facts": [args.surface_request], "unknowns": [unknown_id], "blockers": [unknown_id],
        "evidence_ids": [evidence_id], "next_action": args.next_action, "updated_at": timestamp,
    })
    project["learner_profile"].update({"goal": args.surface_request, "context": args.use_context})
    if not isinstance(project["learner_profile"].get("constraints", {}).get("weekly_hours"), (int, float)):
        project["learner_profile"]["constraints"]["weekly_hours"] = 1
        project["project_state"]["assumptions"] = ["One weekly hour is a temporary scaffold value until the endpoint is chosen"]
    project["goal_hypothesis"] = hypothesis
    project["route_changing_unknowns"] = [unknown]
    project["sufficiency_decision"] = sufficiency
    project["decision_trace"] = trace
    project["evidence_records"] = evidence
    project["target_contract"].update({
        "real_task": "Awaiting endpoint decision", "capability_statement": "Awaiting endpoint decision",
        "capability_boundary": "No route is selected until the user resolves the saved fork", "confirmed": False,
    })
    summary.update({
        "status": "discovering", "goal": args.surface_request, "real_task": "Awaiting endpoint decision",
        "can_do": "Awaiting endpoint decision", "capability_boundary": project["target_contract"]["capability_boundary"],
    })

    write_atomic(project_path, project)
    write_atomic(summary_path, summary)
    mirror(artifacts / "goal-hypothesis.json", "AGENT", hypothesis, timestamp)
    mirror(artifacts / "sufficiency-decision.json", "AGENT", sufficiency, timestamp)
    mirror(artifacts / "decision-trace.json", "AGENT", trace, timestamp)
    mirror(artifacts / "route-decision.json", "N00", {"route": "full_project", "reason": "Saved genuine endpoint fork", "unknown": unknown}, timestamp)
    mirror(artifacts / "learner-brief.json", "N01", project["learner_profile"], timestamp)
    mirror(artifacts / "target-contract.json", "N03", project["target_contract"], timestamp)
    print(project_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
