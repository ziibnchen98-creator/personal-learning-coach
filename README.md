# 私教 | Personal Learning Coach

[English](README.md) | [中文](README.zh-CN.md)

> A Codex Skill that turns a real-world goal into the smallest sufficient, evidence-based learning path you can understand, execute, verify, and update.

Most people do not fail because there are too few courses. They fail because the desired outcome is vague, the starting point is guessed, resources are selected by popularity, and “finished watching” is mistaken for “can do.”

**Personal Learning Coach (私教)** starts from first principles:

```text
real outcome → required tasks → competencies → knowledge and practice
→ observable mastery → reliable supporting resources
```

It does not begin with a syllabus. It begins with what you need to accomplish in the real world, then works backward to build only the learning route that outcome requires.

## Why it exists

A useful learning path must answer five questions:

1. What must the learner actually be able to do?
2. What can the learner already demonstrate, rather than merely recognize?
3. What is the minimum knowledge and practice needed to close the gap?
4. What observable work proves mastery?
5. When the goal or constraints change, what exactly needs to change with them?

Personal Learning Coach turns those questions into a persistent, testable `learning-project.json` instead of a one-off list of links.

The current Skill runs as an adaptive outer Agent loop rather than a fixed questionnaire. It forms a falsifiable goal hypothesis, asks only route-changing questions, continues autonomously when the evidence is sufficient, records why each action was selected, and can resume from a persisted checkpoint after a genuine decision fork or interruption.

## Easy to understand

Every core learning node explains:

- why it appears at this point in the route;
- what ability it builds;
- which resources support it and why they were selected;
- what real task to complete;
- what deliverable to produce;
- what “pass” means before starting;
- which mistakes are common and how to remediate them;
- what the learner unlocks after passing.

The route can therefore be rendered by a frontend without asking the frontend to reinterpret articles, infer prerequisites, or invent acceptance rules.

## Targeted to the learner

The Skill adapts the route using evidence and constraints that materially affect the result:

- the real task, context, and target level;
- work samples, short tests, or 5–20 minute micro-tasks;
- available time and deadline;
- budget, language, device, and tool constraints;
- prior evidence, exclusions, uncertainty, and risk;
- resource access, verification status, coverage, and usage rights.

Self-reported familiarity is never treated as mastery. When evidence is missing, the route keeps the uncertainty visible and preserves the dependent practice gates.

## From exposure to mastery

Where needed, practice progresses through:

```text
demonstration → guided attempt → fill the missing step → independent work
→ changed-context transfer → judgment of errors and boundaries
```

This makes “I understand it” testable through work, not course completion.

## When to use it

Use `$personal-learning-coach` for:

- a multi-skill learning goal;
- a career transition or role-readiness plan;
- a project-based curriculum;
- competency-gap diagnosis;
- a researched and verified resource route;
- mastery tasks and rubrics;
- a structured learning project that a frontend can render;
- a local update after time, language, budget, materials, evidence, or the goal changes.

Do not use it for a single fact, translation, calculation, one known resource, or one already-defined concept. For high-risk professional practice, it supports learning but does not replace credentials, supervision, authorization, or professional judgment.

## What it produces

- a stable competency and knowledge graph;
- researched resources with provenance and access state;
- staged tasks, deliverables, rubrics, remediation, and unlock rules;
- workload and coverage records;
- visible assumptions, gaps, conflicts, exclusions, and risks;
- versioned change history and dependency impact analysis;
- a schema-validated `learning-project.json` and user-facing summary.
- a deterministic `learning-plan.html` rendered only from the validated project and summary.

For complete projects, selected resources must resolve to saved research runs and substantive content inspections. Course, community, YouTube, open-web, practice, and GitHub channels are evaluated separately when applicable; failed searches and unavailable materials remain visible instead of being rewritten as successful research.

## Install

Install the Skill from this repository:

```bash
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo ziibnchen98-creator/personal-learning-coach \
  --path personal-learning-coach
```

Install the validator dependency:

```bash
python3 -m pip install -r ~/.codex/skills/personal-learning-coach/requirements.txt
```

Restart Codex after installation so the new Skill is discovered.

## Use

```text
$personal-learning-coach I want to become able to build and deploy a small web app independently.
```

```text
$personal-learning-coach Turn my real work goal into a four-week learning route. I have six hours per week and prefer Chinese materials.
```

```text
$personal-learning-coach Update my existing learning project: my weekly time dropped from eight hours to four.
```

The Skill first decides whether a full learning project is warranted. For a full project, it confirms the target contract, diagnoses the starting point with evidence, researches resources, builds the route and mastery gates, validates the final data, and preserves every subsequent change.

## Validation status

Verified on 2026-08-12 against the original and modification acceptance packs:

- 58 / 58 deterministic regression and negative tests passed;
- AC-01 through AC-30 passed, and AC-M01 through AC-M32 passed;
- all 27 modification hard blockers were absent;
- technical, creative, and non-technical isolated end-to-end projects passed final delivery validation;
- deterministic JSON, summary, HTML bytes, embedded manifest, research evidence, schedule, recovery, and impact-analysis gates passed;
- development and installed copies matched, and a fresh installed invocation completed a real researched project through `learning-plan.html`;
- a same-model blind comparison scored the previous response 31 / 50 and the modified response 48 / 50; the evaluator did not know which output came from which Skill version.

These results establish functional and structural readiness and show a positive result on the saved blind comparison. They do **not** claim that every learner will achieve mastery: actual mastery still requires the learner to complete the route's work and pass its observable evidence gates.

Run the included suite:

```bash
cd personal-learning-coach
python3 evals/run_all.py
```

## Repository structure

```text
personal-learning-coach/
├── SKILL.md
├── agents/
├── assets/
├── references/
├── scripts/
├── evals/
└── requirements.txt
```

## License

[MIT](LICENSE)
