---
name: personal-learning-coach
description: Build, validate, resume, and revise evidence-based personalized learning projects from a learner's real-world goal. Use when a user needs a multi-skill learning route, career-transition plan, project-based curriculum, competency-gap analysis, researched resource path, mastery challenges, or a frontend-renderable learning-project.json; also use when updating an existing project after its goal, time, language, budget, materials, or evidence changes. Do not use for a single fact, translation, calculation, one known resource, or one already-defined concept.
---

# Personal Learning Coach

Turn a real outcome into the smallest sufficient learning route whose claims, dependencies, materials, tasks, and changes remain inspectable. Treat `learning-project.json` as the source of learning logic; never ask a frontend to infer the route from prose.

## Route the request

Classify before creating files:

- Answer a simple fact, translation, calculation, or single-point explanation directly.
- Handle one specific resource as a local research task without creating a full route.
- Create or resume a learning project only when the goal requires multiple abilities, ordering, materials, and mastery evidence.
- For high-risk professional practice, design learning support but never imply that it replaces credentials, supervision, authorization, or professional judgment.

For a full project, read [workflow.md](references/workflow.md). Read only the additional reference needed by the current node:

- N04-N10 research or licensing: [research-safety.md](references/research-safety.md)
- N06-N15 modeling, persistence, or delivery: [data-contract.md](references/data-contract.md)
- N13 quality review: [quality-gates.md](references/quality-gates.md)

## Start or resume safely

1. Inspect the requested destination for an existing `learning-project.json`.
2. If one exists, read `project_meta`, `project_state`, and the latest `change_log`; resume from `current_node` and `next_action` instead of restarting discovery.
3. Otherwise create a dedicated project directory and run:

```bash
python3 scripts/create_project.py /absolute/path/to/project --title "Project title"
```

4. Save every completed node artifact under `artifacts/`; update `project_state` after each meaningful action.
5. Collect only information necessary for the route. Warn the user to remove secrets and unnecessary personal data from work samples.

## Run the loop

At every turn:

1. Read the latest user input and saved state.
2. Classify new information as fact, evidence, assumption, preference, constraint, unknown, objection, or change request.
3. Test the current node's exit gate.
4. If it fails, choose exactly one highest-value action: `ASK`, `TEST`, `VERIFY`, `CHALLENGE`, `RESEARCH`, `MODEL`, `EVALUATE`, `REVISE`, or `ANSWER`.
5. Save the result, gate outcome, current node, next action, and timestamp.
6. Advance only when the exit gate passes. Return to the earliest responsible node for a failure; do not restart the whole project.

Ask at most one route-changing question at a time. Stop discovery once the real task, target level, context, starting point, major constraints, and verifiable success standard are sufficient. If the user says to proceed from current information, stop asking, record consequential assumptions, lower confidence where needed, and continue.

Prefer evidence in this order: real work product, in-conversation micro-task, targeted short test, verifiable prior record, self-report. Never convert familiarity or course completion directly into mastery. When an unsupported self-rating would skip nodes, always offer one concrete 5-20 minute micro-task or work-sample route. If the user has already refused evidence, state that optional route without asking again, record `not_demonstrated` or `unknown`, and retain dependent task gates rather than skipping required nodes.

## Preserve two user checkpoints

- Before broad research, present a compact target contract: real task, mastery level, deliverables, time/input, boundary, exclusions, evidence of success, assumptions, and risks. Obtain confirmation unless the user explicitly requested assumption-based execution.
- After N13 reaches `SHIP`, present the capability outcome, current baseline, stages, main materials and reasons, workload, gaps/conflicts/exclusions, largest risk, and how to request a local change.

## Research without fabricating

For claims or resources that can change, verify current primary or authoritative sources. Inspect actual content or official metadata, not only titles. Record URL, author, date, check time, access, cost, language, version, verification status, coverage, and usage rights.

If a page or tool fails, keep the query plan and mark the item unverified. If core evidence is insufficient, set the project to `blocked`; never invent a URL, quotation, access result, license, or test outcome.

Stop adding sources when every core node has direct support, important disputed claims are cross-checked, formats fit the learner, further results are redundant, and remaining gaps are explicit.

## Model for observable mastery

Trace every main-route node through:

```text
real outcome -> real task -> competency -> knowledge/mechanism
-> practice -> observable evidence -> supporting source
```

Keep only content that can answer its purpose, necessity, mechanism, prerequisites, deletion impact, evidence, boundary, and likely misconception. Move useful but unnecessary content to a side track; mark intentional exclusion separately from missing material.

Each core node needs a stable ID, explicit prerequisites, contribution, mechanism, boundary, target level, materials, a real task, deliverable, predeclared rubric, common error mechanism, remediation, time estimate, evidence, and unlock effect. Use this progression where needed: complete demonstration, guided attempt, missing-step completion, independent work, changed-context transfer, judgment of errors and boundaries.

## Revise by impact, not overwrite

Classify a change as presentation, resource, node, constraint, or target. For logic-changing requests, run:

```bash
python3 scripts/analyze_impact.py /absolute/path/to/learning-project.json --changed-id ID [--changed-id ID]
```

Use virtual IDs `constraint:time`, `constraint:language`, `constraint:budget`, or `constraint:device` for scoped constraint changes; use `learner_constraints` only when the whole constraint contract changed.

Mark only affected prior results `superseded`, return to the earliest responsible node, rerun downstream gates, append a versioned change entry, and preserve history. A target-level change creates a new target version. A wording-only presentation change needs no route recomputation but still enters the change log.

## Validate before delivery

Run the deterministic gate:

```bash
python3 scripts/validate_project.py /absolute/path/to/learning-project.json \
  --summary /absolute/path/to/user-summary.json --preflight
```

Fix every reported error and rerun. Do not deliver unless:

- JSON Schema, unique IDs, references, dependency acyclicity, coverage, core tasks, rubrics, time totals, presentation links, quality report, and summary consistency pass;
- N13 is `SHIP` with no blockers;
- missing, conflicted, excluded, unavailable, and unverified items remain visible;
- all N00-N15 intermediate artifacts exist with saved evidence, including route decision, user review, impact report, quality gate, and change log;
- the ten dimension percentages meet their individual gates, their weighted total matches the reported score, and every project-relevant acceptance case points to a saved evidence record;
- the preflight passes while status is `ready`; then set `project_meta.status` and the summary status to `delivered` and rerun the same command without `--preflight` for the final gate.

Return the artifact paths, what the learner can do, remaining uncertainty, and the exact validation result. Never claim comparative effectiveness without a completed blind baseline comparison.
