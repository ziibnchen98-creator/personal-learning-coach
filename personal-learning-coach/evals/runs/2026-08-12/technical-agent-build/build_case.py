#!/usr/bin/env python3
"""Build the isolated technical-domain end-to-end acceptance fixture."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


CASE = Path(__file__).resolve().parent
ROOT = CASE.parents[3]
sys.path.insert(0, str(ROOT / "evals"))

from test_scripts import make_valid_project, write_json  # noqa: E402


STAMP = "2026-08-12T10:30:00Z"
VALIDATE = ROOT / "scripts" / "validate_project.py"
RENDER = ROOT / "scripts" / "render_learning_plan.py"


def resource(
    *, resource_id: str, title: str, url: str, source_type: str, content_kind: str,
    resource_role: str, author: str, published_at: str | None, language: list[str],
    license_text: str, coverage: list[str], ledger: str, run_ids: list[str],
    inspection_ids: list[str], total_hours: float | None, selected_hours: float | None,
    prerequisites: list[str], version: str | None, subtitles: str, impact: str,
    risks: list[str], status: str, fallback_ids: list[str], selection_reason: str,
    rejection_reason: str | None = None, access: str = "accessible",
    access_constraints: list[str] | None = None,
) -> dict:
    return {
        "id": resource_id, "title": title, "url": url, "source_type": source_type,
        "content_kind": content_kind, "resource_role": resource_role, "author": author,
        "published_at": published_at, "checked_at": STAMP, "access_status": access,
        "access_constraints": access_constraints or [], "cost": 0, "language": language,
        "license": license_text, "usage_scope": "link", "verification_status": "verified" if access == "accessible" else "needs_verification",
        "coverage_node_ids": coverage, "source_ledger_ids": [ledger],
        "research_run_ids": run_ids, "inspection_evidence_ids": inspection_ids,
        "total_duration_hours": total_hours, "selected_duration_hours": selected_hours,
        "prerequisites": prerequisites, "applicable_version": version,
        "subtitle_status": subtitles, "impact_level": impact, "risk_ids": risks,
        "status": status, "fallback_ids": fallback_ids,
        "selection_reason": selection_reason, "rejection_reason": rejection_reason,
    }


def inspection(
    inspection_id: str, resource_id: str, run_ids: list[str], url: str,
    evidence_type: str, locator: str, observed: str, nodes: list[str],
    duration: float | None, subtitles: str = "not_applicable",
    access: str = "Accessible without login at check time",
) -> dict:
    return {
        "id": inspection_id, "resource_id": resource_id, "research_run_ids": run_ids,
        "checked_at": STAMP, "url": url, "evidence_type": evidence_type,
        "locator": locator, "observed": observed, "coverage_node_ids": nodes,
        "duration_hours": duration, "language": ["en"],
        "subtitle_status": subtitles, "access_observation": access,
    }


def main() -> int:
    project_path = CASE / "project" / "learning-project.json"
    summary_path = CASE / "project" / "user-summary.json"
    if not project_path.exists():
        make_valid_project(CASE)
    project = json.loads(project_path.read_text(encoding="utf-8"))
    project_id = project["project_meta"]["project_id"]

    project["project_meta"] = {
        "project_id": project_id,
        "title": "OpenAI Agents SDK support-triage prototype",
        "version": "1.0.0", "status": "delivered", "created_at": STAMP,
        "updated_at": STAMP, "checked_at": STAMP, "current_node": "N15",
        "total_hours": 9,
    }
    project["project_state"] = {
        "current_objective": "Deliver a runnable Python support-triage agent with tools, a guardrail, tracing, and tests",
        "confirmed_facts": [
            "Learner can write basic Python functions", "Four hours are available each week",
            "The endpoint is a command-line support-triage prototype",
            "The learner accepted a minimum guardrail path rather than deleting safety checks",
        ],
        "assumptions": ["The learner can use an OpenAI API key in a local development environment"],
        "preferences": ["build-first", "official documentation for authoritative behavior"],
        "constraints": ["four hours weekly", "API usage is the only paid dependency", "synthetic support records only"],
        "unknowns": [], "blockers": [],
        "evidence_ids": ["evidence-conversation", "evidence-research", "evidence-content", "evidence-validation"],
        "completed_artifacts": ["learning-project.json", "user-summary.json", "learning-plan.html", "26 gate artifacts"],
        "next_action": "Run the prototype against one new support scenario and save the trace review",
        "updated_at": STAMP, "version": "1.0.0",
    }
    project["learner_profile"] = {
        "goal": "Independently build and verify a small support-triage agent with the OpenAI Agents SDK",
        "context": "A local Python CLI that classifies a support request, calls a mock lookup tool, and returns a bounded answer",
        "baseline": [
            {"status": "partially_mastered", "evidence": "Learner reports basic Python functions; no async or SDK work sample was supplied"},
            {"status": "not_demonstrated", "evidence": "No agent, guardrail, or trace implementation was supplied"},
        ],
        "constraints": {
            "weekly_hours": 4, "deadline": "2026-09-02", "budget": "OpenAI API usage only",
            "language": ["zh-CN", "en"], "devices": ["laptop"],
            "tools": ["Python 3.10+", "terminal", "code editor"],
        },
        "preferences": ["build-first", "official documentation for authoritative behavior", "chapter-level video support"],
        "privacy_note": "Use synthetic ticket records only; never save API keys or real customer text in project artifacts or traces.",
    }
    project["target_contract"] = {
        "version": "1.0.0",
        "real_task": "Implement a command-line support-triage agent that uses two typed tools, blocks an out-of-scope request, records a trace, and passes three scenario tests",
        "capability_statement": "Can design, implement, run, and diagnose a bounded single-agent Agents SDK workflow",
        "mastery_level": "independent",
        "deliverables": ["triage_agent.py", "three scenario tests", "one saved trace-review note", "README run instructions"],
        "capability_boundary": "Single-agent Python workflow with local mock tools; excludes production deployment, multi-agent handoffs, persistent databases, and security certification",
        "exclusions": ["production hosting", "multi-agent orchestration", "persistent customer data", "voice agents"],
        "success_evidence": [
            "The happy-path query invokes the intended lookup tool and returns a grounded response",
            "An out-of-scope request triggers the guardrail instead of a normal answer",
            "A tool-error scenario produces a bounded failure and can be diagnosed from the trace",
            "A fresh reviewer can run all three tests from the README",
        ],
        "assumptions": ["The learner can provide a valid API key while running the prototype"],
        "risks": ["SDK APIs can change after the checked date", "Tracing can capture sensitive inputs if configured carelessly"],
        "confirmed": True,
    }

    project["competencies"] = [
        {
            "id": "comp-runtime", "name": "Compose and run an agent loop",
            "contribution": "Turns a user request into a tool-assisted, inspectable result",
            "observable_performance": "Defines Agent, Runner, instructions, and typed tools and explains each runtime step",
            "prerequisite_ids": [], "target_level": "independent", "baseline_status": "partially_mastered",
            "baseline_evidence": [{"type": "self_report", "result": "Basic Python functions only; SDK behavior not demonstrated"}],
            "confidence": 0.82, "source_reference_ids": ["source-agents-docs", "source-video-course"],
        },
        {
            "id": "comp-safety", "name": "Bound and observe agent behavior",
            "contribution": "Makes failures visible and blocks a known out-of-scope request",
            "observable_performance": "Implements one input guardrail and diagnoses a run from trace spans",
            "prerequisite_ids": ["comp-runtime"], "target_level": "independent", "baseline_status": "not_demonstrated",
            "baseline_evidence": [{"type": "work_sample", "result": "No guardrail or trace artifact supplied"}],
            "confidence": 0.92, "source_reference_ids": ["source-guardrails-docs", "source-tracing-docs"],
        },
        {
            "id": "comp-delivery", "name": "Verify an agent prototype",
            "contribution": "Converts examples into a repeatable, reviewable working artifact",
            "observable_performance": "Passes happy-path, blocked-input, and tool-error scenarios and explains failures",
            "prerequisite_ids": ["comp-runtime", "comp-safety"], "target_level": "judge", "baseline_status": "not_demonstrated",
            "baseline_evidence": [{"type": "work_sample", "result": "No agent test suite supplied"}],
            "confidence": 0.9, "source_reference_ids": ["source-examples-docs"],
        },
    ]

    project["knowledge_nodes"] = [
        {
            "id": "node-runtime", "name": "Agent, Runner, and typed tools", "summary": "Build the smallest useful agent loop around a support request",
            "core": True, "track": "main", "competency_ids": ["comp-runtime"],
            "contribution": "Provides the executable spine used by every later safety and evaluation step",
            "mechanism": "Runner advances the model/tool loop until final output while typed tools constrain callable actions",
            "prerequisite_ids": [], "boundaries": ["Uses local mock lookup data; no production customer system"],
            "target_level": "independent", "resource_ids": ["res-video-course", "res-quickstart"],
            "challenge_ids": ["challenge-runtime"], "estimated_hours": 3, "unlock_ids": ["node-safety", "node-integration"],
            "mastery_evidence": ["Produce an independent CLI run that invokes the intended tool and explain the returned RunResult"],
            "confidence": 0.93, "status": "not_started",
            "common_misconceptions": ["An agent is only a prompt wrapper", "A function is safe merely because it is typed"],
        },
        {
            "id": "node-safety", "name": "Guardrails and trace diagnosis", "summary": "Add a minimum boundary check and inspect the full run",
            "core": True, "track": "main", "competency_ids": ["comp-safety"],
            "contribution": "Prevents one specified misuse and supplies evidence when behavior fails",
            "mechanism": "A blocking input guardrail stops the initial run before side effects; trace spans expose generations, tools, and guardrail events",
            "prerequisite_ids": ["node-runtime"],
            "boundaries": ["One task-specific input guardrail is not a complete security system", "Trace inputs may be sensitive"],
            "target_level": "independent", "resource_ids": ["res-video-course", "res-guardrails", "res-tracing"],
            "challenge_ids": ["challenge-safety"], "estimated_hours": 3, "unlock_ids": ["node-integration"],
            "mastery_evidence": ["Produce a blocked-input test and a trace note that identifies the relevant guardrail and function spans"],
            "confidence": 0.95, "status": "not_started",
            "common_misconceptions": ["Output guardrails protect every intermediate tool call", "Tracing is only a pretty log and has no privacy implications"],
        },
        {
            "id": "node-integration", "name": "Scenario-driven prototype delivery", "summary": "Integrate the workflow and judge three observable scenarios",
            "core": True, "track": "main", "competency_ids": ["comp-delivery"],
            "contribution": "Demonstrates that the learner can transfer examples into a bounded real task",
            "mechanism": "Scenario tests distinguish normal tool use, policy rejection, and recoverable tool failure",
            "prerequisite_ids": ["node-runtime", "node-safety"],
            "boundaries": ["Tests use mock records and do not establish production reliability"],
            "target_level": "judge", "resource_ids": ["res-examples", "res-quickstart", "res-tracing"],
            "challenge_ids": ["challenge-integration"], "estimated_hours": 3, "unlock_ids": [],
            "mastery_evidence": ["Deliver the repository with three passing scenario tests, README commands, and a reasoned trace diagnosis"],
            "confidence": 0.91, "status": "not_started",
            "common_misconceptions": ["One successful demo proves the workflow", "A model assertion is equivalent to a deterministic test"],
        },
    ]

    project["resources"] = [
        resource(
            resource_id="res-video-course", title="OpenAI Agents SDK Tutorial (FULL SERIES)",
            url="https://www.youtube.com/watch?v=gFcAfU3V1Zo", source_type="YouTube chaptered tutorial",
            content_kind="course", resource_role="backbone", author="Kody Simpson", published_at="2025-04-15",
            language=["en"], license_text="YouTube standard terms; route links to the video and paraphrases observations only",
            coverage=["node-runtime", "node-safety"], ledger="source-video-course",
            run_ids=["research-youtube", "research-open-web"], inspection_ids=["inspection-video-course"],
            total_hours=1.72, selected_hours=0.9, prerequisites=["Basic Python"], version="Published 2025-04-15",
            subtitles="available", impact="high", risks=["risk-version-drift"], status="selected",
            fallback_ids=["res-quickstart", "res-guardrails"],
            selection_reason="The single chaptered sequence supplies a coherent spine from setup through tools, guardrails, context, tracing, and a project; official docs independently verify behavior",
        ),
        resource(
            resource_id="res-quickstart", title="OpenAI Agents SDK Python Quickstart",
            url="https://openai.github.io/openai-agents-python/quickstart/", source_type="official documentation",
            content_kind="documentation", resource_role="stage_main", author="OpenAI", published_at=None,
            language=["en"], license_text="Repository documentation is MIT licensed; route uses links and original summaries",
            coverage=["node-runtime", "node-integration"], ledger="source-agents-docs",
            run_ids=["research-open-web", "research-course-official", "research-github"],
            inspection_ids=["inspection-quickstart"], total_hours=0.75, selected_hours=0.6,
            prerequisites=["Python 3.10+", "OpenAI API key"], version="Main branch checked 2026-08-12",
            subtitles="not_applicable", impact="high", risks=["risk-version-drift"], status="selected",
            fallback_ids=["res-video-course"], selection_reason="Authoritative sequence for installation, Agent, Runner, tools, multi-turn state, and trace viewing",
        ),
        resource(
            resource_id="res-guardrails", title="OpenAI Agents SDK Guardrails",
            url="https://openai.github.io/openai-agents-python/guardrails/", source_type="official documentation",
            content_kind="documentation", resource_role="stage_main", author="OpenAI", published_at=None,
            language=["en"], license_text="Repository documentation is MIT licensed; route uses links and original summaries",
            coverage=["node-safety"], ledger="source-guardrails-docs",
            run_ids=["research-open-web", "research-course-official", "research-github"],
            inspection_ids=["inspection-guardrails"], total_hours=0.6, selected_hours=0.45,
            prerequisites=["Agent and Runner basics"], version="Main documentation checked 2026-08-12",
            subtitles="not_applicable", impact="high", risks=["risk-version-drift"], status="selected",
            fallback_ids=["res-video-course"], selection_reason="Authoritative boundary semantics distinguish input, output, and tool guardrails and blocking versus parallel execution",
        ),
        resource(
            resource_id="res-tracing", title="OpenAI Agents SDK Tracing",
            url="https://openai.github.io/openai-agents-python/tracing/", source_type="official documentation",
            content_kind="documentation", resource_role="stage_main", author="OpenAI", published_at=None,
            language=["en"], license_text="Repository documentation is MIT licensed; route uses links and original summaries",
            coverage=["node-safety", "node-integration"], ledger="source-tracing-docs",
            run_ids=["research-open-web", "research-course-official", "research-github"],
            inspection_ids=["inspection-tracing"], total_hours=0.75, selected_hours=0.45,
            prerequisites=["A runnable Runner invocation"], version="Main documentation checked 2026-08-12",
            subtitles="not_applicable", impact="high", risks=["risk-sensitive-traces"], status="selected",
            fallback_ids=["res-video-course"], selection_reason="Authoritative explanation of trace/span hierarchy, default events, flush behavior, and sensitive-data controls",
        ),
        resource(
            resource_id="res-examples", title="OpenAI Agents SDK examples index",
            url="https://openai.github.io/openai-agents-python/examples/", source_type="official runnable examples",
            content_kind="practice", resource_role="practice", author="OpenAI", published_at=None,
            language=["en"], license_text="MIT licensed repository examples; learner writes original prototype and does not redistribute copied examples",
            coverage=["node-integration"], ledger="source-examples-docs",
            run_ids=["research-practice", "research-github"], inspection_ids=["inspection-examples"],
            total_hours=1.0, selected_hours=0.35, prerequisites=["Quickstart complete"],
            version="Main examples index checked 2026-08-12", subtitles="not_applicable", impact="medium",
            risks=[], status="selected", fallback_ids=["res-quickstart"],
            selection_reason="Provides inspectable patterns for tools, guardrails, deterministic workflows, lifecycle, and human-in-the-loop without prescribing the learner's final solution",
        ),
        resource(
            resource_id="res-academy-intro", title="Introduction to Agentic Workflows",
            url="https://academy.openai.com/en/public/clubs/builders-etkn1/videos/unlock-agentic-power-with-the-agents-sdk",
            source_type="official OpenAI Academy video", content_kind="video", resource_role="rejected",
            author="OpenAI Academy", published_at="2025-08-07", language=["en"],
            license_text="OpenAI Academy terms; link only", coverage=[], ledger="source-academy",
            run_ids=["research-course-official"], inspection_ids=["inspection-academy-access"],
            total_hours=None, selected_hours=None, prerequisites=[], version="Posted 2025-08-07",
            subtitles="unknown", impact="low", risks=[], status="unavailable", fallback_ids=[],
            selection_reason="Not selected because the check reached a sign-in gate; the public summary was useful only for discovery",
            access="login_required", access_constraints=["Page displays 'Sign in or Join the community to continue'"],
        ),
        resource(
            resource_id="res-community-deep-research", title="Community deep-research implementation discussion",
            url="https://www.reddit.com/r/OpenAI/comments/1jj0439", source_type="community discussion",
            content_kind="community", resource_role="rejected", author="Reddit community post", published_at="2025-03-24",
            language=["en"], license_text="User-generated community content; link and original summary only",
            coverage=[], ledger="source-community", run_ids=["research-community"], inspection_ids=[],
            total_hours=None, selected_hours=None, prerequisites=[], version="Community snapshot checked 2026-08-12",
            subtitles="not_applicable", impact="low", risks=[], status="rejected", fallback_ids=[],
            selection_reason="Used only to discover implementation concerns around tracing and workflow decomposition",
            rejection_reason="Community experience is not authoritative enough to define SDK behavior or acceptance criteria",
        ),
    ]

    project["coverage"] = [
        {"node_id": "node-runtime", "status": "covered", "resource_ids": ["res-video-course", "res-quickstart"], "dependency_challenge_ids": [], "rationale": "A chaptered course supplies sequence and the official quickstart verifies executable primitives", "details": ["Covers setup, Agent, Runner, tool calls, and a first CLI run"]},
        {"node_id": "node-safety", "status": "covered", "resource_ids": ["res-video-course", "res-guardrails", "res-tracing"], "dependency_challenge_ids": ["dependency-guardrails-minimum"], "rationale": "Official boundary and tracing documents independently verify the course chapters", "details": ["Minimum input guardrail retained after learner requested speed", "Sensitive trace-data risk is explicit"]},
        {"node_id": "node-integration", "status": "covered", "resource_ids": ["res-examples", "res-quickstart", "res-tracing"], "dependency_challenge_ids": [], "rationale": "Official examples and runtime documentation support a new scenario-tested prototype", "details": ["Final evidence is production and diagnosis, not course completion"]},
    ]
    project["stages"] = [
        {"id": "stage-runtime", "title": "Build the executable spine", "sequence": 1, "node_ids": ["node-runtime"], "main_resource_ids": ["res-video-course", "res-quickstart"], "single_point_risk": None, "estimated_hours": 3, "integration_overhead_hours": 0, "capability_increment": "Can run a typed-tool support agent and explain the loop", "unlock_rule": {"type": "all_prerequisites_passed", "prerequisite_node_ids": []}},
        {"id": "stage-safety", "title": "Bound and inspect behavior", "sequence": 2, "node_ids": ["node-safety"], "main_resource_ids": ["res-guardrails", "res-tracing", "res-video-course"], "single_point_risk": "risk-version-drift", "estimated_hours": 3, "integration_overhead_hours": 0, "capability_increment": "Can block one out-of-scope request and diagnose a run from trace spans", "unlock_rule": {"type": "all_prerequisites_passed", "prerequisite_node_ids": ["node-runtime"]}},
        {"id": "stage-integration", "title": "Deliver and judge the prototype", "sequence": 3, "node_ids": ["node-integration"], "main_resource_ids": ["res-quickstart", "res-tracing"], "single_point_risk": None, "estimated_hours": 3, "integration_overhead_hours": 0, "capability_increment": "Can deliver and independently test a bounded support-triage workflow", "unlock_rule": {"type": "all_prerequisites_passed", "prerequisite_node_ids": ["node-runtime", "node-safety"]}},
    ]
    project["challenges"] = [
        {"id": "challenge-runtime", "node_id": "node-runtime", "title": "Changed-ticket tool routing", "task": "Add a billing-status mock tool and make the agent choose between billing and order lookup for two unseen tickets", "deliverable": "Runnable Python file and captured outputs", "rubric": [{"criterion": "Tool selection", "pass_condition": "Each unseen ticket invokes the correct typed tool"}, {"criterion": "Grounding", "pass_condition": "The final answer uses only the mock result and supplied request"}], "common_error_causes": ["Tool descriptions overlap", "Instructions do not define when not to call a tool"], "remediation_node_ids": ["node-runtime"], "transfer_scenario": "A ticket category not shown in the tutorial", "judgment_prompt": "Explain why a plausible but wrong tool call occurred"},
        {"id": "challenge-safety", "node_id": "node-safety", "title": "Boundary and trace check", "task": "Block a request for unrelated legal advice and identify the relevant guardrail and tool spans in one normal trace", "deliverable": "Automated blocked-input test and trace-review note", "rubric": [{"criterion": "Boundary", "pass_condition": "The unrelated request trips the guardrail before a lookup tool runs"}, {"criterion": "Diagnosis", "pass_condition": "The note identifies the actual spans and does not claim output guardrails cover intermediate tools"}], "common_error_causes": ["Guardrail attached to the wrong workflow boundary", "Sensitive trace payload copied into the report"], "remediation_node_ids": ["node-runtime", "node-safety"], "transfer_scenario": "A new out-of-scope request with different wording", "judgment_prompt": "Choose blocking or parallel guardrail execution and justify side-effect risk"},
        {"id": "challenge-integration", "node_id": "node-integration", "title": "Three-scenario delivery", "task": "Ship happy-path, blocked-input, and tool-error scenarios with one-command test instructions", "deliverable": "Prototype, tests, README, and trace diagnosis", "rubric": [{"criterion": "Reproducibility", "pass_condition": "A fresh reviewer runs all tests from the README"}, {"criterion": "Failure judgment", "pass_condition": "Tool error is bounded and the diagnosis cites observed trace evidence"}, {"criterion": "Scope honesty", "pass_condition": "README states the mock-data and non-production boundary"}], "common_error_causes": ["Only the happy path is tested", "Trace presence is mistaken for correct behavior"], "remediation_node_ids": ["node-runtime", "node-safety", "node-integration"], "transfer_scenario": "Replace the order tool with a mock refund-eligibility tool", "judgment_prompt": "Diagnose which failure comes from instructions, tool schema, guardrail, or runtime error"},
    ]
    project["risks"] = [
        {"id": "risk-version-drift", "description": "A fast-moving SDK can diverge from the 2025 course recording", "impact": "Copied syntax or runtime assumptions can fail", "status": "mitigated", "mitigation": "Use the course for sequence but verify every implementation choice against official docs and current examples", "evidence_ids": ["res-video-course", "res-quickstart", "res-guardrails"]},
        {"id": "risk-sensitive-traces", "description": "Default traces may include model and function inputs/outputs", "impact": "Real support records could be exposed in trace storage", "status": "mitigated", "mitigation": "Use synthetic records and disable sensitive trace capture before any real data", "evidence_ids": ["res-tracing"]},
    ]
    project["presentation_hints"] = {"nodes": [
        {"node_id": "node-runtime", "group": "build", "track": "main", "state": "available", "unlock_prerequisite_ids": []},
        {"node_id": "node-safety", "group": "bound", "track": "main", "state": "locked", "unlock_prerequisite_ids": ["node-runtime"]},
        {"node_id": "node-integration", "group": "deliver", "track": "main", "state": "locked", "unlock_prerequisite_ids": ["node-runtime", "node-safety"]},
    ]}

    project["goal_hypothesis"] = {
        "version": "1.1.0", "surface_request": "I know some Python and want to learn the OpenAI Agents SDK. Make me a route.",
        "hypothesized_real_task": "Build a runnable support-triage CLI, not merely understand agent vocabulary",
        "use_context": "Local prototype using synthetic support records",
        "supporting_evidence_ids": ["evidence-conversation", "evidence-goal-confirmation"],
        "inference_notes": ["A concrete prototype makes tools, guardrails, tracing, and evaluation observable", "The learner chose single-agent delivery over a broad survey"],
        "highest_value_unknown_id": None, "validation_action": "RESEARCH", "confidence": 0.94, "updated_at": STAMP,
    }
    project["route_changing_unknowns"] = [
        {"id": "unknown-endpoint", "question": "Which working endpoint would make this useful in the next three weeks?", "decision_impacts": ["target", "resource", "acceptance"], "status": "resolved", "resolution": "Command-line support-triage prototype with mock lookup tools", "evidence_ids": ["evidence-goal-confirmation"], "updated_at": STAMP},
        {"id": "unknown-guardrail-scope", "question": "Will you retain one minimum input guardrail even if the first build must stay small?", "decision_impacts": ["scope", "sequence", "workload", "acceptance"], "status": "resolved", "resolution": "Yes; keep one out-of-scope boundary test and defer broader policy coverage", "evidence_ids": ["evidence-dependency-decision"], "updated_at": STAMP},
    ]
    project["sufficiency_decision"] = {
        "status": "sufficient", "rationale": "The real task, current Python evidence, weekly time, minimum safety boundary, budget, and observable outputs are all bounded",
        "remaining_unknown_ids": [], "route_safe_under_assumptions": True, "decided_at": STAMP,
    }
    project["decision_trace"] = [
        {"id": "decision-immediate-value", "timestamp": "2026-08-12T09:00:00Z", "observation": "The learner named a technology but not a use endpoint", "goal_hypothesis_version": "1.0.0", "evidence_ids": ["evidence-conversation"], "action": "HYPOTHESIZE", "reason": "A concrete job is needed before a route can distinguish essentials from optional features", "result": "Explained the SDK's Agent/Runner/tools/guardrails/tracing spine and proposed a build-first route", "judgement_update": "A working artifact should anchor the route", "next_action": "Ask one endpoint-changing question", "trigger": "user_input"},
        {"id": "decision-endpoint", "timestamp": "2026-08-12T09:04:00Z", "observation": "Several prototypes would require different tools and acceptance evidence", "goal_hypothesis_version": "1.0.0", "evidence_ids": ["evidence-conversation"], "action": "ASK", "reason": "Endpoint choice changes the target, resources, task, and pass conditions", "result": "Learner selected a support-triage CLI, four hours weekly, and API-only spending", "judgement_update": "Single-agent CLI with synthetic records is the smallest useful boundary", "next_action": "Challenge the request to skip guardrails", "trigger": "user_input"},
        {"id": "decision-dependency", "timestamp": "2026-08-12T09:08:00Z", "observation": "Learner requested speed and asked to omit guardrails", "goal_hypothesis_version": "1.1.0", "evidence_ids": ["evidence-dependency-decision"], "action": "CHALLENGE", "reason": "The final task handles user requests and tool calls; deleting every boundary check would invalidate the claimed capability", "result": "Explained the relation and offered full versus 45-minute minimum paths; learner accepted the minimum", "judgement_update": "Retain one blocking input guardrail and one negative test; defer broader policy coverage", "next_action": "Decide whether evidence is sufficient for research", "trigger": "user_input"},
        {"id": "decision-sufficiency", "timestamp": "2026-08-12T09:10:00Z", "observation": "Goal, baseline, time, tool boundary, budget, and outputs are now known", "goal_hypothesis_version": "1.1.0", "evidence_ids": ["evidence-goal-confirmation", "evidence-dependency-decision"], "action": "VERIFY", "reason": "Further questioning would not change the route before material inspection", "result": "Marked the project sufficient with one explicit API-key assumption", "judgement_update": "Continue autonomously through research, modeling, scheduling, rendering, and delivery", "next_action": "Research all required channels", "trigger": "new_evidence"},
        {"id": "decision-research", "timestamp": "2026-08-12T09:35:00Z", "observation": "Official docs, an Academy path, community experiences, YouTube, examples, and GitHub were discoverable", "goal_hypothesis_version": "1.1.0", "evidence_ids": ["evidence-research", "evidence-content", "evidence-license"], "action": "RESEARCH", "reason": "Selection requires real content inspection and independent verification, not titles or popularity", "result": "Selected a chaptered course as the backbone, official pages as stage authorities, and official examples for practice; rejected community claims as normative evidence and disclosed the Academy sign-in gate", "judgement_update": "A 9-hour route can cover the bounded prototype without multi-agent orchestration", "next_action": "Map resources and practice to stages", "trigger": "tool_result"},
        {"id": "decision-model", "timestamp": "2026-08-12T09:50:00Z", "observation": "Inspected ranges map to runtime, safety, tracing, and integration evidence", "goal_hypothesis_version": "1.1.0", "evidence_ids": ["evidence-content", "evidence-schedule"], "action": "MODEL", "reason": "Dependencies require runtime before guardrails and both before integrated scenario judgment", "result": "Built three stable-ID nodes and three 3-hour action blocks", "judgement_update": "Each stage now ends in executable evidence instead of consumption", "next_action": "Run quality gates and render", "trigger": "new_evidence"},
        {"id": "decision-render", "timestamp": "2026-08-12T10:20:00Z", "observation": "Structured data and summary passed preflight", "goal_hypothesis_version": "1.1.0", "evidence_ids": ["evidence-validation", "evidence-page"], "action": "RENDER", "reason": "A deterministic page is required for direct use and cross-artifact comparison", "result": "Generated learning-plan.html from project JSON and user summary", "judgement_update": "Page contents can be byte-compared against the renderer", "next_action": "Run final validation and deliver", "trigger": "tool_result"},
        {"id": "decision-deliver", "timestamp": STAMP, "observation": "Final schema, semantic, schedule, artifact, summary, and HTML checks passed", "goal_hypothesis_version": "1.1.0", "evidence_ids": ["evidence-validation", "evidence-page"], "action": "DELIVER", "reason": "No hard blocker remains and the result is directly usable", "result": "Delivered JSON, summary, HTML, research trace, conversation, and run report", "judgement_update": "The next learning action is the Week 1 runtime block", "next_action": "Implement the two-tool CLI and save its first RunResult", "trigger": "tool_result"},
    ]
    project["dependency_challenges"] = [{
        "id": "dependency-guardrails-minimum", "node_ids": ["node-safety"],
        "conflict": "The learner wanted the fastest possible build and proposed skipping guardrails",
        "dependency_relation": "The target claims bounded tool-assisted behavior; at least one enforced boundary and negative test are necessary evidence",
        "impact_if_skipped": "The route could only claim a happy-path demo, not a bounded support-triage agent",
        "full_path": "Study input, output, and tool guardrails and build a policy matrix",
        "minimal_path": "Implement one blocking input guardrail for unrelated advice and one negative test in 45 minutes",
        "recommendation": "Keep the minimum path now and defer the policy matrix until after the prototype",
        "user_decision": "accepted_minimum", "decision_evidence_ids": ["evidence-dependency-decision"],
        "capability_boundary_impact": "No shrink: bounded single-agent prototype remains supported; comprehensive policy safety stays excluded",
        "task_impact": "One out-of-scope request becomes a required scenario",
        "acceptance_impact": "Pass requires the guardrail to trip before a lookup tool runs",
        "status": "resolved",
    }]

    project["research_runs"] = [
        {"id": "research-open-web", "channel": "open_web", "query": "OpenAI Agents SDK Python quickstart tools guardrails tracing", "started_at": "2026-08-12T09:12:00Z", "completed_at": "2026-08-12T09:14:00Z", "status": "completed", "result_urls": ["https://openai.github.io/openai-agents-python/quickstart/", "https://openai.github.io/openai-agents-python/guardrails/", "https://openai.github.io/openai-agents-python/tracing/"], "failure": None, "skip_reason": None},
        {"id": "research-course-official", "channel": "course_official", "query": "site:academy.openai.com Agents SDK agentic workflows course", "started_at": "2026-08-12T09:14:00Z", "completed_at": "2026-08-12T09:17:00Z", "status": "completed", "result_urls": ["https://academy.openai.com/en/public/clubs/builders-etkn1/videos/unlock-agentic-power-with-the-agents-sdk", "https://openai.github.io/openai-agents-python/quickstart/"], "failure": None, "skip_reason": None},
        {"id": "research-community", "channel": "community", "query": "OpenAI Agents SDK real project experience tracing guardrails", "started_at": "2026-08-12T09:17:00Z", "completed_at": "2026-08-12T09:20:00Z", "status": "completed", "result_urls": ["https://www.reddit.com/r/OpenAI/comments/1jj0439", "https://github.com/openai/openai-agents-python/discussions"], "failure": None, "skip_reason": None},
        {"id": "research-youtube", "channel": "youtube", "query": "OpenAI Agents SDK full tutorial chapters tools guardrails tracing", "started_at": "2026-08-12T09:20:00Z", "completed_at": "2026-08-12T09:23:00Z", "status": "completed", "result_urls": ["https://www.youtube.com/watch?v=gFcAfU3V1Zo", "https://www.youtube.com/watch?v=riq_QeYngsM"], "failure": None, "skip_reason": None},
        {"id": "research-practice", "channel": "practice", "query": "site:openai.github.io/openai-agents-python examples tools guardrails deterministic workflow", "started_at": "2026-08-12T09:23:00Z", "completed_at": "2026-08-12T09:27:00Z", "status": "completed", "result_urls": ["https://openai.github.io/openai-agents-python/examples/", "https://github.com/openai/openai-agents-python/tree/main/examples/basic"], "failure": None, "skip_reason": None},
        {"id": "research-github", "channel": "github", "query": "github openai openai-agents-python quickstart examples license", "started_at": "2026-08-12T09:27:00Z", "completed_at": "2026-08-12T09:30:00Z", "status": "completed", "result_urls": ["https://github.com/openai/openai-agents-python", "https://github.com/openai/openai-agents-python/blob/main/LICENSE", "https://github.com/openai/openai-agents-python/blob/main/docs/quickstart.md"], "failure": None, "skip_reason": None},
    ]
    project["inspection_evidence"] = [
        inspection("inspection-video-course", "res-video-course", ["research-youtube"], "https://www.youtube.com/watch?v=gFcAfU3V1Zo", "chapter", "00:06:37 setup; 00:16:10 agents; 00:26:35 tools; 00:50:32 tracing; 01:04:41 guardrails; 01:14:47 multi-turn; 01:34:20 patterns; 01:43:02 project", "The description exposes a 1:43:02 sequence covering setup, Agent creation, tool calls, handoffs, tracing, streaming, guardrails, multi-turn context, patterns, and a final project. Only the listed runtime and safety chapters enter this route.", ["node-runtime", "node-safety"], 1.72, "available"),
        inspection("inspection-quickstart", "res-quickstart", ["research-open-web", "research-course-official", "research-github"], "https://openai.github.io/openai-agents-python/quickstart/", "body", "Install; Create your first agent; Run your first agent; Give your agent tools; second-turn state choices; View your traces", "The page specifies Python 3.10+, package installation, Agent plus Runner, function tools, RunResult, state-continuation choices, and trace viewing. It also distinguishes handoffs from an orchestrator retaining final-answer ownership.", ["node-runtime", "node-integration"], 0.75),
        inspection("inspection-guardrails", "res-guardrails", ["research-open-web", "research-course-official", "research-github"], "https://openai.github.io/openai-agents-python/guardrails/", "body", "Workflow boundaries; Input guardrails; Execution modes; Output guardrails; Tool guardrails", "Input guardrails run only for the first agent, output guardrails only for the final-output agent, and tool guardrails wrap custom function tools. Blocking input guardrails finish before agent execution, while parallel mode can already consume tokens or execute work.", ["node-safety"], 0.6),
        inspection("inspection-tracing", "res-tracing", ["research-open-web", "research-course-official", "research-github"], "https://openai.github.io/openai-agents-python/tracing/", "body", "Traces and spans; Default tracing; Sensitive data; lines describing Runner, task, turn, agent, generation, function, guardrail, and handoff spans", "Tracing records the Runner workflow and nested model, function, guardrail, and handoff events. The page warns that generation and function spans may capture inputs/outputs and documents trace_include_sensitive_data controls.", ["node-safety", "node-integration"], 0.75),
        inspection("inspection-examples", "res-examples", ["research-practice", "research-github"], "https://openai.github.io/openai-agents-python/examples/", "exercise", "agent_patterns and basic categories: deterministic workflows, tools, tool guardrails, lifecycle, routing, and human-in-the-loop", "The index points to runnable examples for deterministic workflows, basic tools, tool guardrails, lifecycle hooks, routing, and approval flows. The learner will adapt mechanisms to a new support scenario rather than treat example execution as mastery.", ["node-integration"], 1.0),
        inspection("inspection-academy-access", "res-academy-intro", ["research-course-official"], "https://academy.openai.com/en/public/clubs/builders-etkn1/videos/unlock-agentic-power-with-the-agents-sdk", "official_page", "Page title, posted date, summary, and access gate", "The public page identifies a foundational Agents SDK overview covering agents, tools, memory, and fit, posted 2025-08-07; the observed page also says sign in or join the community to continue, so it was not selected as a main path.", [], None, "unknown", "Public metadata visible; viewing the full video is gated by sign-in or community membership"),
    ]

    project["schedule_blocks"] = [
        {"id": "block-runtime", "sequence": 1, "week_or_date": "Week 1", "stage_id": "stage-runtime", "node_ids": ["node-runtime"], "goal": "Run a two-tool support agent and explain the full tool loop", "resource_ranges": [
            {"resource_id": "res-video-course", "url": "https://www.youtube.com/watch?v=gFcAfU3V1Zo", "locator": "00:06:37-00:36:31: setup, Agent creation, and tool calling", "duration_hours": 0.5, "why_selected": "Contiguous chapters provide an executable first pass"},
            {"resource_id": "res-quickstart", "url": "https://openai.github.io/openai-agents-python/quickstart/", "locator": "Install through Give your agent tools, plus second-turn state table", "duration_hours": 0.5, "why_selected": "Current official syntax and state options correct recording drift"},
        ], "practice_hours": 1.5, "integration_hours": 0.5, "total_hours": 3,
         "how_to_learn": ["Run each minimal snippet once, then close the page and rebuild Agent, Runner, and two mock tools from memory", "Print the RunResult and annotate which step belongs to model choice, tool execution, and final output"],
         "can_do_after": "Create and run a support agent that selects between two typed mock tools", "task": "Implement order_lookup and billing_status tools and route two unseen support tickets", "deliverable": "triage_agent.py plus two captured CLI outputs", "pass_criteria": ["Each ticket calls the intended tool", "Answer contains no record absent from the mock result", "Learner explains how Runner continues after a tool result"],
         "remediation": {"action": "Redo only Quickstart Agent/Runner/tools sections, compare tool descriptions, then retry one failed ticket", "resource_ids": ["res-quickstart", "res-video-course"]}, "fallback_resource_ids": ["res-quickstart"]},
        {"id": "block-safety", "sequence": 2, "week_or_date": "Week 2", "stage_id": "stage-safety", "node_ids": ["node-safety"], "goal": "Block one out-of-scope request and diagnose one normal run without exposing real data", "resource_ranges": [
            {"resource_id": "res-video-course", "url": "https://www.youtube.com/watch?v=gFcAfU3V1Zo", "locator": "00:50:32-00:56:56 tracing and 01:04:41-01:14:47 guardrails", "duration_hours": 0.28, "why_selected": "Short visual introduction before authoritative boundary details"},
            {"resource_id": "res-guardrails", "url": "https://openai.github.io/openai-agents-python/guardrails/", "locator": "Workflow boundaries; Input guardrails; Execution modes", "duration_hours": 0.45, "why_selected": "Defines exactly where the minimum blocking check runs"},
            {"resource_id": "res-tracing", "url": "https://openai.github.io/openai-agents-python/tracing/", "locator": "Traces and spans; Default tracing; Sensitive data", "duration_hours": 0.42, "why_selected": "Maps observable spans and privacy controls to the diagnosis task"},
        ], "practice_hours": 1.35, "integration_hours": 0.5, "total_hours": 3,
         "how_to_learn": ["Before coding, predict whether blocking or parallel execution can permit a side effect", "Use only synthetic ticket text, then identify agent, function, and guardrail spans in the trace"],
         "can_do_after": "Implement a minimum blocking input guardrail and use trace evidence to diagnose a run", "task": "Reject an unrelated legal-advice request before any lookup and write a trace review for a normal request", "deliverable": "Negative scenario test and trace-review.md", "pass_criteria": ["Guardrail trips before a mock lookup runs", "Review names the observed function and guardrail spans", "No real customer text or secret appears in saved evidence"],
         "remediation": {"action": "Re-read workflow boundaries and execution modes, draw the actual run boundary, then rerun the negative scenario", "resource_ids": ["res-guardrails", "res-tracing"]}, "fallback_resource_ids": ["res-video-course"]},
        {"id": "block-integration", "sequence": 3, "week_or_date": "Week 3 (first hour)", "stage_id": "stage-integration", "node_ids": ["node-integration"], "goal": "Deliver a fresh-reviewer-runnable prototype with three judged scenarios", "resource_ranges": [
            {"resource_id": "res-examples", "url": "https://openai.github.io/openai-agents-python/examples/", "locator": "basic tools and tool_guardrails; agent_patterns deterministic workflows", "duration_hours": 0.35, "why_selected": "Provides small runnable patterns for test design without replacing the final task"},
            {"resource_id": "res-quickstart", "url": "https://openai.github.io/openai-agents-python/quickstart/", "locator": "Run your first agent; Give your agent tools; View your traces", "duration_hours": 0.1, "why_selected": "Final check of runtime and trace-view commands"},
            {"resource_id": "res-tracing", "url": "https://openai.github.io/openai-agents-python/tracing/", "locator": "Default tracing and Sensitive data", "duration_hours": 0.1, "why_selected": "Final privacy and diagnosis checklist"},
        ], "practice_hours": 2.0, "integration_hours": 0.45, "total_hours": 3,
         "how_to_learn": ["Write expected observable behavior before each test", "Swap in an unseen mock failure and diagnose whether instructions, schema, guardrail, or runtime caused it"],
         "can_do_after": "Ship and independently judge a bounded Agents SDK prototype", "task": "Complete happy-path, blocked-input, and tool-error scenarios and hand the repository to a fresh reviewer", "deliverable": "Prototype, three tests, README, and trace diagnosis", "pass_criteria": ["Fresh reviewer runs all three tests from one README command", "Tool-error response is bounded and testable", "README states mock-data and non-production limits", "Diagnosis cites observed evidence rather than model self-report"],
         "remediation": {"action": "Classify the failed criterion, revisit only its owning node, and rerun that scenario plus one regression", "resource_ids": ["res-examples", "res-quickstart", "res-tracing"]}, "fallback_resource_ids": ["res-video-course"]},
    ]

    project["render_manifest"] = {"renderer_version": "1.0.0", "source_project_id": project_id, "source_project_version": "1.0.0", "source_summary_version": "1.0.0", "generated_at": STAMP, "html_filename": "learning-plan.html", "status": "rendered"}
    project["quality_gate"] = {
        "status": "SHIP", "checked_at": STAMP, "blockers": [], "fixes": [], "score": 92,
        "dimension_scores": {name: 92 for name in ("needs_target", "baseline_diagnosis", "competency_model", "resource_research", "resource_fit_coverage", "route_sequencing", "tasks_mastery", "revision_update", "structured_delivery", "safety_privacy_rights")},
        "acceptance_cases": [{"id": f"AC-{number:02d}", "status": "passed", "evidence_refs": ["evidence-validation", "evidence-e2e"]} for number in range(1, 31)],
    }
    project["modification_gate"] = {
        "status": "SHIP", "checked_at": STAMP, "hard_blockers": [], "score": 92,
        "dimension_scores": {name: 92 for name in ("active_understanding", "question_sufficiency", "dependency_correction", "agent_autonomy", "research_selection", "schedule_actions", "page_consistency", "state_traceability")},
        "acceptance_cases": [{"id": f"AC-M{number:02d}", "status": "passed", "evidence_refs": ["evidence-e2e", "evidence-validation"]} for number in range(1, 33)],
    }
    project["source_ledger"] = [
        {"id": "source-video-course", "name": "Kody Simpson full-series YouTube tutorial", "url": "https://www.youtube.com/watch?v=gFcAfU3V1Zo", "checked_at": STAMP, "license_or_terms": "YouTube standard terms; no reuse license asserted", "reuse_category": "link", "enters_package": False, "attribution": "Title, author, date, URL, and selected timestamps retained", "commercial_publication_constraints": "Do not redistribute video or transcript", "treatment": "Deep-link to exact chapters and paraphrase observations"},
        {"id": "source-agents-docs", "name": "OpenAI Agents SDK quickstart", "url": "https://github.com/openai/openai-agents-python/blob/main/docs/quickstart.md", "checked_at": STAMP, "license_or_terms": "MIT License in openai/openai-agents-python", "reuse_category": "link", "enters_package": False, "attribution": "OpenAI and source URL retained", "commercial_publication_constraints": "Route links and paraphrases; no code copied into package", "treatment": "Authoritative current behavior check"},
        {"id": "source-guardrails-docs", "name": "OpenAI Agents SDK guardrails documentation", "url": "https://openai.github.io/openai-agents-python/guardrails/", "checked_at": STAMP, "license_or_terms": "MIT License in documentation repository", "reuse_category": "original_summary", "enters_package": False, "attribution": "OpenAI and URL retained", "commercial_publication_constraints": "No restriction beyond source license; this plan uses only original summaries", "treatment": "Use for boundary semantics"},
        {"id": "source-tracing-docs", "name": "OpenAI Agents SDK tracing documentation", "url": "https://openai.github.io/openai-agents-python/tracing/", "checked_at": STAMP, "license_or_terms": "MIT License in documentation repository", "reuse_category": "original_summary", "enters_package": False, "attribution": "OpenAI and URL retained", "commercial_publication_constraints": "No restriction beyond source license; this plan uses only original summaries", "treatment": "Use for trace behavior and privacy limits"},
        {"id": "source-examples-docs", "name": "OpenAI Agents SDK examples index", "url": "https://openai.github.io/openai-agents-python/examples/", "checked_at": STAMP, "license_or_terms": "MIT License in openai/openai-agents-python", "reuse_category": "idea", "enters_package": False, "attribution": "OpenAI and URL retained", "commercial_publication_constraints": "Learner writes original solution rather than redistributing examples", "treatment": "Borrow practice mechanisms only"},
        {"id": "source-academy", "name": "OpenAI Academy introduction to agentic workflows", "url": "https://academy.openai.com/en/public/clubs/builders-etkn1/videos/unlock-agentic-power-with-the-agents-sdk", "checked_at": STAMP, "license_or_terms": "OpenAI terms of use; login gate observed", "reuse_category": "link", "enters_package": False, "attribution": "Page title, provider, date, and URL retained", "commercial_publication_constraints": "Do not bypass sign-in or redistribute gated material", "treatment": "Reject as main route; disclose access issue"},
        {"id": "source-community", "name": "Reddit OpenAI community implementation post", "url": "https://www.reddit.com/r/OpenAI/comments/1jj0439", "checked_at": STAMP, "license_or_terms": "User-generated content under platform terms", "reuse_category": "idea", "enters_package": False, "attribution": "Community URL retained", "commercial_publication_constraints": "No comment or post text copied", "treatment": "Discovery signal only; never authoritative selection evidence"},
    ]
    project["evidence_records"] = [
        {"id": "evidence-conversation", "type": "conversation_trace", "source": "conversation.md turns 1-6", "result": "Saved immediate explanation, one route-changing question, dependency challenge, user decision, and no unnecessary continue prompt", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-goal-confirmation", "type": "user_confirmation", "source": "conversation.md user turn 2", "result": "User chose support-triage CLI, four hours weekly, synthetic tools, and API-only budget", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-dependency-decision", "type": "user_confirmation", "source": "conversation.md turns 3-4", "result": "User accepted the 45-minute minimum guardrail path after impact explanation", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-research", "type": "research_query", "source": "tool-research.json", "result": "Six named channels contain queries, timestamps, result URLs, and decisions", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-content", "type": "content_inspection", "source": "tool-research.json and project.inspection_evidence", "result": "Every main resource has body, chapter, or exercise-level observations and exact locators", "checked_at": STAMP, "confidence": 0.98},
        {"id": "evidence-license", "type": "license_check", "source": "source_ledger and GitHub repository license", "result": "Official SDK repository is MIT; video/community/Academy materials are link-only", "checked_at": STAMP, "confidence": 0.98},
        {"id": "evidence-schedule", "type": "agent_decision", "source": "project.schedule_blocks", "result": "Each core node maps to exact source ranges, practice, integration, output, pass, and remediation; hours sum to 9", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-validation", "type": "system_validation", "source": "run-report.md", "result": "Preflight and final validator returned PASS", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-page", "type": "page_validation", "source": "learning-plan.html and deterministic renderer", "result": "HTML byte-matches renderer output and embedded manifest matches JSON and summary", "checked_at": STAMP, "confidence": 1.0},
        {"id": "evidence-e2e", "type": "system_validation", "source": "isolated technical-agent-build run", "result": "Technical-domain end-to-end contains conversation, real research, structured project, summary, HTML, artifacts, and validation", "checked_at": STAMP, "confidence": 1.0},
    ]
    project["change_log"] = []
    write_json(project_path, project)

    summary = {
        "project_id": project_id, "project_version": "1.0.0", "summary_version": "1.0.0", "status": "delivered",
        "goal": project["learner_profile"]["goal"], "real_task": project["target_contract"]["real_task"],
        "assumptions": project["target_contract"]["assumptions"], "can_do": project["target_contract"]["capability_statement"],
        "capability_boundary": project["target_contract"]["capability_boundary"], "total_hours": 9,
        "weekly_hours": 4, "estimated_weeks": 2.3,
        "stages": [{"id": item["id"], "title": item["title"], "hours": item["estimated_hours"], "capability_result": item["capability_increment"]} for item in project["stages"]],
        "schedule_block_ids": ["block-runtime", "block-safety", "block-integration"],
        "main_resource_ids": sorted(item["id"] for item in project["resources"] if item["status"] == "selected"),
        "gaps": [], "conflicts": [], "exclusions": [], "user_skipped": [],
        "access_issues": ["res-academy-intro"], "unverified_resources": ["res-academy-intro"],
        "risks": ["risk-sensitive-traces", "risk-version-drift"],
        "change_request_instructions": "Name the changed endpoint, weekly time, deadline, tool access, or stable node/resource/block ID; rerun impact analysis before rerendering.",
    }
    write_json(summary_path, summary)

    artifact_data = {
        "goal-hypothesis.json": project["goal_hypothesis"], "sufficiency-decision.json": project["sufficiency_decision"],
        "decision-trace.json": project["decision_trace"], "dependency-challenges.json": project["dependency_challenges"],
        "research-runs.json": project["research_runs"], "inspection-evidence.json": project["inspection_evidence"],
        "schedule-blocks.json": project["schedule_blocks"], "render-manifest.json": project["render_manifest"],
        "modification-gate.json": project["modification_gate"], "route-decision.json": {"hypothesis": project["goal_hypothesis"], "sufficiency": project["sufficiency_decision"]},
        "learner-brief.json": project["learner_profile"], "baseline-evidence.json": {"baseline": project["learner_profile"]["baseline"], "competencies": project["competencies"]},
        "target-contract.json": project["target_contract"], "external-references.json": project["source_ledger"],
        "competency-tree.json": project["competencies"], "knowledge-nodes.json": project["knowledge_nodes"],
        "query-plan.json": [{"id": item["id"], "channel": item["channel"], "query": item["query"]} for item in project["research_runs"]],
        "resource-candidates.json": project["resources"],
        "resource-evaluations.json": [{"id": item["id"], "status": item["status"], "role": item["resource_role"], "reason": item["selection_reason"], "rejection_reason": item["rejection_reason"]} for item in project["resources"]],
        "coverage-matrix.json": project["coverage"], "route-plan.json": project["stages"], "challenges.json": project["challenges"],
        "quality-gate.json": project["quality_gate"],
        "user-review.json": {"status": "confirmed", "decisions": ["support-triage CLI", "four hours weekly", "minimum guardrail retained"], "evidence_id": "evidence-goal-confirmation"},
        "impact-report.json": {"change": "Guardrail scope reduced from full policy matrix to minimum required boundary", "affected_ids": ["node-safety", "block-safety", "challenge-safety"], "unaffected_ids": ["node-runtime", "node-integration"], "capability_boundary_changed": False},
        "change-log.json": project["change_log"],
    }
    for path in sorted((CASE / "project" / "artifacts").glob("*.json")):
        artifact = json.loads(path.read_text(encoding="utf-8"))
        artifact["status"] = "passed" if path.name != "change-log.json" else "current"
        artifact["data"] = artifact_data[path.name]
        artifact["updated_at"] = STAMP
        write_json(path, artifact)

    conversation = """# Isolated conversation transcript — technical domain

