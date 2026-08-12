#!/usr/bin/env python3
"""Deterministic regression tests for project creation, validation, and impact analysis."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CREATE = ROOT / "scripts" / "create_project.py"
VALIDATE = ROOT / "scripts" / "validate_project.py"
IMPACT = ROOT / "scripts" / "analyze_impact.py"
RENDER = ROOT / "scripts" / "render_learning_plan.py"
CHECKPOINT = ROOT / "scripts" / "checkpoint_fork.py"
STAMP = "2026-08-11T08:00:00Z"


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def refresh_fixture_outputs(project_path: Path, summary_path: Path, *, render: bool = True) -> None:
    """Keep mirrored evidence and deterministic HTML aligned after a test mutation."""
    project = json.loads(project_path.read_text(encoding="utf-8"))
    mirrors = {
        "goal-hypothesis.json": "goal_hypothesis", "sufficiency-decision.json": "sufficiency_decision",
        "decision-trace.json": "decision_trace", "dependency-challenges.json": "dependency_challenges",
        "research-runs.json": "research_runs", "inspection-evidence.json": "inspection_evidence",
        "schedule-blocks.json": "schedule_blocks", "render-manifest.json": "render_manifest",
        "modification-gate.json": "modification_gate", "quality-gate.json": "quality_gate",
        "change-log.json": "change_log",
    }
    for filename, key in mirrors.items():
        path = project_path.parent / "artifacts" / filename
        artifact = json.loads(path.read_text(encoding="utf-8"))
        artifact["data"] = project[key]
        write_json(path, artifact)
    if render:
        subprocess.run(
            [sys.executable, str(RENDER), str(project_path), "--summary", str(summary_path), "--output", str(project_path.parent / "learning-plan.html")],
            check=True, capture_output=True, text=True,
        )


def make_valid_project(base: Path) -> tuple[Path, Path]:
    project_dir = base / "project"
    subprocess.run([sys.executable, str(CREATE), str(project_dir), "--title", "Commercial Short Video"], check=True, capture_output=True, text=True)
    project_path = project_dir / "learning-project.json"
    summary_path = project_dir / "user-summary.json"
    project = json.loads(project_path.read_text(encoding="utf-8"))
    project["project_meta"].update({"status": "delivered", "updated_at": STAMP, "checked_at": STAMP, "current_node": "N15", "total_hours": 5})
    project["project_state"].update({"current_objective": "Deliver an independently produced short video", "confirmed_facts": ["four hours weekly"], "assumptions": [], "unknowns": [], "blockers": [], "next_action": "Collect learner performance evidence", "updated_at": STAMP})
    project["learner_profile"].update({"goal": "Independently produce a commercial short video", "context": "Small business campaign", "baseline": [{"status": "not_demonstrated", "evidence": "No work sample supplied"}], "constraints": {"weekly_hours": 4, "deadline": "2026-09-30", "budget": 0, "language": ["zh-CN"], "devices": ["laptop"], "tools": ["video editor"]}, "preferences": ["text-first resources"]})
    project["target_contract"].update({"version": "0.1.0", "real_task": "Deliver a 30-second commercial short video from brief to export", "capability_statement": "Produce a commercial short video from brief to verified export", "mastery_level": "independent", "deliverables": ["brief", "edit", "export", "self-review"], "capability_boundary": "Independent production for a small-business brief; excludes paid-media performance guarantees", "exclusions": ["media buying"], "success_evidence": ["video meets predeclared brief and export rubric"], "assumptions": [], "risks": [], "confirmed": True})
    project["competencies"] = [
        {"id": "comp-plan", "name": "Plan from a brief", "contribution": "Turns the business need into observable video requirements", "observable_performance": "Produces a complete shot and message plan", "prerequisite_ids": [], "target_level": "independent", "baseline_status": "not_demonstrated", "baseline_evidence": [{"type": "work_sample", "result": "none supplied"}], "confidence": 0.8, "source_reference_ids": ["source-official"]},
        {"id": "comp-deliver", "name": "Edit and review", "contribution": "Creates and quality-checks the final deliverable", "observable_performance": "Exports a compliant cut and explains quality decisions", "prerequisite_ids": ["comp-plan"], "target_level": "independent", "baseline_status": "partially_mastered", "baseline_evidence": [{"type": "micro_task", "result": "basic cuts only"}], "confidence": 0.9, "source_reference_ids": ["source-official"]},
    ]
    project["knowledge_nodes"] = [
        {"id": "node-foundations", "name": "Brief to plan", "summary": "Translate audience and goal into a shot plan", "core": True, "track": "main", "competency_ids": ["comp-plan"], "contribution": "Defines what the final video must accomplish", "mechanism": "Audience, message, evidence, and shot choices constrain the edit", "prerequisite_ids": [], "boundaries": ["Does not guarantee campaign performance"], "target_level": "independent", "resource_ids": ["res-guide"], "challenge_ids": ["challenge-plan"], "estimated_hours": 2, "unlock_ids": ["node-edit"], "mastery_evidence": ["Produce an independent shot plan that passes the rubric"], "confidence": 0.9, "status": "not_started", "common_misconceptions": ["More shots automatically improve clarity"]},
        {"id": "node-edit", "name": "Edit and verify", "summary": "Build and judge a coherent cut", "core": True, "track": "main", "competency_ids": ["comp-deliver"], "contribution": "Produces the final artifact", "mechanism": "Timing, continuity, sound, and export settings jointly determine usability", "prerequisite_ids": ["node-foundations"], "boundaries": ["Does not include paid-media optimization"], "target_level": "independent", "resource_ids": ["res-edit"], "challenge_ids": ["challenge-edit"], "estimated_hours": 3, "unlock_ids": [], "mastery_evidence": ["Deliver an independent cut and score it against the rubric"], "confidence": 0.9, "status": "not_started", "common_misconceptions": ["Visual polish can compensate for an unclear message"]},
    ]
    project["resources"] = [
        {"id": "res-guide", "title": "Official planning guide", "url": "https://docs.python.org/3/tutorial/controlflow.html", "source_type": "official guide", "author": "Example Standards Body", "published_at": "2026-07-01", "checked_at": STAMP, "access_status": "accessible", "access_constraints": [], "cost": 0, "language": ["zh-CN"], "license": "link and original summary only", "usage_scope": "link", "verification_status": "verified", "coverage_node_ids": ["node-foundations"], "source_ledger_ids": ["source-official"], "status": "selected", "fallback_ids": [], "selection_reason": "Directly covers the planning outcome", "rejection_reason": None},
        {"id": "res-edit", "title": "Official editing workflow", "url": "https://docs.python.org/3/tutorial/inputoutput.html", "source_type": "official documentation", "author": "Example Tool Vendor", "published_at": "2026-08-01", "checked_at": STAMP, "access_status": "accessible", "access_constraints": [], "cost": 0, "language": ["zh-CN"], "license": "link and original summary only", "usage_scope": "link", "verification_status": "verified", "coverage_node_ids": ["node-edit"], "source_ledger_ids": ["source-official"], "status": "selected", "fallback_ids": [], "selection_reason": "Matches the current tool and full export workflow", "rejection_reason": None},
    ]
    project["resources"][0].update({
        "content_kind": "course", "resource_role": "backbone",
        "research_run_ids": ["research-web", "research-course"],
        "inspection_evidence_ids": ["inspection-guide"],
        "total_duration_hours": 2, "selected_duration_hours": 0.5,
        "prerequisites": [], "applicable_version": "2026-07",
        "subtitle_status": "not_applicable", "impact_level": "high",
        "risk_ids": ["risk-single-source"],
    })
    project["resources"][1].update({
        "content_kind": "documentation", "resource_role": "stage_main",
        "research_run_ids": ["research-web", "research-course"],
        "inspection_evidence_ids": ["inspection-edit"],
        "total_duration_hours": 3, "selected_duration_hours": 1,
        "prerequisites": ["Basic editor operation"], "applicable_version": "2026.8",
        "subtitle_status": "not_applicable", "impact_level": "high",
        "risk_ids": ["risk-single-source"],
    })
    project["coverage"] = [
        {"node_id": "node-foundations", "status": "single_source", "resource_ids": ["res-guide"], "rationale": "One current authoritative source directly supports the node", "details": ["Single-source concentration is disclosed"]},
        {"node_id": "node-edit", "status": "single_source", "resource_ids": ["res-edit"], "rationale": "One current official workflow directly supports the node", "details": ["Single-source concentration is disclosed"]},
    ]
    for entry in project["coverage"]:
        entry["dependency_challenge_ids"] = []
    project["stages"] = [
        {"id": "stage-plan", "title": "Plan", "sequence": 1, "node_ids": ["node-foundations"], "estimated_hours": 2, "integration_overhead_hours": 0, "capability_increment": "Can turn a brief into a production plan", "unlock_rule": {"type": "all_prerequisites_passed", "prerequisite_node_ids": []}},
        {"id": "stage-deliver", "title": "Deliver", "sequence": 2, "node_ids": ["node-edit"], "estimated_hours": 3, "integration_overhead_hours": 0, "capability_increment": "Can produce and review the final cut", "unlock_rule": {"type": "all_prerequisites_passed", "prerequisite_node_ids": ["node-foundations"]}},
    ]
    project["stages"][0].update({"main_resource_ids": ["res-guide"], "single_point_risk": "risk-single-source"})
    project["stages"][1].update({"main_resource_ids": ["res-edit"], "single_point_risk": "risk-single-source"})
    project["challenges"] = [
        {"id": "challenge-plan", "node_id": "node-foundations", "title": "Plan from a changed brief", "task": "Create a plan for a business and audience different from the demonstration", "deliverable": "Message and shot plan", "rubric": [{"criterion": "Traceability", "pass_condition": "Every shot supports an audience need or message"}], "common_error_causes": ["Shots chosen for style without a communication purpose"], "remediation_node_ids": ["node-foundations"], "transfer_scenario": "A new audience and product", "judgment_prompt": "Identify which of two plans better satisfies the brief and explain why"},
        {"id": "challenge-edit", "node_id": "node-edit", "title": "Independent commercial cut", "task": "Edit a new 30-second video without step-by-step prompts", "deliverable": "Exported video and rubric self-review", "rubric": [{"criterion": "Message clarity", "pass_condition": "A reviewer can identify audience, offer, and action"}, {"criterion": "Technical delivery", "pass_condition": "Export matches the delivery specification"}], "common_error_causes": ["Polish added before message and continuity are stable"], "remediation_node_ids": ["node-foundations", "node-edit"], "transfer_scenario": "Different product category and raw footage", "judgment_prompt": "Diagnose an attractive but ineffective cut"},
    ]
    project["risks"] = [{"id": "risk-single-source", "description": "Each core node currently uses one main source", "impact": "A source change may require replacement", "status": "accepted", "mitigation": "Recheck before use and preserve query plans", "evidence_ids": ["res-guide", "res-edit"]}]
    project["presentation_hints"] = {"nodes": [
        {"node_id": "node-foundations", "group": "plan", "track": "main", "state": "available", "unlock_prerequisite_ids": []},
        {"node_id": "node-edit", "group": "deliver", "track": "main", "state": "locked", "unlock_prerequisite_ids": ["node-foundations"]},
    ]}
    project["goal_hypothesis"] = {
        "version": "0.1.0", "surface_request": "Learn commercial short-video production",
        "hypothesized_real_task": "Deliver a verified 30-second commercial short video",
        "use_context": "Small-business campaign", "supporting_evidence_ids": ["evidence-agent-trace"],
        "inference_notes": ["The requested outcome requires both planning and editing"],
        "highest_value_unknown_id": None, "validation_action": "RESEARCH", "confidence": 0.9,
        "updated_at": STAMP,
    }
    project["route_changing_unknowns"] = [{
        "id": "unknown-format", "question": "Which delivery format is required?",
        "decision_impacts": ["target", "acceptance"], "status": "resolved",
        "resolution": "30-second horizontal MP4", "evidence_ids": ["evidence-agent-trace"],
        "updated_at": STAMP,
    }]
    project["sufficiency_decision"] = {
        "status": "sufficient", "rationale": "Target, baseline, time, and output evidence are bounded",
        "remaining_unknown_ids": [], "route_safe_under_assumptions": True, "decided_at": STAMP,
    }
    project["decision_trace"] = [{
        "id": "decision-route", "timestamp": STAMP,
        "observation": "A real commercial deliverable and four weekly hours are known",
        "goal_hypothesis_version": "0.1.0", "evidence_ids": ["evidence-agent-trace"],
        "action": "RESEARCH", "reason": "Evidence is sufficient to select real materials",
        "result": "Official guides and practice paths were inspected",
        "judgement_update": "A two-stage route is feasible in five hours",
        "next_action": "Render and deliver the verified plan", "trigger": "new_evidence",
    }]
    project["dependency_challenges"] = []
    project["research_runs"] = [
        {"id": "research-web", "channel": "open_web", "query": "commercial short video planning guide", "started_at": STAMP, "completed_at": STAMP, "status": "completed", "result_urls": ["https://docs.python.org/3/tutorial/controlflow.html"], "failure": None, "skip_reason": None},
        {"id": "research-course", "channel": "course_official", "query": "official short video production course outline", "started_at": STAMP, "completed_at": STAMP, "status": "completed", "result_urls": ["https://docs.python.org/3/tutorial/controlflow.html", "https://docs.python.org/3/tutorial/inputoutput.html"], "failure": None, "skip_reason": None},
        {"id": "research-community", "channel": "community", "query": "short video course learner review", "started_at": STAMP, "completed_at": STAMP, "status": "completed", "result_urls": ["https://discuss.python.org/"], "failure": None, "skip_reason": None},
        {"id": "research-youtube", "channel": "youtube", "query": "commercial video editing playlist chapters", "started_at": STAMP, "completed_at": STAMP, "status": "completed", "result_urls": ["https://www.youtube.com/watch?v=example"], "failure": None, "skip_reason": None},
        {"id": "research-practice", "channel": "practice", "query": "commercial video editing practice brief rubric", "started_at": STAMP, "completed_at": STAMP, "status": "completed", "result_urls": ["https://docs.python.org/3/tutorial/"], "failure": None, "skip_reason": None},
    ]
    project["inspection_evidence"] = [
        {"id": "inspection-guide", "resource_id": "res-guide", "research_run_ids": ["research-course"], "checked_at": STAMP, "url": "https://docs.python.org/3/tutorial/controlflow.html", "evidence_type": "outline", "locator": "Modules 1-2: audience, message, shot plan", "observed": "The outline includes an explicit planning exercise and expected shot-plan result", "coverage_node_ids": ["node-foundations"], "duration_hours": 0.5, "language": ["zh-CN"], "subtitle_status": "not_applicable", "access_observation": "Accessible without login"},
        {"id": "inspection-edit", "resource_id": "res-edit", "research_run_ids": ["research-course"], "checked_at": STAMP, "url": "https://docs.python.org/3/tutorial/inputoutput.html", "evidence_type": "body", "locator": "Edit, sound, export, and review sections", "observed": "The body demonstrates edit order, export settings, and a result check", "coverage_node_ids": ["node-edit"], "duration_hours": 1, "language": ["zh-CN"], "subtitle_status": "not_applicable", "access_observation": "Accessible without login"},
    ]
    project["schedule_blocks"] = [
        {"id": "block-plan", "sequence": 1, "week_or_date": "Week 1", "stage_id": "stage-plan", "node_ids": ["node-foundations"], "goal": "Convert a brief into an auditable shot plan", "resource_ranges": [{"resource_id": "res-guide", "url": "https://docs.python.org/3/tutorial/controlflow.html", "locator": "Modules 1-2", "duration_hours": 0.5, "why_selected": "Directly models the required planning output"}], "practice_hours": 1, "integration_hours": 0.5, "total_hours": 2, "how_to_learn": ["Pause after each example and apply it to the live brief"], "can_do_after": "Produce a traceable message and shot plan", "task": "Draft the plan for a changed product brief", "deliverable": "Message and shot plan", "pass_criteria": ["Every shot maps to an audience need or message"], "remediation": {"action": "Redo Module 2 and revise unmapped shots", "resource_ids": ["res-guide"]}, "fallback_resource_ids": []},
        {"id": "block-edit", "sequence": 2, "week_or_date": "Week 2", "stage_id": "stage-deliver", "node_ids": ["node-edit"], "goal": "Edit, export, and judge the commercial cut", "resource_ranges": [{"resource_id": "res-edit", "url": "https://docs.python.org/3/tutorial/inputoutput.html", "locator": "Edit through export sections", "duration_hours": 1, "why_selected": "Covers the installed tool's complete export workflow"}], "practice_hours": 1.5, "integration_hours": 0.5, "total_hours": 3, "how_to_learn": ["Reproduce once, then edit a new brief without prompts"], "can_do_after": "Deliver and self-review a compliant 30-second cut", "task": "Edit and export the independent cut", "deliverable": "MP4 and rubric self-review", "pass_criteria": ["Reviewer identifies audience, offer, and action", "Export matches the delivery specification"], "remediation": {"action": "Diagnose the failed rubric row and repeat only that edit segment", "resource_ids": ["res-edit"]}, "fallback_resource_ids": []},
    ]
    project["render_manifest"] = {"renderer_version": "1.0.0", "source_project_id": project["project_meta"]["project_id"], "source_project_version": "0.1.0", "source_summary_version": "0.1.0", "generated_at": STAMP, "html_filename": "learning-plan.html", "status": "rendered"}
    project["quality_gate"] = {"status": "SHIP", "checked_at": STAMP, "blockers": [], "fixes": [], "score": 90, "dimension_scores": {"needs_target": 90, "baseline_diagnosis": 90, "competency_model": 90, "resource_research": 90, "resource_fit_coverage": 90, "route_sequencing": 90, "tasks_mastery": 90, "revision_update": 90, "structured_delivery": 90, "safety_privacy_rights": 90}, "acceptance_cases": [{"id": "AC-30", "status": "passed", "evidence_refs": ["evidence-system-validation"]}]}
    project["modification_gate"] = {"status": "SHIP", "checked_at": STAMP, "hard_blockers": [], "score": 90, "dimension_scores": {"active_understanding": 90, "question_sufficiency": 90, "dependency_correction": 90, "agent_autonomy": 90, "research_selection": 90, "schedule_actions": 90, "page_consistency": 90, "state_traceability": 90}, "acceptance_cases": [{"id": f"AC-M{number:02d}", "status": "passed", "evidence_refs": ["evidence-agent-trace"]} for number in range(1, 33)]}
    project["source_ledger"] = [{"id": "source-official", "name": "Example official sources", "url": "https://docs.python.org/3/license.html", "checked_at": STAMP, "license_or_terms": "Linking allowed; no copied content", "reuse_category": "link", "enters_package": False, "attribution": "Source title and URL retained", "commercial_publication_constraints": "No copied content", "treatment": "Link with original summary"}]
    project["evidence_records"] = [
        {"id": "evidence-system-validation", "type": "system_validation", "source": "deterministic fixture", "result": "Schema and semantic gates passed", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-agent-trace", "type": "agent_decision", "source": "saved fixture trace", "result": "Agent loop, research, schedule, and page checks passed", "checked_at": STAMP, "confidence": 1.0},
    ]
    write_json(project_path, project)

    summary = {
        "project_id": project["project_meta"]["project_id"], "project_version": "0.1.0", "summary_version": "0.1.0", "status": "delivered",
        "goal": project["learner_profile"]["goal"], "real_task": project["target_contract"]["real_task"],
        "assumptions": project["target_contract"]["assumptions"],
        "can_do": project["target_contract"]["capability_statement"],
        "capability_boundary": project["target_contract"]["capability_boundary"], "total_hours": 5,
        "weekly_hours": 4, "estimated_weeks": 1.3,
        "stages": [{"id": "stage-plan", "title": "Plan", "hours": 2, "capability_result": "Can turn a brief into a production plan"}, {"id": "stage-deliver", "title": "Deliver", "hours": 3, "capability_result": "Can produce and review the final cut"}],
        "schedule_block_ids": ["block-plan", "block-edit"],
        "main_resource_ids": ["res-guide", "res-edit"], "gaps": [], "conflicts": [], "exclusions": [], "user_skipped": [], "access_issues": [], "unverified_resources": [],
        "risks": ["risk-single-source"], "change_request_instructions": "Name the changed constraint or stable ID."
    }
    write_json(summary_path, summary)
    artifact_mirrors = {
        "goal-hypothesis.json": "goal_hypothesis", "sufficiency-decision.json": "sufficiency_decision",
        "decision-trace.json": "decision_trace", "dependency-challenges.json": "dependency_challenges",
        "research-runs.json": "research_runs", "inspection-evidence.json": "inspection_evidence",
        "schedule-blocks.json": "schedule_blocks", "render-manifest.json": "render_manifest",
        "modification-gate.json": "modification_gate", "quality-gate.json": "quality_gate",
        "change-log.json": "change_log",
    }
    for artifact_path in (project_dir / "artifacts").glob("*.json"):
        artifact = json.loads(artifact_path.read_text(encoding="utf-8"))
        if artifact_path.name in artifact_mirrors:
            artifact["status"] = "passed" if artifact_path.name != "change-log.json" else artifact.get("status", "pending")
            artifact["data"] = project[artifact_mirrors[artifact_path.name]]
        elif artifact_path.name != "change-log.json":
            artifact["status"] = "passed"
            artifact["data"] = {"fixture_evidence": artifact_path.stem}
        write_json(artifact_path, artifact)
    html_path = project_dir / "learning-plan.html"
    subprocess.run([sys.executable, str(RENDER), str(project_path), "--summary", str(summary_path), "--output", str(html_path)], check=True, capture_output=True, text=True)
    return project_path, summary_path


class SkillScriptTests(unittest.TestCase):
    def run_validator(self, project: Path, summary: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, str(VALIDATE), str(project), "--summary", str(summary), "--html", str(project.parent / "learning-plan.html")], capture_output=True, text=True)

    def test_create_project_refuses_nonempty_destination(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / "project"
            destination.mkdir()
            (destination / "keep.txt").write_text("user data", encoding="utf-8")
            result = subprocess.run([sys.executable, str(CREATE), str(destination), "--title", "Test"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual((destination / "keep.txt").read_text(encoding="utf-8"), "user data")

    def test_route_fork_checkpoint_is_persisted_for_a_new_process(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_dir = Path(tmp) / "project"
            subprocess.run([sys.executable, str(CREATE), str(project_dir), "--title", "Agent route fork"], check=True, capture_output=True, text=True)
            command = [
                sys.executable, str(CHECKPOINT), str(project_dir),
                "--surface-request", "I want to learn Agent",
                "--hypothesis", "Use Agent knowledge for either product judgement or Python development",
                "--use-context", "Endpoint remains genuinely undecidable",
                "--question", "Which endpoint should this project optimize first?",
                "--option", "Judge Agent products", "--option", "Build an Agent in Python",
                "--next-action", "Wait for the endpoint choice, then continue from N01 without repeating this question",
            ]
            subprocess.run(command, check=True, capture_output=True, text=True)
            project = json.loads((project_dir / "learning-project.json").read_text(encoding="utf-8"))
            self.assertEqual(project["route_changing_unknowns"][0]["status"], "open")
            self.assertEqual(len(project["route_changing_unknowns"][0]["options"]), 2)
            self.assertEqual(project["sufficiency_decision"]["status"], "insufficient")
            self.assertIn("without repeating", project["project_state"]["next_action"])
            for filename, key in (("goal-hypothesis.json", "goal_hypothesis"), ("sufficiency-decision.json", "sufficiency_decision"), ("decision-trace.json", "decision_trace")):
                artifact = json.loads((project_dir / "artifacts" / filename).read_text(encoding="utf-8"))
                self.assertEqual(artifact["data"], project[key])

    def test_complete_project_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, summary = make_valid_project(Path(tmp))
            result = self.run_validator(project, summary)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_open_web_research_is_a_hard_blocker(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["research_runs"] = [item for item in project["research_runs"] if item["channel"] != "open_web"]
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary, render=False)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-11", result.stdout)

    def test_main_resource_metadata_only_inspection_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["inspection_evidence"][0]["evidence_type"] = "metadata"
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-12", result.stdout)

    def test_placeholder_research_and_empty_inspection_coverage_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["research_runs"][0]["result_urls"] = ["https://example.com/"]
            project["inspection_evidence"][0]["coverage_node_ids"] = []
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-11", result.stdout)
            self.assertIn("MB-12", result.stdout)

    def test_each_decision_trace_entry_requires_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["decision_trace"].append({**project["decision_trace"][0], "id": "decision-no-evidence", "evidence_ids": []})
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-27", result.stdout)

    def test_schedule_requires_exact_locator_and_auditable_hours(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["schedule_blocks"][0]["resource_ranges"][0]["locator"] = ""
            project["schedule_blocks"][0]["total_hours"] = 99
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-17", result.stdout)
            self.assertIn("MB-23", result.stdout)

    def test_schedule_must_be_stored_in_contiguous_sequence_order(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["schedule_blocks"].reverse()
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SCHEDULE_SEQUENCE", result.stdout)

    def test_html_tampering_fails_deterministic_page_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            html_path = project_path.parent / "learning-plan.html"
            html_path.write_text(html_path.read_text(encoding="utf-8") + "<!-- tampered -->\n", encoding="utf-8")
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-20", result.stdout)

    def test_renderer_refuses_missing_core_and_leaves_no_page(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary_path = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["coverage"][0]["status"] = "missing"
            write_json(project_path, project)
            output = project_path.parent / "blocked-page.html"
            result = subprocess.run([sys.executable, str(RENDER), str(project_path), "--summary", str(summary_path), "--output", str(output)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())

    def test_renderer_refuses_executable_url_scheme(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary_path = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["resources"][0]["url"] = "javascript:alert(document.domain)"
            project["schedule_blocks"][0]["resource_ranges"][0]["url"] = "javascript:alert(document.domain)"
            write_json(project_path, project)
            output = project_path.parent / "unsafe-page.html"
            result = subprocess.run([sys.executable, str(RENDER), str(project_path), "--summary", str(summary_path), "--output", str(output)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())

    def test_open_route_changing_unknown_fails_sufficiency(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["route_changing_unknowns"][0].update({"status": "open", "resolution": ""})
            project["sufficiency_decision"]["remaining_unknown_ids"] = ["unknown-format"]
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary, render=False)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-02", result.stdout)
            self.assertIn("MB-25", result.stdout)

    def test_decision_trace_requires_reason_result_and_next_action(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["decision_trace"][0].update({"reason": "", "result": "", "next_action": ""})
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-27", result.stdout)

    def test_user_skipped_dependency_requires_boundary_task_and_acceptance_shrink(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary_path = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["dependency_challenges"] = [{
                "id": "dependency-plan", "node_ids": ["node-foundations"],
                "conflict": "Learner wants to skip planning", "dependency_relation": "The edit depends on a traceable message plan",
                "impact_if_skipped": "The final cut may be polished but ineffective", "full_path": "Complete the planning stage",
                "minimal_path": "Write one message and three mapped shots", "recommendation": "Take the minimum path",
                "user_decision": "insisted_skip", "decision_evidence_ids": ["evidence-agent-trace"],
                "capability_boundary_impact": "", "task_impact": "", "acceptance_impact": "", "status": "resolved",
            }]
            project["coverage"][0].update({"status": "user_skipped", "dependency_challenge_ids": ["dependency-plan"], "rationale": "Skipped by explicit learner decision"})
            write_json(project_path, project)
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["user_skipped"] = ["node-foundations"]
            write_json(summary_path, summary)
            refresh_fixture_outputs(project_path, summary_path)
            result = self.run_validator(project_path, summary_path)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MB-08", result.stdout)

    def test_modification_gate_requires_score_dimensions_and_valid_applicable_cases(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["modification_gate"]["score"] = 79
            project["modification_gate"]["dimension_scores"]["research_selection"] = 79
            project["modification_gate"]["acceptance_cases"] = []
            write_json(project_path, project)
            refresh_fixture_outputs(project_path, summary)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("MODIFICATION_SCORE", result.stdout)
            self.assertIn("MODIFICATION_DIMENSION", result.stdout)
            self.assertIn("MODIFICATION_CASES", result.stdout)

    def test_cycle_and_stage_order_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["knowledge_nodes"][0]["prerequisite_ids"] = ["node-edit"]
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("B-08", result.stdout)

    def test_dangling_reference_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["knowledge_nodes"][1]["resource_ids"] = ["res-missing"]
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("NODE_RESOURCE_REF", result.stdout)

    def test_consumption_only_mastery_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["knowledge_nodes"][0]["mastery_evidence"] = ["看完课程"]
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("B-07", result.stdout)

    def test_summary_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, summary_path = make_valid_project(Path(tmp))
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["total_hours"] = 99
            write_json(summary_path, summary)
            result = self.run_validator(project, summary_path)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("B-13", result.stdout)

    def test_missing_and_excluded_are_not_interchangeable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["coverage"][0].update({"status": "missing", "resource_ids": [], "rationale": "No suitable source found"})
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("core node-foundations coverage is missing", result.stdout)

    def test_impact_analysis_reaches_downstream_nodes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, _ = make_valid_project(Path(tmp))
            result = subprocess.run([sys.executable, str(IMPACT), str(project), "--changed-id", "node-foundations"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["earliest_reentry_node"], "N06")
            self.assertEqual(report["affected_node_ids"], ["node-edit", "node-foundations"])
            self.assertEqual(report["affected_stage_ids"], ["stage-deliver", "stage-plan"])

    def test_impact_analysis_refuses_input_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, _ = make_valid_project(Path(tmp))
            before = project.read_bytes()
            result = subprocess.run([sys.executable, str(IMPACT), str(project), "--changed-id", "node-foundations", "--output", str(project)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(project.read_bytes(), before)

    def test_time_change_recomputes_schedule_without_rewriting_nodes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, _ = make_valid_project(Path(tmp))
            result = subprocess.run([sys.executable, str(IMPACT), str(project), "--changed-id", "constraint:time"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["earliest_reentry_node"], "N11")
            self.assertEqual(report["affected_node_ids"], [])
            self.assertEqual(report["affected_stage_ids"], ["stage-deliver", "stage-plan"])

    def test_impact_analysis_refuses_existing_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, _ = make_valid_project(Path(tmp))
            output = Path(tmp) / "keep.json"
            output.write_text("keep", encoding="utf-8")
            result = subprocess.run([sys.executable, str(IMPACT), str(project), "--changed-id", "node-foundations", "--output", str(output)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(output.read_text(encoding="utf-8"), "keep")

    def test_unverified_core_resource_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["resources"][0].update({"verification_status": "needs_verification", "access_status": "unknown"})
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("B-05", result.stdout)

    def test_competency_cycle_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["competencies"][0]["prerequisite_ids"] = ["comp-deliver"]
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("COMP_CYCLE", result.stdout)

    def test_cross_linked_challenge_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["knowledge_nodes"][0]["challenge_ids"] = ["challenge-edit"]
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("CHALLENGE_OWNERSHIP", result.stdout)

    def test_resource_relationship_must_be_reciprocal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["resources"][0]["coverage_node_ids"] = ["node-edit"]
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("RESOURCE_OWNERSHIP", result.stdout)

    def test_quality_score_must_match_dimensions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["quality_gate"]["score"] = 99
            write_json(project_path, project)
            write_json(project_path.parent / "artifacts" / "quality-gate.json", {"node": "N13", "status": "passed", "updated_at": STAMP, "data": project["quality_gate"]})
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("weighted dimension score", result.stdout)

    def test_stage_unlock_divergence_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["stages"][1]["unlock_rule"]["prerequisite_node_ids"] = []
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("STAGE_UNLOCK_MISMATCH", result.stdout)

    def test_missing_reverse_unlock_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["knowledge_nodes"][0]["unlock_ids"] = []
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("NODE_UNLOCK_MISMATCH", result.stdout)

    def test_coverage_resource_set_must_match_node(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["coverage"][0]["resource_ids"] = []
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("COVERAGE_RESOURCE_MISMATCH", result.stdout)

    def test_rejected_resource_cannot_power_core_node(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary_path = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["resources"][0].update({"status": "rejected", "rejection_reason": "Not suitable"})
            write_json(project_path, project)
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["main_resource_ids"] = ["res-edit"]
            write_json(summary_path, summary)
            result = self.run_validator(project_path, summary_path)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("uses non-selected res-guide", result.stdout)

    def test_dangling_evidence_reference_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["project_state"]["evidence_ids"] = ["evidence-missing"]
            write_json(project_path, project)
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("EVIDENCE_REF", result.stdout)

    def test_final_validation_requires_delivered_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary_path = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["project_meta"]["status"] = "ready"
            write_json(project_path, project)
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["status"] = "ready"
            write_json(summary_path, summary)
            final = self.run_validator(project_path, summary_path)
            self.assertNotEqual(final.returncode, 0)
            self.assertIn("DELIVERY_STATUS", final.stdout)
            preflight = subprocess.run([sys.executable, str(VALIDATE), str(project_path), "--summary", str(summary_path), "--preflight"], capture_output=True, text=True)
            self.assertEqual(preflight.returncode, 0, preflight.stdout + preflight.stderr)

    def test_summary_argument_is_required(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, _ = make_valid_project(Path(tmp))
            result = subprocess.run([sys.executable, str(VALIDATE), str(project)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("--summary", result.stderr)

    def test_empty_passed_artifact_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, summary = make_valid_project(Path(tmp))
            artifact = project.parent / "artifacts" / "query-plan.json"
            payload = json.loads(artifact.read_text(encoding="utf-8"))
            payload["data"] = {}
            write_json(artifact, payload)
            result = self.run_validator(project, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("ARTIFACT_EVIDENCE", result.stdout)

    def test_summary_capability_and_instructions_are_checked(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project, summary_path = make_valid_project(Path(tmp))
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            summary["can_do"] = "Perform unsafe regulated work"
            summary["change_request_instructions"] = ""
            write_json(summary_path, summary)
            result = self.run_validator(project, summary_path)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("summary can_do", result.stdout)
            self.assertIn("change_request_instructions", result.stdout)

    def test_quality_dimensions_and_case_evidence_are_required(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            project_path, summary = make_valid_project(Path(tmp))
            project = json.loads(project_path.read_text(encoding="utf-8"))
            project["quality_gate"]["dimension_scores"]["resource_research"] = 79
            project["quality_gate"]["acceptance_cases"][0]["evidence_refs"] = ["evidence-missing"]
            write_json(project_path, project)
            write_json(project_path.parent / "artifacts" / "quality-gate.json", {"node": "N13", "status": "passed", "updated_at": STAMP, "data": project["quality_gate"]})
            result = self.run_validator(project_path, summary)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("QUALITY_DIMENSION", result.stdout)
            self.assertIn("AC-30 -> missing evidence-missing", result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
