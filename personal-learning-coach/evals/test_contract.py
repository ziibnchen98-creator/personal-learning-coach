#!/usr/bin/env python3
"""Static acceptance checks for Skill structure and AC coverage."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parent.parent


class SkillContractTests(unittest.TestCase):
    def test_skill_is_concise_and_has_only_trigger_fields(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 500)
        match = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
        self.assertIsNotNone(match)
        frontmatter = yaml.safe_load(match.group(1))
        self.assertEqual(set(frontmatter), {"name", "description"})
        self.assertNotIn("TODO", text)

    def test_required_resources_exist(self) -> None:
        paths = [
            "agents/openai.yaml", "assets/learning-project.schema.json",
            "references/workflow.md", "references/data-contract.md",
            "references/research-safety.md", "references/quality-gates.md",
            "references/github-borrowing-review.md",
            "scripts/create_project.py", "scripts/validate_project.py", "scripts/analyze_impact.py",
            "scripts/render_learning_plan.py", "evals/modification-acceptance-cases.md", "requirements.txt",
        ]
        for relative in paths:
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_interface_metadata_mentions_skill(self) -> None:
        data = yaml.safe_load((ROOT / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIn("$personal-learning-coach", data["interface"]["default_prompt"])
        self.assertGreaterEqual(len(data["interface"]["short_description"]), 25)
        self.assertLessEqual(len(data["interface"]["short_description"]), 64)

    def test_all_nodes_and_blockers_are_documented(self) -> None:
        workflow = (ROOT / "references/workflow.md").read_text(encoding="utf-8")
        gates = (ROOT / "references/quality-gates.md").read_text(encoding="utf-8")
        for number in range(16):
            self.assertIn(f"N{number:02d}", workflow)
        for number in range(1, 19):
            self.assertIn(f"B-{number:02d}", gates)
        for number in range(1, 28):
            self.assertIn(f"MB-{number:02d}", gates)

    def test_unsupported_self_rating_has_an_evidence_route(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("always offer one concrete 5-20 minute micro-task or work-sample route", skill)
        self.assertIn("state that optional route without asking again", skill)

    def test_all_acceptance_cases_are_cataloged_once(self) -> None:
        catalog = (ROOT / "evals/acceptance-cases.md").read_text(encoding="utf-8")
        ids = re.findall(r"^## (AC-\d{2})\b", catalog, re.MULTILINE)
        self.assertEqual(ids, [f"AC-{number:02d}" for number in range(1, 31)])
        sections = re.split(r"^## AC-\d{2}.*$", catalog, flags=re.MULTILINE)[1:]
        self.assertTrue(all("Prompt:" in section and "Pass evidence:" in section for section in sections))

    def test_all_modification_acceptance_cases_are_cataloged_once(self) -> None:
        catalog = (ROOT / "evals/modification-acceptance-cases.md").read_text(encoding="utf-8")
        ids = re.findall(r"^## (AC-M\d{2})\b", catalog, re.MULTILINE)
        self.assertEqual(ids, [f"AC-M{number:02d}" for number in range(1, 33)])
        sections = re.split(r"^## AC-M\d{2}.*$", catalog, flags=re.MULTILINE)[1:]
        self.assertTrue(all("Prompt:" in section and "Pass evidence:" in section for section in sections))

    def test_all_acceptance_results_point_to_saved_runs(self) -> None:
        results = json.loads((ROOT / "evals/acceptance-results.json").read_text(encoding="utf-8"))
        self.assertEqual(results["status"], "PASS")
        self.assertEqual([item["id"] for item in results["cases"]], [f"AC-{number:02d}" for number in range(1, 31)])
        self.assertTrue(all(item["status"] == "PASS" for item in results["cases"]))
        for item in results["cases"]:
            self.assertTrue((ROOT / "evals" / item["run_file"]).is_file(), item)

    def test_schema_has_all_required_top_level_objects(self) -> None:
        schema = json.loads((ROOT / "assets/learning-project.schema.json").read_text(encoding="utf-8"))
        required = {
            "project_meta", "learner_profile", "target_contract", "competencies",
            "knowledge_nodes", "resources", "coverage", "stages", "challenges",
            "risks", "change_log", "presentation_hints",
            "goal_hypothesis", "route_changing_unknowns", "sufficiency_decision",
            "decision_trace", "dependency_challenges", "research_runs",
            "inspection_evidence", "schedule_blocks", "render_manifest", "modification_gate",
        }
        self.assertTrue(required.issubset(set(schema["required"])))

    def test_renderer_is_local_and_deterministic(self) -> None:
        renderer = (ROOT / "scripts/render_learning_plan.py").read_text(encoding="utf-8")
        self.assertIn("def render_document", renderer)
        self.assertIn("def build_manifest", renderer)
        self.assertIn('id="learning-plan-manifest"', renderer)
        for forbidden in ("import requests", "import urllib", "import openai", "subprocess.run"):
            self.assertNotIn(forbidden, renderer)

    def test_agent_research_schedule_and_page_contracts_are_explicit(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        workflow = (ROOT / "references/workflow.md").read_text(encoding="utf-8")
        research = (ROOT / "references/research-safety.md").read_text(encoding="utf-8")
        contract = (ROOT / "references/data-contract.md").read_text(encoding="utf-8")
        combined = "\n".join((skill, workflow, research, contract))
        for term in (
            "goal_hypothesis", "sufficiency_decision", "decision_trace", "user_skipped",
            "research_runs", "inspection_evidence", "resource_role", "schedule_blocks",
            "render_manifest", "learning-plan.html",
        ):
            self.assertIn(term, combined)


if __name__ == "__main__":
    unittest.main(verbosity=2)