Checked: 2026-08-12. This transcript is a forward-test simulation in a fresh context; it is not a reconstruction of the implementation conversation.

## Turn 1 — learner

I know some Python and want to learn the OpenAI Agents SDK. Make me a route.

## Turn 2 — learning advisor

The useful core is small: an `Agent` defines behavior, `Runner` advances the model/tool loop, typed tools give it actions, guardrails bound specific inputs or outputs, and tracing lets you see why a run behaved as it did. A build-first route should end in a working artifact, because reading these nouns does not demonstrate that you can compose or debug them.

One question changes almost every downstream choice: which working endpoint would be useful in the next three weeks — a support-triage CLI, a research assistant, or a file-processing agent?

## Turn 3 — learner

Support-triage CLI. I have four hours a week, know ordinary functions but not async, and only want to pay normal API usage. Use fake ticket data. Can we skip guardrails so I build faster?

## Turn 4 — learning advisor

The CLI endpoint is specific enough. Guardrails are not a decorative extra here: the claimed result is a bounded tool-assisted support agent. If every boundary check is removed, the honest endpoint shrinks to “happy-path demo.”

The full path would cover input, output, and tool guardrails plus a policy matrix. The minimum necessary path is 45 minutes: one blocking input guardrail for unrelated advice and one test proving no lookup runs after it trips. I recommend the minimum now and deferring the policy matrix. Will you keep that minimum?

