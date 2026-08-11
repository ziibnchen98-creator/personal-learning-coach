#!/usr/bin/env python3
"""Validate a completed personalized learning project and optional user summary."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError as exc:  # pragma: no cover - explicit runtime failure
    raise SystemExit("jsonschema is required: python3 -m pip install jsonschema") from exc


REQUIRED_ARTIFACTS = [
    "route-decision.json",
    "learner-brief.json",
    "baseline-evidence.json",
    "target-contract.json",
    "external-references.json",
    "competency-tree.json",
    "knowledge-nodes.json",
    "query-plan.json",
    "resource-candidates.json",
    "resource-evaluations.json",
    "coverage-matrix.json",
    "route-plan.json",
    "challenges.json",
    "quality-gate.json",
    "user-review.json",
    "impact-report.json",
    "change-log.json",
]

DIMENSION_MINIMUMS = {
    "needs_target": 80,
    "baseline_diagnosis": 70,
    "competency_model": 80,
    "resource_research": 80,
    "resource_fit_coverage": 70,
    "route_sequencing": 70,
    "tasks_mastery": 80,
    "revision_update": 70,
    "structured_delivery": 70,
    "safety_privacy_rights": 70,
}
DIMENSION_WEIGHTS = {
    "needs_target": 12,
    "baseline_diagnosis": 10,
    "competency_model": 14,
    "resource_research": 16,
    "resource_fit_coverage": 12,
    "route_sequencing": 10,
    "tasks_mastery": 10,
    "revision_update": 6,
    "structured_delivery": 6,
    "safety_privacy_rights": 4,
}


def load_json(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def add(errors: list[str], code: str, message: str) -> None:
    errors.append(f"{code}: {message}")


def index(items: list[dict]) -> dict[str, dict]:
    return {item.get("id", ""): item for item in items if item.get("id")}


def find_cycle(nodes: dict[str, dict]) -> list[str] | None:
    state: dict[str, int] = {}
    stack: list[str] = []

    def visit(node_id: str) -> list[str] | None:
        state[node_id] = 1
        stack.append(node_id)
        for prerequisite in nodes[node_id].get("prerequisite_ids", []):
            if prerequisite not in nodes:
                continue
            if state.get(prerequisite) == 1:
                start = stack.index(prerequisite)
                return stack[start:] + [prerequisite]
            if state.get(prerequisite, 0) == 0:
                cycle = visit(prerequisite)
                if cycle:
                    return cycle
        stack.pop()
        state[node_id] = 2
        return None

    for node_id in nodes:
        if state.get(node_id, 0) == 0:
            cycle = visit(node_id)
            if cycle:
                return cycle
    return None


def validate_schema(project: dict, schema_path: Path, errors: list[str]) -> None:
    schema = load_json(schema_path)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for error in sorted(validator.iter_errors(project), key=lambda item: list(item.absolute_path)):
        location = ".".join(str(part) for part in error.absolute_path) or "$"
        add(errors, "SCHEMA", f"{location}: {error.message}")


def validate_semantics(project: dict, errors: list[str]) -> None:
    competencies = index(project.get("competencies", []))
    nodes = index(project.get("knowledge_nodes", []))
    resources = index(project.get("resources", []))
    stages = index(project.get("stages", []))
    challenges = index(project.get("challenges", []))
    sources = index(project.get("source_ledger", []))
    evidence_records = index(project.get("evidence_records", []))

    for name, collection in (("competencies", competencies), ("knowledge_nodes", nodes), ("stages", stages), ("challenges", challenges)):
        if not collection:
            add(errors, "PROJECT_EMPTY", f"completed project has no {name}")
    target = project.get("target_contract", {})
    if str(target.get("real_task", "")).lower().startswith("pending"):
        add(errors, "B-01", "real task is still pending")
    if not target.get("confirmed") and not target.get("assumptions"):
        add(errors, "TARGET_UNCONFIRMED", "target is neither confirmed nor bounded by explicit assumptions")

    typed_ids: list[str] = []
    for collection in (project.get("competencies", []), project.get("knowledge_nodes", []), project.get("resources", []), project.get("stages", []), project.get("challenges", []), project.get("risks", []), project.get("source_ledger", []), project.get("evidence_records", [])):
        typed_ids.extend(item.get("id", "") for item in collection)
    typed_ids.extend(item.get("change_id", "") for item in project.get("change_log", []))
    duplicates = sorted(item for item, count in Counter(typed_ids).items() if item and count > 1)
    if duplicates:
        add(errors, "ID_DUPLICATE", ", ".join(duplicates))
    evidence_targets = set(evidence_records) | set(resources) | set(challenges) | set(sources)
    for evidence_id in project.get("project_state", {}).get("evidence_ids", []):
        if evidence_id not in evidence_targets:
            add(errors, "EVIDENCE_REF", f"project_state -> {evidence_id}")
    for risk in project.get("risks", []):
        for evidence_id in risk.get("evidence_ids", []):
            if evidence_id not in evidence_targets:
                add(errors, "EVIDENCE_REF", f"{risk.get('id')} -> {evidence_id}")

    for competency in competencies.values():
        for prerequisite in competency.get("prerequisite_ids", []):
            if prerequisite not in competencies:
                add(errors, "COMP_REF", f"{competency['id']} -> {prerequisite}")
        evidence = competency.get("baseline_evidence", [])
        rendered = " ".join(str(item).lower() for item in evidence)
        if competency.get("baseline_status") == "verified_mastered" and (not evidence or any(term in rendered for term in ("self-report only", "self report only", "仅自评", "用户自评"))):
            add(errors, "B-02", f"{competency['id']} marks mastery without independent evidence")
        for source_id in competency.get("source_reference_ids", []):
            if source_id not in sources:
                add(errors, "COMP_SOURCE_REF", f"{competency['id']} -> {source_id}")
    competency_cycle = find_cycle(competencies)
    if competency_cycle:
        add(errors, "COMP_CYCLE", "competency dependency cycle: " + " -> ".join(competency_cycle))

    cycle = find_cycle(nodes)
    if cycle:
        add(errors, "B-08", "dependency cycle: " + " -> ".join(cycle))

    consumption_terms = ("watch", "read", "course complete", "看完", "观看", "阅读", "完成课程")
    for node in nodes.values():
        node_id = node["id"]
        for competency_id in node.get("competency_ids", []):
            if competency_id not in competencies:
                add(errors, "NODE_COMP_REF", f"{node_id} -> {competency_id}")
        for prerequisite in node.get("prerequisite_ids", []):
            if prerequisite not in nodes:
                add(errors, "NODE_PREREQ_REF", f"{node_id} -> {prerequisite}")
        for resource_id in node.get("resource_ids", []):
            if resource_id not in resources:
                add(errors, "NODE_RESOURCE_REF", f"{node_id} -> {resource_id}")
            elif node_id not in resources[resource_id].get("coverage_node_ids", []):
                add(errors, "RESOURCE_OWNERSHIP", f"{node_id} references {resource_id}, but resource does not cover the node")
        for challenge_id in node.get("challenge_ids", []):
            if challenge_id not in challenges:
                add(errors, "NODE_CHALLENGE_REF", f"{node_id} -> {challenge_id}")
            elif challenges[challenge_id].get("node_id") != node_id:
                add(errors, "CHALLENGE_OWNERSHIP", f"{node_id} references {challenge_id}, owned by {challenges[challenge_id].get('node_id')}")
        for unlock_id in node.get("unlock_ids", []):
            if unlock_id not in nodes:
                add(errors, "NODE_UNLOCK_REF", f"{node_id} -> {unlock_id}")
            elif node_id not in nodes[unlock_id].get("prerequisite_ids", []):
                add(errors, "NODE_UNLOCK_MISMATCH", f"{node_id} unlocks {unlock_id}, but is not its prerequisite")
        expected_unlocks = sorted(candidate_id for candidate_id, candidate in nodes.items() if node_id in candidate.get("prerequisite_ids", []))
        if sorted(node.get("unlock_ids", [])) != expected_unlocks:
            add(errors, "NODE_UNLOCK_MISMATCH", f"{node_id} unlock_ids {sorted(node.get('unlock_ids', []))} != {expected_unlocks}")
        if node.get("core"):
            for field in ("competency_ids", "resource_ids", "challenge_ids", "mastery_evidence"):
                if not node.get(field):
                    add(errors, "B-06", f"core {node_id} has no {field}")
            evidence = " ".join(node.get("mastery_evidence", [])).lower()
            if evidence and any(term in evidence for term in consumption_terms) and not any(term in evidence for term in ("deliver", "produce", "independent", "rubric", "作品", "产出", "独立", "评分")):
                add(errors, "B-07", f"core {node_id} uses consumption-only mastery evidence")
            for resource_id in node.get("resource_ids", []):
                resource = resources.get(resource_id, {})
                if resource.get("verification_status") != "verified" or resource.get("access_status") in {"unknown", "unavailable"}:
                    add(errors, "B-05", f"core {node_id} uses unverified or unavailable {resource_id}")
                if resource.get("status") != "selected":
                    add(errors, "B-06", f"core {node_id} uses non-selected {resource_id} ({resource.get('status')})")

    for resource in resources.values():
        resource_id = resource["id"]
        for node_id in resource.get("coverage_node_ids", []):
            if node_id not in nodes:
                add(errors, "RESOURCE_NODE_REF", f"{resource_id} -> {node_id}")
            elif resource_id not in nodes[node_id].get("resource_ids", []):
                add(errors, "RESOURCE_OWNERSHIP", f"{resource_id} covers {node_id}, but node does not link the resource")
        for fallback_id in resource.get("fallback_ids", []):
            if fallback_id not in resources:
                add(errors, "RESOURCE_FALLBACK_REF", f"{resource_id} -> {fallback_id}")
        for source_id in resource.get("source_ledger_ids", []):
            if source_id not in sources:
                add(errors, "RESOURCE_SOURCE_REF", f"{resource_id} -> {source_id}")
        if resource.get("verification_status") == "verified" and resource.get("access_status") in {"unavailable", "unknown"}:
            add(errors, "B-05", f"{resource_id} is verified but access is {resource.get('access_status')}")
        if resource.get("status") == "selected" and not resource.get("coverage_node_ids"):
            add(errors, "RESOURCE_COVERAGE", f"selected {resource_id} covers no node")
        if resource.get("status") == "rejected" and not resource.get("rejection_reason"):
            add(errors, "RESOURCE_REJECTION", f"rejected {resource_id} lacks reason")

    coverage_entries = project.get("coverage", [])
    coverage_by_node: dict[str, list[dict]] = defaultdict(list)
    for entry in coverage_entries:
        node_id = entry.get("node_id", "")
        coverage_by_node[node_id].append(entry)
        if node_id not in nodes:
            add(errors, "COVERAGE_NODE_REF", f"coverage -> {node_id}")
        for resource_id in entry.get("resource_ids", []):
            if resource_id not in resources:
                add(errors, "COVERAGE_RESOURCE_REF", f"{node_id} -> {resource_id}")
        if entry.get("status") in {"missing", "conflicted", "excluded", "user_skipped"} and not entry.get("rationale"):
            add(errors, "COVERAGE_REASON", f"{node_id} {entry.get('status')} lacks rationale")
    for node_id, node in nodes.items():
        if len(coverage_by_node.get(node_id, [])) != 1:
            add(errors, "COVERAGE_CARDINALITY", f"{node_id} has {len(coverage_by_node.get(node_id, []))} coverage entries")
        elif node.get("core") and coverage_by_node[node_id][0].get("status") in {"missing", "excluded", "user_skipped"}:
            add(errors, "B-06", f"core {node_id} coverage is {coverage_by_node[node_id][0].get('status')}")
        if len(coverage_by_node.get(node_id, [])) == 1:
            coverage_resources = sorted(coverage_by_node[node_id][0].get("resource_ids", []))
            if coverage_resources != sorted(node.get("resource_ids", [])):
                add(errors, "COVERAGE_RESOURCE_MISMATCH", f"{node_id} coverage resources {coverage_resources} != node resources {sorted(node.get('resource_ids', []))}")

    for challenge in challenges.values():
        challenge_id = challenge["id"]
        node_id = challenge.get("node_id")
        if node_id not in nodes:
            add(errors, "CHALLENGE_NODE_REF", f"{challenge_id} -> {node_id}")
        elif challenge_id not in nodes[node_id].get("challenge_ids", []):
            add(errors, "CHALLENGE_OWNERSHIP", f"{challenge_id} is not linked back from {node_id}")
        for remediation in challenge.get("remediation_node_ids", []):
            if remediation not in nodes:
                add(errors, "CHALLENGE_REMEDIATION_REF", f"{challenge_id} -> {remediation}")
        if not challenge.get("rubric"):
            add(errors, "B-06", f"{challenge_id} lacks rubric")
        if node_id in nodes and nodes[node_id].get("target_level") in {"transfer", "judge"} and not challenge.get("transfer_scenario"):
            add(errors, "CHALLENGE_TRANSFER", f"{challenge_id} lacks a changed-context transfer scenario")
        if node_id in nodes and nodes[node_id].get("target_level") == "judge" and not challenge.get("judgment_prompt"):
            add(errors, "CHALLENGE_JUDGMENT", f"{challenge_id} lacks an error or tradeoff judgment prompt")

    sequences = [stage.get("sequence") for stage in stages.values()]
    if len(sequences) != len(set(sequences)):
        add(errors, "STAGE_SEQUENCE", "stage sequence values are not unique")
    node_stage: dict[str, int] = {}
    for stage in stages.values():
        for node_id in stage.get("node_ids", []):
            if node_id not in nodes:
                add(errors, "STAGE_NODE_REF", f"{stage['id']} -> {node_id}")
            elif node_id in node_stage:
                add(errors, "STAGE_DUPLICATE_NODE", f"{node_id} appears in multiple stages")
            else:
                node_stage[node_id] = stage["sequence"]
        expected = sum(nodes[node_id]["estimated_hours"] for node_id in stage.get("node_ids", []) if node_id in nodes) + stage.get("integration_overhead_hours", 0)
        if not math.isclose(stage.get("estimated_hours", -1), expected, abs_tol=0.01):
            add(errors, "B-09", f"{stage['id']} hours {stage.get('estimated_hours')} != {expected}")
        unlock_prerequisites = stage.get("unlock_rule", {}).get("prerequisite_node_ids", [])
        for node_id in unlock_prerequisites:
            if node_id not in nodes:
                add(errors, "STAGE_UNLOCK_REF", f"{stage['id']} -> {node_id}")
        expected_unlock = sorted({prerequisite for node_id in stage.get("node_ids", []) if node_id in nodes for prerequisite in nodes[node_id].get("prerequisite_ids", []) if prerequisite not in stage.get("node_ids", [])})
        if sorted(unlock_prerequisites) != expected_unlock:
            add(errors, "STAGE_UNLOCK_MISMATCH", f"{stage['id']} unlock prerequisites {sorted(unlock_prerequisites)} != {expected_unlock}")
    for node_id, node in nodes.items():
        if node.get("track") == "main" and node_id not in node_stage:
            add(errors, "STAGE_MISSING_NODE", f"main node {node_id} is not staged")
        for prerequisite in node.get("prerequisite_ids", []):
            if node_id in node_stage and prerequisite in node_stage and node_stage[prerequisite] > node_stage[node_id]:
                add(errors, "B-08", f"{node_id} is staged before prerequisite {prerequisite}")
    expected_total = sum(stage.get("estimated_hours", 0) for stage in stages.values())
    if not math.isclose(project.get("project_meta", {}).get("total_hours", -1), expected_total, abs_tol=0.01):
        add(errors, "B-09", f"project total hours != stage total {expected_total}")

    for hint in project.get("presentation_hints", {}).get("nodes", []):
        node_id = hint.get("node_id")
        if node_id not in nodes:
            add(errors, "PRESENTATION_NODE_REF", f"presentation -> {node_id}")
        for prerequisite in hint.get("unlock_prerequisite_ids", []):
            if prerequisite not in nodes:
                add(errors, "PRESENTATION_UNLOCK_REF", f"{node_id} -> {prerequisite}")
        if node_id in nodes and sorted(hint.get("unlock_prerequisite_ids", [])) != sorted(nodes[node_id].get("prerequisite_ids", [])):
            add(errors, "B-14", f"presentation prerequisites diverge for {node_id}")

    gate = project.get("quality_gate", {})
    if gate.get("status") != "SHIP":
        add(errors, "B-18", f"quality gate is {gate.get('status')}")
    if gate.get("blockers"):
        add(errors, "QUALITY_BLOCKERS", "quality gate still lists blockers")
    if gate.get("score", 0) < 85:
        add(errors, "QUALITY_SCORE", f"score {gate.get('score', 0)} is below 85")
    dimensions = gate.get("dimension_scores", {})
    for dimension, minimum in DIMENSION_MINIMUMS.items():
        value = dimensions.get(dimension)
        if not isinstance(value, (int, float)) or value < minimum:
            add(errors, "QUALITY_DIMENSION", f"{dimension}={value!r}, minimum {minimum}")
    if all(isinstance(dimensions.get(name), (int, float)) for name in DIMENSION_WEIGHTS):
        weighted_score = sum(dimensions[name] * weight for name, weight in DIMENSION_WEIGHTS.items()) / 100
        if not math.isclose(gate.get("score", -1), weighted_score, abs_tol=0.05):
            add(errors, "QUALITY_SCORE", f"score {gate.get('score')} != weighted dimension score {weighted_score:.2f}")
    cases = {item.get("id"): item for item in gate.get("acceptance_cases", [])}
    if not cases:
        add(errors, "QUALITY_CASES", "no project-relevant acceptance case is recorded")
    failed_cases = sorted(case_id for case_id, item in cases.items() if item.get("status") != "passed" or not item.get("evidence_refs"))
    if failed_cases:
        add(errors, "QUALITY_CASES", "not passed or lacks evidence: " + ", ".join(failed_cases))
    for case_id, item in cases.items():
        for evidence_id in item.get("evidence_refs", []):
            if evidence_id not in evidence_records:
                add(errors, "QUALITY_CASES", f"{case_id} -> missing {evidence_id}")


def validate_summary(project: dict, summary: dict, errors: list[str]) -> None:
    meta = project.get("project_meta", {})
    expected = {
        "project_id": meta.get("project_id"),
        "project_version": meta.get("version"),
        "status": meta.get("status"),
        "capability_boundary": project.get("target_contract", {}).get("capability_boundary"),
        "can_do": project.get("target_contract", {}).get("capability_statement"),
        "total_hours": meta.get("total_hours"),
        "weekly_hours": project.get("learner_profile", {}).get("constraints", {}).get("weekly_hours"),
    }
    for field, value in expected.items():
        if summary.get(field) != value:
            add(errors, "B-13", f"summary {field}={summary.get(field)!r} != project {value!r}")

    project_stages = sorted(project.get("stages", []), key=lambda item: item.get("sequence", 0))
    summary_stages = summary.get("stages", [])
    if len(project_stages) != len(summary_stages):
        add(errors, "B-13", "summary stage count differs")
    else:
        for expected_stage, actual_stage in zip(project_stages, summary_stages):
            if (actual_stage.get("id"), actual_stage.get("title"), actual_stage.get("hours"), actual_stage.get("capability_result")) != (expected_stage.get("id"), expected_stage.get("title"), expected_stage.get("estimated_hours"), expected_stage.get("capability_increment")):
                add(errors, "B-13", f"summary stage differs for {expected_stage.get('id')}")

    coverage = project.get("coverage", [])
    disclosure_map = {"gaps": "missing", "conflicts": "conflicted", "exclusions": "excluded"}
    for summary_field, status in disclosure_map.items():
        expected_ids = sorted(entry.get("node_id") for entry in coverage if entry.get("status") == status)
        actual_ids = sorted(summary.get(summary_field, []))
        if actual_ids != expected_ids:
            add(errors, "B-13", f"summary {summary_field} {actual_ids} != {expected_ids}")
    expected_skipped = sorted(entry.get("node_id") for entry in coverage if entry.get("status") == "user_skipped")
    if sorted(summary.get("user_skipped", [])) != expected_skipped:
        add(errors, "B-13", f"summary user_skipped {sorted(summary.get('user_skipped', []))} != {expected_skipped}")
    expected_access = sorted(item.get("id") for item in project.get("resources", []) if item.get("status") == "unavailable" or item.get("access_status") == "unavailable")
    if sorted(summary.get("access_issues", [])) != expected_access:
        add(errors, "B-13", f"summary access_issues {sorted(summary.get('access_issues', []))} != {expected_access}")
    expected_unverified = sorted(item.get("id") for item in project.get("resources", []) if item.get("verification_status") != "verified" or item.get("status") == "needs_verification")
    if sorted(summary.get("unverified_resources", [])) != expected_unverified:
        add(errors, "B-13", f"summary unverified_resources {sorted(summary.get('unverified_resources', []))} != {expected_unverified}")

    weekly = expected["weekly_hours"]
    if isinstance(weekly, (int, float)) and weekly > 0:
        expected_weeks = math.ceil((meta.get("total_hours", 0) / weekly) * 10) / 10
        if not math.isclose(summary.get("estimated_weeks", -1), expected_weeks, abs_tol=0.01):
            add(errors, "B-13", f"summary estimated_weeks != {expected_weeks}")
    selected_resources = sorted(item.get("id") for item in project.get("resources", []) if item.get("status") == "selected")
    if sorted(summary.get("main_resource_ids", [])) != selected_resources:
        add(errors, "B-13", "summary main_resource_ids differ from selected resources")
    risk_ids = sorted(item.get("id") for item in project.get("risks", []))
    if sorted(summary.get("risks", [])) != risk_ids:
        add(errors, "B-13", "summary risk IDs differ from project risks")
    if not str(summary.get("change_request_instructions", "")).strip():
        add(errors, "B-13", "summary lacks change_request_instructions")


def validate_artifacts(project_path: Path, project: dict, errors: list[str]) -> None:
    artifacts = project_path.parent / "artifacts"
    for filename in REQUIRED_ARTIFACTS:
        path = artifacts / filename
        if not path.is_file():
            add(errors, "ARTIFACT_MISSING", str(path))
            continue
        try:
            artifact = load_json(path)
            if filename not in {"change-log.json"} and artifact.get("status") not in {"passed", "superseded"}:
                add(errors, "ARTIFACT_STATUS", f"{filename} is {artifact.get('status')}")
            if filename not in {"change-log.json"} and artifact.get("data") in (None, {}, []):
                add(errors, "ARTIFACT_EVIDENCE", f"{filename} has no saved evidence")
        except (json.JSONDecodeError, OSError, AttributeError) as exc:
            add(errors, "ARTIFACT_INVALID", f"{filename}: {exc}")
    quality_path = artifacts / "quality-gate.json"
    if quality_path.is_file():
        try:
            saved = load_json(quality_path)
            saved_gate = saved.get("data", saved) if isinstance(saved, dict) else saved
            if saved_gate != project.get("quality_gate", {}):
                add(errors, "B-18", "saved quality-gate data differs from project")
        except (json.JSONDecodeError, OSError, AttributeError) as exc:
            add(errors, "ARTIFACT_INVALID", f"quality-gate.json: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--schema", type=Path)
    parser.add_argument("--preflight", action="store_true", help="Allow ready status before the final delivered-state recheck")
    args = parser.parse_args()

    project_path = args.project.expanduser().resolve()
    schema_path = args.schema or (Path(__file__).resolve().parent.parent / "assets" / "learning-project.schema.json")
    errors: list[str] = []
    try:
        project = load_json(project_path)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL\nJSON: {exc}")
        return 1

    validate_schema(project, schema_path, errors)
    validate_semantics(project, errors)
    validate_artifacts(project_path, project, errors)
    try:
        summary = load_json(args.summary.expanduser().resolve())
        validate_summary(project, summary, errors)
    except (OSError, json.JSONDecodeError) as exc:
        add(errors, "SUMMARY", str(exc))
    meta = project.get("project_meta", {})
    gate = project.get("quality_gate", {})
    allowed_status = {"ready", "delivered"} if args.preflight else {"delivered"}
    if meta.get("status") not in allowed_status:
        add(errors, "DELIVERY_STATUS", f"project status {meta.get('status')!r} not in {sorted(allowed_status)}")
    if meta.get("checked_at") is None or gate.get("checked_at") is None:
        add(errors, "DELIVERY_TIMESTAMP", "project and quality gate checked_at must be set")

    if errors:
        print(f"FAIL ({len(errors)} errors)")
        for error in errors:
            print(f"- {error}")
        return 1
    mode = "preflight" if args.preflight else "final delivery"
    print(f"PASS ({mode}): schema, IDs, references, DAG, coverage, challenges, workload, presentation, quality gate, artifacts, and summary are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
