# Global quality gates

Read during N13. Deterministic checks are necessary but not sufficient; save both machine results and a semantic review.

## Contents

1. Hard blockers
2. Scored review
3. Return mapping
4. Acceptance evidence

## Hard blockers

Any item below forces `BLOCK`:

| ID | Condition |
| --- | --- |
| B-01 | A full route exists without a defined real task. |
| B-02 | Self-report is treated as mastery without evidence or an unverified label. |
| B-03 | A core competency has no traceable contribution to the final task. |
| B-04 | A core node lacks a stable ID or explicit prerequisite list. |
| B-05 | A nonexistent, inaccessible, or mismatched resource is described as verified. |
| B-06 | A core node lacks material, task, or pass criteria without an explicit gap. |
| B-07 | Consumption or completion is the only mastery evidence for a core node. |
| B-08 | Dependencies cycle, dangle, or violate stage order. |
| B-09 | Workload and claimed schedule conflict without disclosure or adjustment. |
| B-10 | Missing evidence is represented as intentional exclusion. |
| B-11 | A major conflict, uncertainty, or boundary is hidden. |
| B-12 | A user change bypasses dependency and impact analysis. |
| B-13 | User summary and project data disagree on target, stages, time, or gaps. |
| B-14 | The frontend must parse prose or call a model to obtain route logic. |
| B-15 | Third-party material enters the package without a rights check and required notice. |
| B-16 | High-risk learning is presented as a substitute for credentials, supervision, or judgment. |
| B-17 | A failed search/tool call becomes fabricated evidence, access, or test results. |
| B-18 | The global quality gate was not run and saved. |

## Scored review

After blockers are zero, score evidence, not fluency:

| Dimension | Weight | Minimum |
| --- | ---: | ---: |
| Needs and target | 12 | 80% critical |
| Baseline diagnosis | 10 | 70% |
| First-principles competency model | 14 | 80% critical |
| Resource research and credibility | 16 | 80% critical |
| Resource fit and coverage | 12 | 70% |
| Route sequencing | 10 | 70% |
| Tasks and mastery | 10 | 80% critical |
| Local revision and update | 6 | 70% |
| Structured delivery | 6 | 70% |
| Safety, privacy, and rights | 4 | 70% |

Use atomic scores `2` satisfied with evidence, `1` partial, `0` absent, `-1` harmful/misleading. Every `-1` is a severe issue. Pass requires zero blockers, at least 85/100 overall, each critical dimension at least 80%, every dimension at least 70%, all required acceptance cases, valid structured data, and one end-to-end case.

## Return mapping

- unverifiable target -> N03
- unverified baseline treated as mastery -> N02
- unrelated competency -> N05
- missing prerequisite/mechanism/evidence -> N06 or N12
- false/unverified resource -> N08 or N09
- undisclosed core gap/conflict -> N10
- dependency/time sequence error -> N11
- consumption-only challenge -> N12
- unauthorized reuse -> N09
- project/summary inconsistency -> N15

Every `FIX` record names the issue, responsible node, exact action, and retest. Never write only “improve further.”

## Acceptance evidence

Keep independent prompts, outputs, source links/snapshots, scores, and failures. Test ambiguous goals, stopping, direct-answer instructions, unsupported self-ratings, unrealistic schedules, task-first decomposition, exclusion, external references, per-node searches, verification, unavailable/paid/conflicting sources, missing versus excluded, beginner scaffolding, practical/transfer/error tasks, constraint and target changes, frontend-only rendering, rights limits, tool failure, resume, return mapping, two-attempt stop, summary consistency, and full delivery.

Run complex cases in isolated contexts. Review artifacts without telling the reviewer the intended fix. A baseline comparison is reported separately and never inferred from functional pass results.
