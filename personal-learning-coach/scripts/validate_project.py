#!/usr/bin/env python3
"""Validate a completed personalized learning project and optional user summary."""

from __future__ import annotations

import argparse
import ipaddress
import json
import math
import re
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path
from urllib.parse import urlparse

from render_learning_plan import build_manifest, render_document

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError as exc:  # pragma: no cover - explicit runtime failure
    raise SystemExit("jsonschema is required: python3 -m pip install jsonschema") from exc


REQUIRED_ARTIFACTS = [
    "goal-hypothesis.json",
    "sufficiency-decision.json",
    "decision-trace.json",
    "dependency-challenges.json",
    "research-runs.json",
    "inspection-evidence.json",
    "schedule-blocks.json",
    "render-manifest.json",
    "modification-gate.json",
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

ARTIFACT_MIRRORS = {
    "goal-hypothesis.json": "goal_hypothesis",
    "sufficiency-decision.json": "sufficiency_decision",
    "decision-trace.json": "decision_trace",
    "dependency-challenges.json": "dependency_challenges",
    "research-runs.json": "research_runs",
    "inspection-evidence.json": "inspection_evidence",
    "schedule-blocks.json": "schedule_blocks",
    "render-manifest.json": "render_manifest",
    "modification-gate.json": "modification_gate",
    "quality-gate.json": "quality_gate",
    "change-log.json": "change_log",
}

MODIFICATION_WEIGHTS = {
    "active_understanding": 14,
    "question_sufficiency": 14,
    "dependency_correction": 14,
    "agent_autonomy": 14,
    "research_selection": 20,
    "schedule_actions": 10,
    "page_consistency": 10,
    "state_traceability": 4,
}
MODIFICATION_MINIMUMS = {name: (80 if position < 7 else 0) for position, name in enumerate(MODIFICATION_WEIGHTS)}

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


def valid_web_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        return False
    hostname = parsed.hostname.lower().rstrip(".")
    reserved_names = {"localhost", "example.com", "example.org", "example.net"}
    reserved_suffixes = (".example.com", ".example.org", ".example.net", ".test", ".invalid", ".localhost")
    if hostname in reserved_names or hostname.endswith(reserved_suffixes):
        return False
    try:
        address = ipaddress.ip_address(hostname)
    except ValueError:
        return True
    return not (address.is_private or address.is_loopback or address.is_link_local or address.is_reserved or address.is_unspecified)


def has_content(value: object) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return value is not None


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
    for collection in (
        project.get("competencies", []), project.get("knowledge_nodes", []), project.get("resources", []),
        project.get("stages", []), project.get("challenges", []), project.get("risks", []),
        project.get("source_ledger", []), project.get("evidence_records", []), project.get("route_changing_unknowns", []),
        project.get("decision_trace", []), project.get("dependency_challenges", []), project.get("research_runs", []),
        project.get("inspection_evidence", []), project.get("schedule_blocks", []),
    ):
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
    dependency_challenge_ids = set(index(project.get("dependency_challenges", [])))
    for entry in coverage_entries:
        node_id = entry.get("node_id", "")
        coverage_by_node[node_id].append(entry)
        if node_id not in nodes:
            add(errors, "COVERAGE_NODE_REF", f"coverage -> {node_id}")
        for resource_id in entry.get("resource_ids", []):
            if resource_id not in resources:
                add(errors, "COVERAGE_RESOURCE_REF", f"{node_id} -> {resource_id}")
        for challenge_id in entry.get("dependency_challenge_ids", []):
            if challenge_id not in dependency_challenge_ids:
                add(errors, "COVERAGE_DEPENDENCY_REF", f"{node_id} -> {challenge_id}")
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
        "goal": project.get("learner_profile", {}).get("goal"),
        "real_task": project.get("target_contract", {}).get("real_task"),
        "assumptions": project.get("target_contract", {}).get("assumptions"),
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
    expected_access = sorted(
        item.get("id") for item in project.get("resources", [])
        if item.get("status") == "unavailable" or item.get("access_status") in {"unavailable", "paid", "login_required", "region_limited"}
    )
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
    expected_blocks = [item.get("id") for item in sorted(project.get("schedule_blocks", []), key=lambda item: item.get("sequence", 0))]
    if summary.get("schedule_block_ids", []) != expected_blocks:
        add(errors, "B-13", "summary schedule_block_ids differ from ordered project schedule")
    risk_ids = sorted(item.get("id") for item in project.get("risks", []))
    if sorted(summary.get("risks", [])) != risk_ids:
        add(errors, "B-13", "summary risk IDs differ from project risks")
    if not str(summary.get("change_request_instructions", "")).strip():
        add(errors, "B-13", "summary lacks change_request_instructions")


def validate_agent_and_research(project: dict, errors: list[str]) -> None:
    evidence = index(project.get("evidence_records", []))
    nodes = index(project.get("knowledge_nodes", []))
    resources = index(project.get("resources", []))
    risks = index(project.get("risks", []))
    coverage = {item.get("node_id"): item for item in project.get("coverage", [])}
    unknowns = index(project.get("route_changing_unknowns", []))
    runs = index(project.get("research_runs", []))
    inspections = index(project.get("inspection_evidence", []))

    hypothesis = project.get("goal_hypothesis", {})
    for field in ("surface_request", "hypothesized_real_task", "use_context", "inference_notes"):
        if not hypothesis.get(field):
            add(errors, "MB-02", f"goal hypothesis lacks {field}")
    if str(hypothesis.get("hypothesized_real_task", "")).lower().startswith("pending"):
        add(errors, "MB-02", "goal hypothesis still has a pending real task")
    for evidence_id in hypothesis.get("supporting_evidence_ids", []):
        if evidence_id not in evidence:
            add(errors, "AGENT_EVIDENCE_REF", f"goal_hypothesis -> {evidence_id}")
    highest_unknown = hypothesis.get("highest_value_unknown_id")
    if highest_unknown is not None and highest_unknown not in unknowns:
        add(errors, "AGENT_UNKNOWN_REF", f"goal_hypothesis -> {highest_unknown}")

    sufficiency = project.get("sufficiency_decision", {})
    if not str(sufficiency.get("rationale", "")).strip():
        add(errors, "MB-05", "sufficiency decision lacks rationale")
    if sufficiency.get("status") not in {"sufficient", "bounded"}:
        add(errors, "MB-05", f"delivery sufficiency is {sufficiency.get('status')!r}")
    remaining = sufficiency.get("remaining_unknown_ids", [])
    for unknown_id in remaining:
        if unknown_id not in unknowns:
            add(errors, "AGENT_UNKNOWN_REF", f"sufficiency_decision -> {unknown_id}")
        elif unknowns[unknown_id].get("status") == "open":
            add(errors, "MB-02", f"route-changing unknown remains open: {unknown_id}")
    for unknown in unknowns.values():
        if not unknown.get("decision_impacts"):
            add(errors, "MB-04", f"route-changing unknown {unknown.get('id')} lacks decision impacts")
        if unknown.get("status") == "open":
            add(errors, "MB-25", f"open route-changing unknown is not resolved or bounded: {unknown.get('id')}")
        for evidence_id in unknown.get("evidence_ids", []):
            if evidence_id not in evidence:
                add(errors, "AGENT_EVIDENCE_REF", f"{unknown.get('id')} -> {evidence_id}")

    trace = project.get("decision_trace", [])
    if not trace:
        add(errors, "MB-27", "decision trace is empty")
    for entry in trace:
        missing = [field for field in ("observation", "action", "reason", "result", "judgement_update", "next_action") if not str(entry.get(field, "")).strip()]
        if missing:
            add(errors, "MB-27", f"{entry.get('id')} lacks {', '.join(missing)}")
        if not entry.get("evidence_ids"):
            add(errors, "MB-27", f"{entry.get('id')} has no referenced evidence")
        for evidence_id in entry.get("evidence_ids", []):
            if evidence_id not in evidence:
                add(errors, "AGENT_EVIDENCE_REF", f"{entry.get('id')} -> {evidence_id}")
    if trace and not any(entry.get("evidence_ids") for entry in trace):
        add(errors, "MB-27", "decision trace has no referenced evidence")

    dependency_records = index(project.get("dependency_challenges", []))
    for challenge in dependency_records.values():
        for node_id in challenge.get("node_ids", []):
            if node_id not in nodes:
                add(errors, "DEPENDENCY_NODE_REF", f"{challenge.get('id')} -> {node_id}")
        for evidence_id in challenge.get("decision_evidence_ids", []):
            if evidence_id not in evidence:
                add(errors, "DEPENDENCY_EVIDENCE_REF", f"{challenge.get('id')} -> {evidence_id}")
        if challenge.get("user_decision") == "insisted_skip":
            required_impacts = ("capability_boundary_impact", "task_impact", "acceptance_impact")
            if any(not str(challenge.get(field, "")).strip() for field in required_impacts):
                add(errors, "MB-08", f"{challenge.get('id')} does not shrink boundary, task, and acceptance")
            for node_id in challenge.get("node_ids", []):
                item = coverage.get(node_id, {})
                if item.get("status") != "user_skipped" or challenge.get("id") not in item.get("dependency_challenge_ids", []):
                    add(errors, "MB-08", f"{challenge.get('id')} skip is not mirrored by user_skipped coverage for {node_id}")

    if not runs:
        add(errors, "MB-11", "no research runs are saved")
    channels: dict[str, list[dict]] = defaultdict(list)
    for run in runs.values():
        channels[run.get("channel", "")].append(run)
        status = run.get("status")
        if status == "completed" and (len(str(run.get("query", "")).strip()) < 8 or not run.get("result_urls")):
            add(errors, "MB-11", f"completed research run {run.get('id')} lacks query or result URLs")
        for result_url in run.get("result_urls", []):
            if not valid_web_url(result_url):
                add(errors, "MB-11", f"research run {run.get('id')} has a non-web result URL")
        if status == "failed" and not str(run.get("failure", "")).strip():
            add(errors, "B-17", f"failed research run {run.get('id')} lacks failure evidence")
        if status == "not_applicable" and not str(run.get("skip_reason", "")).strip():
            add(errors, "RESEARCH_CHANNEL", f"not-applicable run {run.get('id')} lacks skip reason")
    for channel, blocker in (
        ("open_web", "MB-11"), ("course_official", "MB-13"), ("community", "MB-15"),
        ("youtube", "MB-14"), ("practice", "MB-18"),
    ):
        if channel not in channels:
            add(errors, blocker, f"research channel {channel} was neither attempted nor marked not applicable")

    for inspection in inspections.values():
        resource_id = inspection.get("resource_id")
        if resource_id not in resources:
            add(errors, "INSPECTION_RESOURCE_REF", f"{inspection.get('id')} -> {resource_id}")
        if not valid_web_url(inspection.get("url")):
            add(errors, "MB-12", f"inspection {inspection.get('id')} has a non-web URL")
        if len(str(inspection.get("observed", "")).strip()) < 20 or not str(inspection.get("locator", "")).strip():
            add(errors, "MB-12", f"inspection {inspection.get('id')} lacks substantive observed content or locator")
        for run_id in inspection.get("research_run_ids", []):
            if run_id not in runs:
                add(errors, "INSPECTION_RUN_REF", f"{inspection.get('id')} -> {run_id}")
        for node_id in inspection.get("coverage_node_ids", []):
            if node_id not in nodes:
                add(errors, "INSPECTION_NODE_REF", f"{inspection.get('id')} -> {node_id}")
        if resource_id in resources:
            resource = resources[resource_id]
            inspection_run_ids = inspection.get("research_run_ids", [])
            alternate_is_traced = (
                bool(inspection_run_ids)
                and set(inspection_run_ids).issubset(set(resource.get("research_run_ids", [])))
                and any(inspection.get("url") in runs.get(run_id, {}).get("result_urls", []) for run_id in inspection_run_ids)
            )
            if inspection.get("url") != resource.get("url") and not alternate_is_traced:
                add(errors, "MB-12", f"inspection {inspection.get('id')} URL is neither the resource URL nor a traced alternate")
            inspected_nodes = set(inspection.get("coverage_node_ids", []))
            resource_nodes = set(resource.get("coverage_node_ids", []))
            is_selected_main = resource.get("status") == "selected" and resource.get("resource_role") in {"backbone", "stage_main"}
            if is_selected_main and (not inspected_nodes or not inspected_nodes.issubset(resource_nodes)):
                add(errors, "MB-12", f"inspection {inspection.get('id')} does not substantively cover its resource nodes")

    main_roles = {"backbone", "stage_main"}
    selected = [item for item in resources.values() if item.get("status") == "selected"]
    for resource in selected:
        resource_id = resource.get("id")
        if not valid_web_url(resource.get("url")):
            add(errors, "B-05", f"selected resource {resource_id} uses a non-http(s) URL")
        run_ids = resource.get("research_run_ids", [])
        inspection_ids = resource.get("inspection_evidence_ids", [])
        if not run_ids or any(run_id not in runs for run_id in run_ids):
            add(errors, "MB-11", f"selected resource {resource_id} lacks resolvable research runs")
        elif not any(resource.get("url") in runs[run_id].get("result_urls", []) for run_id in run_ids):
            add(errors, "MB-11", f"selected resource {resource_id} URL is absent from its research results")
        if resource.get("resource_role") in main_roles:
            if not inspection_ids or any(item_id not in inspections for item_id in inspection_ids):
                add(errors, "MB-12", f"main resource {resource_id} lacks resolvable content inspection")
            elif all(inspections[item_id].get("evidence_type") == "metadata" for item_id in inspection_ids):
                add(errors, "MB-12", f"main resource {resource_id} was inspected only as metadata")
        if run_ids and all(runs.get(run_id, {}).get("channel") == "community" for run_id in run_ids):
            add(errors, "MB-15", f"selected resource {resource_id} relies only on community discovery")
        for run_id in run_ids:
            if run_id not in runs:
                add(errors, "RESOURCE_RUN_REF", f"{resource_id} -> {run_id}")
        for inspection_id in inspection_ids:
            if inspection_id not in inspections:
                add(errors, "RESOURCE_INSPECTION_REF", f"{resource_id} -> {inspection_id}")
            elif inspections[inspection_id].get("resource_id") != resource_id:
                add(errors, "RESOURCE_INSPECTION_REF", f"{resource_id} does not own {inspection_id}")
        for risk_id in resource.get("risk_ids", []):
            if risk_id not in risks:
                add(errors, "RESOURCE_RISK_REF", f"{resource_id} -> {risk_id}")
        if resource.get("resource_role") in main_roles and resource.get("impact_level") == "high" and not resource.get("fallback_ids") and not resource.get("risk_ids"):
            add(errors, "MB-16", f"high-impact main resource {resource_id} has no fallback or disclosed risk")
    if selected and not any(item.get("resource_role") == "backbone" for item in selected):
        course_exemption = any(item.get("channel") == "course_official" and item.get("status") == "not_applicable" and item.get("skip_reason") for item in runs.values())
        if not course_exemption:
            add(errors, "MB-13", "complete route has no backbone resource or recorded course-path exemption")


def validate_schedule_and_modification(project: dict, errors: list[str]) -> None:
    nodes = index(project.get("knowledge_nodes", []))
    resources = index(project.get("resources", []))
    stages = index(project.get("stages", []))
    risks = index(project.get("risks", []))
    blocks = project.get("schedule_blocks", [])
    block_ids = [item.get("id") for item in blocks]
    if len(block_ids) != len(set(block_ids)):
        add(errors, "SCHEDULE_ID", "schedule block IDs are not unique")
    sequences = [item.get("sequence") for item in blocks]
    if len(sequences) != len(set(sequences)):
        add(errors, "SCHEDULE_SEQUENCE", "schedule block sequence values are not unique")
    if sequences != list(range(1, len(blocks) + 1)):
        add(errors, "SCHEDULE_SEQUENCE", "schedule blocks must be stored in contiguous sequence order starting at 1")
    staged_hours: dict[str, float] = defaultdict(float)
    scheduled_nodes: set[str] = set()
    scheduled_main_resources: set[str] = set()
    for block in blocks:
        block_id = block.get("id")
        stage_id = block.get("stage_id")
        if stage_id not in stages:
            add(errors, "SCHEDULE_STAGE_REF", f"{block_id} -> {stage_id}")
        for node_id in block.get("node_ids", []):
            if node_id not in nodes:
                add(errors, "SCHEDULE_NODE_REF", f"{block_id} -> {node_id}")
            else:
                scheduled_nodes.add(node_id)
                if stage_id in stages and node_id not in stages[stage_id].get("node_ids", []):
                    add(errors, "SCHEDULE_STAGE_NODE", f"{block_id} places {node_id} outside {stage_id}")
        material_hours = 0.0
        if not block.get("resource_ranges"):
            add(errors, "MB-17", f"{block_id} has no exact resource range")
        for resource_range in block.get("resource_ranges", []):
            resource_id = resource_range.get("resource_id")
            resource = resources.get(resource_id)
            if resource is None:
                add(errors, "SCHEDULE_RESOURCE_REF", f"{block_id} -> {resource_id}")
                continue
            if resource_range.get("url") != resource.get("url"):
                add(errors, "MB-22", f"{block_id} URL differs from resource {resource_id}")
            if not valid_web_url(resource_range.get("url")):
                add(errors, "MB-22", f"{block_id} resource {resource_id} uses a non-http(s) URL")
            if not str(resource_range.get("locator", "")).strip():
                add(errors, "MB-17", f"{block_id} resource {resource_id} lacks chapter/lesson/timestamp locator")
            material_hours += float(resource_range.get("duration_hours", 0) or 0)
            if resource.get("resource_role") in {"backbone", "stage_main"}:
                scheduled_main_resources.add(resource_id)
        expected = material_hours + float(block.get("practice_hours", 0) or 0) + float(block.get("integration_hours", 0) or 0)
        if not math.isclose(float(block.get("total_hours", -1)), expected, abs_tol=0.01):
            add(errors, "MB-23", f"{block_id} total hours {block.get('total_hours')} != {expected}")
        staged_hours[stage_id] += float(block.get("total_hours", 0) or 0)
        for field in ("goal", "how_to_learn", "can_do_after", "task", "deliverable", "pass_criteria"):
            if not has_content(block.get(field)):
                add(errors, "MB-18", f"{block_id} lacks {field}")
        remediation = block.get("remediation", {})
        if not str(remediation.get("action", "")).strip():
            add(errors, "MB-18", f"{block_id} lacks remediation action")
        for resource_id in remediation.get("resource_ids", []) + block.get("fallback_resource_ids", []):
            if resource_id not in resources:
                add(errors, "SCHEDULE_RESOURCE_REF", f"{block_id} -> {resource_id}")
    for node in nodes.values():
        if node.get("core") and node.get("id") not in scheduled_nodes:
            add(errors, "MB-18", f"core node {node.get('id')} is not covered by a schedule block")
    for stage in stages.values():
        stage_id = stage.get("id")
        if not math.isclose(staged_hours.get(stage_id, 0), float(stage.get("estimated_hours", 0)), abs_tol=0.01):
            add(errors, "MB-23", f"schedule hours for {stage_id} {staged_hours.get(stage_id, 0)} != {stage.get('estimated_hours')}")
        main_ids = stage.get("main_resource_ids", [])
        if not main_ids:
            add(errors, "MB-16", f"core stage {stage_id} has no main resource path")
        for resource_id in main_ids:
            if resource_id not in resources:
                add(errors, "STAGE_RESOURCE_REF", f"{stage_id} -> {resource_id}")
            elif resource_id not in scheduled_main_resources:
                add(errors, "MB-17", f"stage main resource {resource_id} does not enter the schedule")
        if stage.get("single_point_risk") and not any(risk.get("status") in {"open", "accepted", "mitigated"} for risk in risks.values()):
            add(errors, "MB-16", f"{stage_id} declares single-point risk without a project risk record")

    gate = project.get("modification_gate", {})
    if gate.get("status") != "SHIP":
        add(errors, "MODIFICATION_GATE", f"modification gate is {gate.get('status')}")
    if gate.get("hard_blockers"):
        add(errors, "MODIFICATION_BLOCKERS", "modification gate still lists hard blockers")
    if gate.get("score", 0) < 88:
        add(errors, "MODIFICATION_SCORE", f"score {gate.get('score', 0)} is below 88")
    dimensions = gate.get("dimension_scores", {})
    for dimension, minimum in MODIFICATION_MINIMUMS.items():
        value = dimensions.get(dimension)
        if not isinstance(value, (int, float)) or value < minimum:
            add(errors, "MODIFICATION_DIMENSION", f"{dimension}={value!r}, minimum {minimum}")
    if all(isinstance(dimensions.get(name), (int, float)) for name in MODIFICATION_WEIGHTS):
        weighted_score = sum(dimensions[name] * weight for name, weight in MODIFICATION_WEIGHTS.items()) / 100
        if not math.isclose(gate.get("score", -1), weighted_score, abs_tol=0.05):
            add(errors, "MODIFICATION_SCORE", f"score {gate.get('score')} != weighted dimension score {weighted_score:.2f}")
    case_items = gate.get("acceptance_cases", [])
    cases = {item.get("id"): item for item in case_items}
    expected_cases = {f"AC-M{number:02d}" for number in range(1, 33)}
    if not case_items or len(cases) != len(case_items) or not set(cases).issubset(expected_cases):
        add(errors, "MODIFICATION_CASES", "project gate must record one or more unique applicable AC-M01 through AC-M32 cases")
    evidence = index(project.get("evidence_records", []))
    for case_id, item in cases.items():
        if item.get("status") != "passed" or not item.get("evidence_refs"):
            add(errors, "MODIFICATION_CASES", f"{case_id} is not passed with evidence")
        for evidence_id in item.get("evidence_refs", []):
            if evidence_id not in evidence:
                add(errors, "MODIFICATION_CASES", f"{case_id} -> missing {evidence_id}")


def validate_render_manifest(project: dict, summary: dict, errors: list[str], preflight: bool) -> None:
    meta = project.get("project_meta", {})
    manifest = project.get("render_manifest", {})
    expected = {
        "source_project_id": meta.get("project_id"),
        "source_project_version": meta.get("version"),
        "source_summary_version": summary.get("summary_version"),
        "html_filename": "learning-plan.html",
    }
    for field, value in expected.items():
        if manifest.get(field) != value:
            add(errors, "RENDER_MANIFEST", f"{field}={manifest.get(field)!r} != {value!r}")
    allowed = {"pending", "rendered"} if preflight else {"rendered"}
    if manifest.get("status") not in allowed:
        add(errors, "RENDER_MANIFEST", f"status {manifest.get('status')!r} not in {sorted(allowed)}")


def validate_html(project: dict, summary: dict, html_path: Path, errors: list[str]) -> None:
    try:
        actual = html_path.read_bytes()
    except OSError as exc:
        add(errors, "MB-19", str(exc))
        return
    expected = render_document(project, summary).encode("utf-8")
    if actual != expected:
        add(errors, "MB-20", "HTML bytes differ from deterministic renderer output")
    try:
        decoded = actual.decode("utf-8")
    except UnicodeDecodeError as exc:
        add(errors, "HTML_ENCODING", str(exc))
        return
    match = re.search(r'<script id="learning-plan-manifest" type="application/json">(.*?)</script>', decoded, re.DOTALL)
    if not match:
        add(errors, "MB-19", "HTML has no parseable learning-plan manifest")
        return
    try:
        embedded = json.loads(match.group(1).replace("<\\/", "</"))
    except json.JSONDecodeError as exc:
        add(errors, "HTML_MANIFEST", str(exc))
        return
    expected_manifest = build_manifest(project, summary)
    if embedded != expected_manifest:
        add(errors, "MB-22", "embedded HTML manifest differs from JSON and summary")


def validate_artifacts(project_path: Path, project: dict, errors: list[str]) -> None:
    artifacts = project_path.parent / "artifacts"
    for filename in REQUIRED_ARTIFACTS:
        path = artifacts / filename
        if not path.is_file():
            add(errors, "ARTIFACT_MISSING", str(path))
            continue
        try:
            artifact = load_json(path)
            if not isinstance(artifact, dict):
                add(errors, "ARTIFACT_INVALID", f"{filename}: expected an object")
                continue
            if filename not in {"change-log.json"} and artifact.get("status") not in {"passed", "superseded"}:
                add(errors, "ARTIFACT_STATUS", f"{filename} is {artifact.get('status')}")
            if filename not in {"change-log.json", "dependency-challenges.json"} and artifact.get("data") in (None, {}, []):
                add(errors, "ARTIFACT_EVIDENCE", f"{filename} has no saved evidence")
            mirror_key = ARTIFACT_MIRRORS.get(filename)
            if mirror_key and artifact.get("data") != project.get(mirror_key):
                add(errors, "ARTIFACT_MIRROR", f"{filename} data differs from project.{mirror_key}")
        except (json.JSONDecodeError, OSError, AttributeError) as exc:
            add(errors, "ARTIFACT_INVALID", f"{filename}: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--schema", type=Path)
    parser.add_argument("--preflight", action="store_true", help="Allow ready status before the final delivered-state recheck")
    parser.add_argument("--html", type=Path, help="Rendered learning-plan.html; required for final delivery")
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
    validate_agent_and_research(project, errors)
    validate_schedule_and_modification(project, errors)
    validate_artifacts(project_path, project, errors)
    summary: dict = {}
    try:
        summary = load_json(args.summary.expanduser().resolve())
        validate_summary(project, summary, errors)
    except (OSError, json.JSONDecodeError) as exc:
        add(errors, "SUMMARY", str(exc))
    if summary:
        validate_render_manifest(project, summary, errors, args.preflight)
    if args.preflight and args.html:
        add(errors, "VALIDATION_MODE", "--preflight and --html are mutually exclusive")
    if not args.preflight and args.html is None:
        add(errors, "MB-19", "final validation requires --html learning-plan.html")
    if not args.preflight and args.html is not None and summary:
        html_path = args.html.expanduser().resolve()
        if html_path.name != project.get("render_manifest", {}).get("html_filename"):
            add(errors, "RENDER_MANIFEST", f"HTML filename {html_path.name!r} differs from render manifest")
        validate_html(project, summary, html_path, errors)
    meta = project.get("project_meta", {})
    gate = project.get("quality_gate", {})
    allowed_status = {"ready", "delivered"} if args.preflight else {"delivered"}
    if meta.get("status") not in allowed_status:
        add(errors, "DELIVERY_STATUS", f"project status {meta.get('status')!r} not in {sorted(allowed_status)}")
    if meta.get("checked_at") is None or gate.get("checked_at") is None:
        add(errors, "DELIVERY_TIMESTAMP", "project and quality gate checked_at must be set")
    if not args.preflight and summary and summary.get("status") != "delivered":
        add(errors, "DELIVERY_STATUS", f"summary status {summary.get('status')!r} is not delivered")

    if errors:
        print(f"FAIL ({len(errors)} errors)")
        for error in errors:
            print(f"- {error}")
        return 1
    mode = "preflight" if args.preflight else "final delivery"
    print(f"PASS ({mode}): schema, Agent trace, research, inspection, schedule, gates, artifacts, summary, and deterministic page are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
