#!/usr/bin/env python3
"""Report direct and downstream impact of stable-ID changes without mutating a project."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict, deque
from pathlib import Path


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def descendants(start: set[str], downstream: dict[str, set[str]]) -> set[str]:
    found = set(start)
    queue = deque(start)
    while queue:
        current = queue.popleft()
        for child in downstream.get(current, set()):
            if child not in found:
                found.add(child)
                queue.append(child)
    return found


def prerequisites(start: set[str], nodes: dict[str, dict]) -> set[str]:
    found: set[str] = set()
    queue = deque(start)
    while queue:
        current = queue.popleft()
        for prerequisite in nodes.get(current, {}).get("prerequisite_ids", []):
            if prerequisite not in found and prerequisite not in start:
                found.add(prerequisite)
                queue.append(prerequisite)
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--changed-id", action="append", required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    project = load(args.project)
    nodes = {item["id"]: item for item in project.get("knowledge_nodes", [])}
    resources = {item["id"]: item for item in project.get("resources", [])}
    competencies = {item["id"]: item for item in project.get("competencies", [])}
    challenges = {item["id"]: item for item in project.get("challenges", [])}
    dependency_challenges = {item["id"]: item for item in project.get("dependency_challenges", [])}
    stages = {item["id"]: item for item in project.get("stages", [])}
    schedule_blocks = {item["id"]: item for item in project.get("schedule_blocks", [])}
    constraint_ids = {"learner_constraints", "constraint:time", "constraint:language", "constraint:budget", "constraint:device"}
    known = set(nodes) | set(resources) | set(competencies) | set(challenges) | set(stages) | {"target_contract"} | constraint_ids
    unknown = sorted(set(args.changed_id) - known)
    if unknown:
        print(f"ERROR: unknown changed IDs: {', '.join(unknown)}", file=sys.stderr)
        return 2

    direct_nodes: set[str] = set()
    forced_stages: set[str] = set()
    earliest = "N15"
    rank = {"N03": 3, "N05": 5, "N06": 6, "N09": 9, "N11": 11, "N12": 12, "N15": 15}

    def choose(node: str) -> None:
        nonlocal earliest
        if rank[node] < rank[earliest]:
            earliest = node

    for changed in args.changed_id:
        if changed == "target_contract":
            direct_nodes.update(nodes)
            choose("N03")
        elif changed == "learner_constraints":
            direct_nodes.update(nodes)
            choose("N03")
        elif changed == "constraint:time":
            forced_stages.update(stages)
            choose("N11")
        elif changed in {"constraint:language", "constraint:budget", "constraint:device"}:
            direct_nodes.update(node_id for item in resources.values() for node_id in item.get("coverage_node_ids", []))
            choose("N09")
        elif changed in competencies:
            direct_nodes.update(item["id"] for item in nodes.values() if changed in item.get("competency_ids", []))
            choose("N05")
        elif changed in nodes:
            direct_nodes.add(changed)
            choose("N06")
        elif changed in resources:
            direct_nodes.update(resources[changed].get("coverage_node_ids", []))
            choose("N09")
        elif changed in stages:
            direct_nodes.update(stages[changed].get("node_ids", []))
            choose("N11")
        elif changed in challenges:
            direct_nodes.add(challenges[changed]["node_id"])
            choose("N12")

    downstream: dict[str, set[str]] = defaultdict(set)
    for node in nodes.values():
        for prerequisite in node.get("prerequisite_ids", []):
            downstream[prerequisite].add(node["id"])
    affected_nodes = descendants(direct_nodes, downstream)
    prerequisite_rechecks = prerequisites(affected_nodes, nodes)
    affected_resources = sorted(item["id"] for item in resources.values() if affected_nodes.intersection(item.get("coverage_node_ids", [])))
    affected_challenges = sorted(item["id"] for item in challenges.values() if item.get("node_id") in affected_nodes)
    affected_stages = sorted(forced_stages | {item["id"] for item in stages.values() if affected_nodes.intersection(item.get("node_ids", []))})
    constraint_change = bool(set(args.changed_id).intersection(constraint_ids))
    affected_dependency_challenges = sorted(
        item["id"]
        for item in dependency_challenges.values()
        if constraint_change or affected_nodes.intersection(item.get("node_ids", []))
    )
    affected_schedule_blocks = sorted(
        item["id"]
        for item in schedule_blocks.values()
        if (
            constraint_change
            or item.get("stage_id") in affected_stages
            or affected_nodes.intersection(item.get("node_ids", []))
            or any(resource_range.get("resource_id") in args.changed_id for resource_range in item.get("resource_ranges", []))
            or set(item.get("fallback_resource_ids", [])).intersection(args.changed_id)
        )
    )
    report = {
        "changed_ids": sorted(set(args.changed_id)),
        "directly_affected_node_ids": sorted(direct_nodes),
        "affected_node_ids": sorted(affected_nodes),
        "prerequisite_recheck_node_ids": sorted(prerequisite_rechecks),
        "affected_resource_ids": affected_resources,
        "affected_challenge_ids": affected_challenges,
        "affected_dependency_challenge_ids": affected_dependency_challenges,
        "affected_stage_ids": affected_stages,
        "affected_schedule_block_ids": affected_schedule_blocks,
        "earliest_reentry_node": earliest,
        "required_rechecks": [
            "dependencies",
            "dependency_challenges",
            "resource_fit",
            "coverage",
            "schedule_blocks",
            "tasks_and_rubrics",
            "workload",
            "capability_boundary",
            "user_summary",
            "render_manifest",
            "learning_plan_html",
            "global_quality_gate",
            "modification_gate",
        ],
        "affected_artifacts": [
            "learning-project.json#dependency_challenges",
            "learning-project.json#schedule_blocks",
            "user-summary.json",
            "artifacts/dependency-challenges.json",
            "artifacts/schedule-blocks.json",
            "artifacts/render-manifest.json",
            "artifacts/quality-gate.json#modification_gate",
            "learning-plan.html",
        ],
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        output = args.output.expanduser().resolve()
        source = args.project.expanduser().resolve()
        if output == source:
            print("ERROR: --output must not be the input project", file=sys.stderr)
            return 2
        if output.exists():
            print(f"ERROR: refusing to overwrite existing output: {output}", file=sys.stderr)
            return 2
        try:
            with output.open("x", encoding="utf-8") as handle:
                handle.write(rendered)
        except OSError as exc:
            print(f"ERROR: cannot create output: {exc}", file=sys.stderr)
            return 2
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
