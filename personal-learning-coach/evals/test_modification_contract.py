#!/usr/bin/env python3
"""Static checks for the 04/05 Agent modification contract."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


class ModificationContractTests(unittest.TestCase):
    def test_required_modification_files_exist(self) -> None:
        for relative in (
            "references/github-borrowing-review.md",
            "scripts/render_learning_plan.py",
            "evals/modification-acceptance-cases.md",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_agent_loop_and_continuation_are_explicit(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for action in ("HYPOTHESIZE", "EXAMPLE", "RENDER", "DELIVER"):
            self.assertIn(f"`{action}`", text)
        self.assertIn("Continue in the same user turn", text)
        self.assertIn("simple concept", text)
        self.assertIn("user_skipped", text)

    def test_schema_requires_new_evidence_chain(self) -> None:
        schema = json.loads((ROOT / "assets/learning-project.schema.json").read_text(encoding="utf-8"))
        expected = {
            "goal_hypothesis", "route_changing_unknowns", "sufficiency_decision",
            "decision_trace", "dependency_challenges", "research_runs",
            "inspection_evidence", "schedule_blocks", "render_manifest",
            "modification_gate",
        }
        self.assertTrue(expected.issubset(set(schema["required"])))

    def test_new_hard_blockers_are_documented(self) -> None:
        gates = (ROOT / "references/quality-gates.md").read_text(encoding="utf-8")
        for number in range(1, 28):
            self.assertIn(f"MB-{number:02d}", gates)

    def test_modification_cases_are_cataloged_once(self) -> None:
        text = (ROOT / "evals/modification-acceptance-cases.md").read_text(encoding="utf-8")
        ids = re.findall(r"^## (AC-M\d{2})\b", text, re.MULTILINE)
        self.assertEqual(ids, [f"AC-M{number:02d}" for number in range(1, 33)])
        sections = re.split(r"^## AC-M\d{2}.*$", text, flags=re.MULTILINE)[1:]
        self.assertTrue(all("Prompt:" in section and "Pass evidence:" in section for section in sections))

    def test_github_review_records_rights_decisions(self) -> None:
        text = (ROOT / "references/github-borrowing-review.md").read_text(encoding="utf-8")
        self.assertIn("2026-08-12", text)
        self.assertGreaterEqual(text.count("https://github.com/"), 5)
        for term in ("License", "limitation", "decision", "No third-party code"):
            self.assertIn(term, text)

    def test_revision_impact_rechecks_the_complete_delivery_chain(self) -> None:
        project = {
            "knowledge_nodes": [
                {"id": "node-base", "prerequisite_ids": []},
                {"id": "node-use", "prerequisite_ids": ["node-base"]},
            ],
            "resources": [
                {"id": "res-main", "coverage_node_ids": ["node-base"]},
            ],
            "competencies": [],
            "challenges": [],
            "dependency_challenges": [
                {"id": "dependency-base", "node_ids": ["node-base"]},
            ],
            "stages": [
                {"id": "stage-main", "node_ids": ["node-base", "node-use"]},
            ],
            "schedule_blocks": [
                {
                    "id": "block-main",
                    "stage_id": "stage-main",
                    "node_ids": ["node-base"],
                    "resource_ranges": [{"resource_id": "res-main"}],
                    "fallback_resource_ids": [],
                },
            ],
        }
        required = {
            "dependency_challenges",
            "schedule_blocks",
            "user_summary",
            "render_manifest",
            "learning_plan_html",
            "modification_gate",
        }
        artifacts = {
            "artifacts/dependency-challenges.json",
            "artifacts/schedule-blocks.json",
            "user-summary.json",
            "artifacts/render-manifest.json",
            "learning-plan.html",
            "artifacts/quality-gate.json#modification_gate",
        }
        changed_ids = (
            "res-main",
            "constraint:time",
            "constraint:language",
            "constraint:budget",
            "constraint:device",
            "node-base",
        )

        with tempfile.TemporaryDirectory() as tmp:
            project_path = Path(tmp) / "learning-project.json"
            project_path.write_text(json.dumps(project), encoding="utf-8")
            for changed_id in changed_ids:
                result = subprocess.run(
                    [
                        sys.executable,
                        str(ROOT / "scripts/analyze_impact.py"),
                        str(project_path),
                        "--changed-id",
                        changed_id,
                    ],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, 0, f"{changed_id}: {result.stderr}")
                report = json.loads(result.stdout)
                self.assertTrue(required.issubset(report["required_rechecks"]), changed_id)
                self.assertTrue(artifacts.issubset(report["affected_artifacts"]), changed_id)
                self.assertIn("dependency-base", report["affected_dependency_challenge_ids"])
                self.assertIn("block-main", report["affected_schedule_block_ids"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