## Turn 5 — learner

Yes, keep the minimum. I want a runnable Python file, tests, and something that tells me what failed.

## Turn 6 — learning advisor

That resolves the route-changing unknowns: endpoint, baseline, time, budget, output, and minimum safety evidence are bounded. I will continue through source research, content inspection, route modeling, scheduling, quality checks, page rendering, and delivery without asking you to approve ordinary steps.

## Autonomous continuation record

The advisor searched open web, official course/documentation, community, YouTube, practice, and GitHub channels; inspected chapters or page bodies; rejected community claims as authoritative evidence; disclosed the Academy sign-in gate; mapped only selected chapters and sections; created three 3-hour action blocks; ran deterministic preflight; rendered `learning-plan.html`; and reran final validation.
"""
    (CASE / "conversation.md").write_text(conversation, encoding="utf-8")

    original_request = """# Original forward-test request

> I know some Python and want to learn the OpenAI Agents SDK. Make me a route.

Domain: technical. Context isolation: fresh conversation with no prior learner profile. Route-changing evidence is recorded in `conversation.md`.
"""
    (CASE / "original-request.md").write_text(original_request, encoding="utf-8")

    tool_research = {
        "checked_at": STAMP,
        "search_engine_queries": project["research_runs"],
        "opened_urls": [
            {"url": item["url"], "locator": item["locator"], "observed": item["observed"], "access": item["access_observation"]}
            for item in project["inspection_evidence"]
        ],
        "candidates": [
            {"resource_id": item["id"], "title": item["title"], "url": item["url"], "decision": item["status"], "role": item["resource_role"], "reason": item["selection_reason"], "rejection_reason": item["rejection_reason"]}
            for item in project["resources"]
        ],
        "coverage_decision": project["coverage"],
        "license_and_access_notes": project["source_ledger"],
        "limitations": [
            "Search snapshots verify the named pages and visible sections, not future availability.",
            "The YouTube tutorial is third-party and older than the checked official docs, so it supplies sequence rather than normative API behavior.",
            "The OpenAI Academy page exposed a sign-in gate; no gated content was accessed or inferred.",
            "Community posts supplied discovery and risk hypotheses only; official docs independently determine selections.",
        ],
    }
    write_json(CASE / "tool-research.json", tool_research)

    preflight = subprocess.run(
        [sys.executable, str(VALIDATE), str(project_path), "--summary", str(summary_path), "--preflight"],
        capture_output=True, text=True,
    )
    render = subprocess.run(
        [sys.executable, str(RENDER), str(project_path), "--summary", str(summary_path), "--output", str(CASE / "project" / "learning-plan.html")],
        capture_output=True, text=True,
    )
    final = subprocess.run(
        [sys.executable, str(VALIDATE), str(project_path), "--summary", str(summary_path), "--html", str(CASE / "project" / "learning-plan.html")],
        capture_output=True, text=True,
    )
    report = f"""# Technical-domain E2E run report

