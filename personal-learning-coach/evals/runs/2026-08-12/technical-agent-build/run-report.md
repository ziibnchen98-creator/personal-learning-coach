# Technical-domain E2E run report

- Case: `technical-agent-build`
- Checked: `2026-08-12T10:30:00Z`
- Isolation: fresh transcript and case-local artifacts
- Domain: technical / OpenAI Agents SDK
- Goal: build and verify a bounded support-triage CLI
- Artifact count: 26 JSON gate artifacts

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

Exit: `0`

```text
PASS (preflight): schema, Agent trace, research, inspection, schedule, gates, artifacts, summary, and deterministic page are consistent
```

### Renderer

Exit: `0`

```text
/Users/chenzibin/Desktop/Workbench/30_skills 技能/personal-learning-coach/evals/runs/2026-08-12/technical-agent-build/project/learning-plan.html
```

### Final validation

Exit: `0`

```text
PASS (final delivery): schema, Agent trace, research, inspection, schedule, gates, artifacts, summary, and deterministic page are consistent
```

## Result

PASS — preflight, deterministic renderer, and final project/page validation all succeeded.
