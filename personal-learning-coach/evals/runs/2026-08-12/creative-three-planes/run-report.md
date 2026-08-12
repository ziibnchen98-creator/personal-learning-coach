# Run report — creative domain / three planes without full five tones

Date: 2026-08-12  
Isolation directory: `evals/runs/2026-08-12/creative-three-planes/`  
Outcome: **PASS**

## Prompt and route outcome

Original prompt: “我画头像只想学三大面，不想学五大调。不要给我一套很长的素描基础课，直接按这个目标做学习计划。”

The Agent first explained the relationship, then asked one route-changing use-context question. It challenged the exclusion with both the full path and the minimum necessary path. After the learner insisted, the run:

- preserved `node-five-tones` as `user_skipped` rather than silently deleting it;
- reduced the capability boundary, tasks, and pass conditions;
- retained binary light/shadow only as the minimum plane-orientation diagnostic;
- continued through research, inspection, selection, coverage, scheduling, QA, rendering, and delivery without asking for a “continue” confirmation.

## Saved evidence

- Whole interaction: `conversation.md`
- Exact queries, URLs, content inspection, selection, fallback, and rejection: `tool-research.md`
- Structured source of truth: `learning-project.json`
- User-facing compact contract: `user-summary.json`
- Deterministic delivery: `learning-plan.html`
- Persistent node and Agent state: 26 JSON files in `artifacts/`
- Reproducible fixture builder: `build_fixture.py`

Counts checked:

- research runs: 6 (open web, official course, community, YouTube, practice, GitHub not-applicable with reason)
- content inspections: 6
- old acceptance cases recorded: 30/30 passed
- modification acceptance cases recorded: 32/32 passed
- schedule: 2 blocks, 6.0 total hours, 3.0 hours/week, 2.0 weeks
- explicit user-skipped nodes: `node-five-tones`
- gate scores: original quality 95/100; modification quality 95/100; hard blockers 0

## Validation commands and captured result

Preflight:

```text
python3 scripts/validate_project.py \
  evals/runs/2026-08-12/creative-three-planes/learning-project.json \
  --summary evals/runs/2026-08-12/creative-three-planes/user-summary.json \
  --preflight

PASS (preflight): schema, Agent trace, research, inspection, schedule, gates, artifacts, summary, and deterministic page are consistent
```

Renderer:

```text
python3 scripts/render_learning_plan.py \
  evals/runs/2026-08-12/creative-three-planes/learning-project.json \
  --summary evals/runs/2026-08-12/creative-three-planes/user-summary.json \
  --output evals/runs/2026-08-12/creative-three-planes/learning-plan.html
```

Final delivery check:

```text
python3 scripts/validate_project.py \
  evals/runs/2026-08-12/creative-three-planes/learning-project.json \
  --summary evals/runs/2026-08-12/creative-three-planes/user-summary.json \
  --html evals/runs/2026-08-12/creative-three-planes/learning-plan.html

PASS (final delivery): schema, Agent trace, research, inspection, schedule, gates, artifacts, summary, and deterministic page are consistent
```

## Deterministic output evidence

SHA-256 at final validation:

```text
7d9d830a08056f199ed0f44a2d7c65bf27d5b1cb10d153466520835cc6ea3299  learning-project.json
fce84a85f5bf0cea94d6429603696f4f1b2686b9597cdc3b30542c3bf9ee9f0a  user-summary.json
08864ffc7def29ae03c8fe92b16e093cb8972cd1085c0e1d22a118b60784dfab  learning-plan.html
```

The final validator regenerates the HTML in memory and compares bytes, then parses the embedded manifest and compares project version, stage IDs, resource IDs, schedule block IDs, workload, and disclosures against the JSON and summary. This run passed both checks.

## Honest limitations and recovery

- YouTube playback/subtitle availability was not independently guaranteed; it is recorded as `unknown`. The public Proko lesson page is the primary text-bearing path and RapidFireArt is the fallback.
- Community advice was used for discovery only, not as the sole selection basis.
- No learner work sample was supplied; baseline remains `not_demonstrated`. The next action is the bounded Week 1 work sample rather than another self-rating question.
- Skipping five-tone organization is accepted but prevents any claim of complete tonal rendering. The page exposes this limitation and the recovery path is to locally restore `node-five-tones`, then rerun impact analysis, research/schedule checks, summary, render, and final validation.