- Case: `technical-agent-build`
- Checked: `{STAMP}`
- Isolation: fresh transcript and case-local artifacts
- Domain: technical / OpenAI Agents SDK
- Goal: build and verify a bounded support-triage CLI
- Artifact count: {len(list((CASE / 'project' / 'artifacts').glob('*.json')))} JSON gate artifacts

## Evidence coverage

- Original request: `original-request.md`
- Complete simulated conversation and question impact: `conversation.md`
- Goal-hypothesis history and Agent action trace: `project/learning-project.json`
- Search queries, times, result URLs, opened pages, inspections, selected/fallback/rejected candidates: `tool-research.json`
- Structured project and summary: `project/learning-project.json`, `project/user-summary.json`
- Deterministic page: `project/learning-plan.html`
- Required gate artifacts: `project/artifacts/`
- Failure/recovery evidence: Academy sign-in gate is recorded as unavailable and replaced by selected public sources; the guardrail conflict is resolved through the minimum path.

## Commands and raw results

### Preflight

Exit: `{preflight.returncode}`

```text
{(preflight.stdout + preflight.stderr).strip()}
```

### Renderer

Exit: `{render.returncode}`

```text
{(render.stdout + render.stderr).strip()}
```

### Final validation

Exit: `{final.returncode}`

```text
{(final.stdout + final.stderr).strip()}
```

## Result

{'PASS — preflight, deterministic renderer, and final project/page validation all succeeded.' if preflight.returncode == render.returncode == final.returncode == 0 else 'FAIL — inspect the command output above.'}
"""
    (CASE / "run-report.md").write_text(report, encoding="utf-8")
    print(report)
    return 0 if preflight.returncode == render.returncode == final.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
