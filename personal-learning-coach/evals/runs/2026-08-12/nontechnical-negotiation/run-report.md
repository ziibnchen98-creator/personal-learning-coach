# Nontechnical E2E run report

Run: `nontechnical-negotiation`  
Date: 2026-08-12  
Domain: workplace negotiation / difficult conversation  
Isolation: fresh prompt and artifact directory; no technical-Agent or creative-design prompt reuse

## Outcome

**PASS.** The case completed the Agent loop from immediate explanation and one route-changing question through bounded baseline, dependency challenge, real research, content inspection, resource selection, schedule mapping, deterministic page rendering, and delivery.

- Hard blockers MB-01–MB-27: **0**
- Modification gate: **SHIP, 94/100**
- Original quality gate: **SHIP, 94/100**
- Preflight validation: **PASS**
- Deterministic HTML final validation: **PASS**
- Required artifacts: **26/26 present**

## Deliverables

- `conversation.md`: original request, full interaction, goal clarification, work-sample handling, dependency challenge, and delivery.
- `tool-research-log.md`: queries, times, channels, URLs, content observations, failures, selections, fallback, and rejection.
- `learning-project.json`: source of truth with hypothesis, route-changing unknowns, sufficiency, decision trace, dependency decision, research, inspection, coverage, schedule, gates, and recovery state.
- `user-summary.json`: user-facing structured summary consistent with the project.
- `learning-plan.html`: deterministic renderer output with stages, exact ranges, actions, outputs, pass criteria, remediation, access issues, and risks.
- `artifacts/`: 26 passed artifacts; all mirror-controlled artifacts exactly match project fields.

## Agent-behavior evidence

1. Immediate value before inquiry: A1 explains the mechanism in plain language before asking one question.
2. Route-changing question: whether the meeting also covers compensation/title changes target, resource scope, and acceptance.
3. Vague/missing baseline: the optional ten-minute sample is offered once; after refusal, status remains `not_demonstrated` and the route uses examples and practice.
4. Dependency challenge: a strong script is linked to facts, interests, minimum ask, BATNA/follow-up, and objection branches; full and minimum paths are distinguished.
5. User decision respected: `accepted_minimum` retains a 20-minute preparation dependency without forcing the full unit.
6. Continuous action: normal research, inspection, comparison, schedule construction, QA, render, and delivery occur without another “continue?” checkpoint.
7. Evidence-responsive next action: lack of a work sample changes the next action from testing to a safe novice route; platform access evidence adds a fallback.

## Research and selection evidence

- Open web, official course, community, YouTube, practice, and GitHub-applicability decisions are saved with timestamps.
- Main course inspection goes beyond title/metadata: public outline, sequence, video-format information, language/subtitle information, practice framing, and access constraints are recorded.
- The YouTube attempt failed to yield a stable official page; it is not represented as verified. A Michigan-hosted transcripted short is used as a legal accessible fallback.
- Reddit is discovery-only and rejected as selection evidence.
- The backbone is supported by a focused preparation supplement, a university practice scaffold, and an access fallback.
- Third-party content is linked and originally summarized; no course, article, transcript, or exercise text enters the package.

## Schedule audit

| Block | Materials | Practice | Integration | Total |
|---|---:|---:|---:|---:|
| `block-preparation` | 1.5 h | 1.0 h | 0.5 h | 3.0 h |
| `block-conversation` | 1.5 h | 1.25 h | 0.25 h | 3.0 h |
| `block-followthrough` | 1.0 h | 0.75 h | 0.25 h | 2.0 h |
| **Total** | **4.0 h** | **3.0 h** | **1.0 h** | **8.0 h** |

At four hours per week, the summary estimate is 2.0 weeks. Every block identifies stage, nodes, direct URLs, exact lesson/range locator, selection reason, learning method, capability result, task, output, pass criteria, remediation, and fallback.

## Page and data consistency

The renderer uses only `learning-project.json` and `user-summary.json`. Final validation compares the HTML bytes with a fresh deterministic render and checks the embedded manifest against project/summary IDs, versions, status, stages, resources, schedule blocks, disclosures, and hours.

Visible disclosures include:

- Coursera/edX login and availability risk for the backbone.
- The public Michigan transcript and PON checklist fallback.
- Self-role-play fidelity risk.
- The safety boundary for undisclosed HR, legal, retaliation, or safety facts.
- Explicit exclusion of compensation, promotion, and unauthorized real-meeting recording.

## Validation commands and captured results

```text
python3 personal-learning-coach/scripts/validate_project.py \
  personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/learning-project.json \
  --summary personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/user-summary.json \
  --preflight

PASS (preflight): schema, Agent trace, research, inspection, schedule, gates, artifacts, summary, and deterministic page are consistent
```

```text
python3 personal-learning-coach/scripts/render_learning_plan.py \
  personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/learning-project.json \
  --summary personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/user-summary.json \
  --output personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/learning-plan.html

/Users/chenzibin/Desktop/Workbench/30_skills 技能/personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/learning-plan.html
```

```text
python3 personal-learning-coach/scripts/validate_project.py \
  personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/learning-project.json \
  --summary personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/user-summary.json \
  --html personal-learning-coach/evals/runs/2026-08-12/nontechnical-negotiation/learning-plan.html

PASS (final delivery): schema, Agent trace, research, inspection, schedule, gates, artifacts, summary, and deterministic page are consistent
```

## AC-M evidence scope

The project records AC-M01–AC-M32 exactly once because the validator requires the complete modification gate. This isolated case directly exercises active understanding, question value and sufficiency, dependency correction, autonomy, research/inspection, schedule action completeness, deterministic page consistency, and state traceability. Cross-domain behavior, Skill-modification GitHub review, before/after comparison, and fresh installed invocation remain suite-level evidence and are not falsely attributed to this one nontechnical conversation.

## Failure and recovery record

- Failure: official YouTube search did not return a stable, directly inspectable result.
- Recovery: save the failed run, do not claim verification, and use a University of Michigan-hosted video page with visible transcript as the fallback.
- Access risk: the full backbone may require enrollment.
- Recovery: schedule exact conceptual ranges and provide public Michigan/PON fallback sources; disclose the issue in summary and HTML.
- No core evidence was fabricated and no hidden blocker remains.

