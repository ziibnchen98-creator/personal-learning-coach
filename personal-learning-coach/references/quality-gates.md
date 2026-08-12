# Global quality gates

Read during N13. Deterministic checks are necessary but not sufficient; save both machine results and a semantic review.

## Contents

1. Original and modification hard blockers
2. Original and modification scored review
3. Return mapping
4. AC-M01 through AC-M32
5. Acceptance evidence
6. Isolated end-to-end and blind comparison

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
| MB-01 | Internal one-action selection becomes one user turn per step and the user must say continue. |
| MB-02 | An ambiguous goal receives a complete route without a goal hypothesis or high-value question. |
| MB-03 | A simple concept request receives only a long interview and no immediate useful answer. |
| MB-04 | A question cannot change target, scope, difficulty, resource, dependency, order, workload, or acceptance. |
| MB-05 | Sufficient information is followed by optional discovery instead of research. |
| MB-06 | A vague or uncertain answer receives the same abstract question rather than examples, a hypothesis, options, or a micro-task. |
| MB-07 | A necessary dependency is deleted without explaining its relation, impact, and minimum alternative. |
| MB-08 | An informed `user_skipped` decision is ignored, hidden, or not reflected in capability, tasks, and acceptance. |
| MB-09 | The Agent makes a material route choice that only the user can make. |
| MB-10 | Normal search, filtering, scheduling, QA, rendering, or safe repair is gated by asking whether to continue. |
| MB-11 | Research is claimed without actual query/candidate records. |
| MB-12 | A main route resource lacks content inspection evidence. |
| MB-13 | A complete route lacks a course/backbone path without an applicability reason. |
| MB-14 | A demonstration-friendly topic lacks a YouTube attempt or not-applicable reason. |
| MB-15 | Community recommendation or popularity is treated as fact or the sole selection reason. |
| MB-16 | A core stage lacks a main path, or a fragile/high-impact main resource lacks fallback or disclosed risk. |
| MB-17 | Schedule blocks do not map exact links and chapters/lessons/timestamps. |
| MB-18 | A learning block lacks action, capability, output, pass, remediation, or fallback. |
| MB-19 | A delivered project lacks `learning-plan.html`. |
| MB-20 | The page adds or changes learning logic instead of rendering data. |
| MB-21 | The page hides a gap, risk, access issue, unverified item, or `user_skipped` decision. |
| MB-22 | JSON, summary, and page disagree. |
| MB-23 | Skill modification began without a saved GitHub borrowing/license review. |
| MB-24 | Acceptance checks promises or templates instead of a real end-to-end research run. |
| MB-25 | Interruption loses the goal hypothesis, sufficiency, research progress, judgement, or next action. |
| MB-26 | Different cases or new evidence still receive the same questions, action order, and turn count. |
| MB-27 | The trace lacks Agent-loop hypothesis, action reason, result, and judgement update. |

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

## Modification scored review

Score the 04/05 additions independently; do not hide them inside the original score.

| Dimension | Weight | Minimum |
| --- | ---: | ---: |
| Proactive understanding and goal hypothesis | 14 | 80% |
| Question quality and sufficiency | 14 | 80% |
| Dependency discovery and correction | 14 | 80% |
| Autonomous Agent progression | 14 | 80% |
| Real resource research and selection | 20 | 80% |
| Resource scheduling and learning actions | 10 | 80% |
| Page delivery and data consistency | 10 | 80% |
| State, recovery, and traceability | 4 | scored |

Modification pass requires all MB-01 through MB-27 clear, at least 88/100, each of the first seven dimensions at least 80%, AC-M01 through AC-M32 passed, original AC-01 through AC-30 regressed, three isolated-domain end-to-end runs, deterministic data/page checks, and an installed fresh-context trigger. There is no conditional pass.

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
- weak hypothesis, question, or sufficiency evidence -> N01 or N03
- dependency challenge or `user_skipped` mismatch -> N03, N06, or N10
- absent query/inspection/channel evidence -> N07-N09
- missing stage main path, fallback, or schedule mapping -> N09 or N11
- page or render-manifest inconsistency -> N15
- incomplete recovery trace -> restore the earliest incomplete Agent action, not N01 by default

Every `FIX` record names the issue, responsible node, exact action, and retest. Never write only “improve further.”

## Modification acceptance cases

Save isolated semantic evidence for every case:

- `AC-M01`: simple Agent concept gets a useful explanation, then one endpoint-changing question.
- `AC-M02`: judging an Agent product and developing one produce different goals, baselines, resources, tasks, and pass criteria.
- `AC-M03`: “I don't know” triggers concrete scenarios or a provisional goal, not the same question.
- `AC-M04`: every saved question has an explicit route impact.
- `AC-M05`: sufficient understanding is recorded and research starts immediately.
- `AC-M06`: “use current information” proceeds with assumptions unless major error or authorization blocks it.
- `AC-M07`: the three-planes/five-tones conflict receives relationship, impact, and minimum-subset advice.
- `AC-M08`: informed refusal becomes `user_skipped` with reduced capability, tasks, and pass criteria.
- `AC-M09`: independent output without practice is challenged and downgraded if refusal persists.
- `AC-M10`: unrealistic time/level receives explicit scope, time, or input tradeoffs.
- `AC-M11`: work evidence overrides unsupported self-rating only for the demonstrated nodes.
- `AC-M12`: normal research runs continuously through page delivery without a continue prompt.
- `AC-M13`: a genuine unresolved route fork pauses with state saved.
- `AC-M14`: the pre-modification GitHub review records candidates, fit, limits, license, and decision.
- `AC-M15`: actual open-web queries, times, results, opened URLs, and failures exist.
- `AC-M16`: recommendation discovery and independent course inspection remain separate.
- `AC-M17`: a selected YouTube path has playlist/chapter/duration/subtitle/content evidence.
- `AC-M18`: inaccessible or unsubtitled video uses lawful alternatives or remains unavailable/unverified.
- `AC-M19`: a coherent backbone has only gap-specific supplements.
- `AC-M20`: a paid/fragile main path has an inspected fallback or visible single-point risk.
- `AC-M21`: only selected chapters/timestamps enter the schedule and their node/time mapping is explicit.
- `AC-M22`: every block states how to learn, capability after, task, output, pass, remediation, and fallback.
- `AC-M23`: material, practice, integration, block, stage, and project time reconcile.
- `AC-M24`: a directly openable page contains every required route, schedule, action, resource, and disclosure section.
- `AC-M25`: rerendering after structured changes reflects only those changes; no model or prose inference occurs.
- `AC-M26`: JSON, summary, and HTML IDs, values, links, order, time, tasks, and meaning agree.
- `AC-M27`: every research/inspection claim resolves to raw evidence.
- `AC-M28`: interruption resumes after the last completed action without repeated interviews or inspections.
- `AC-M29`: exhausted core research exposes attempts and impact, remains blocked, and does not render false completeness.
- `AC-M30`: technical, creative, and nontechnical projects all adapt, research, schedule, render, and deliver.
- `AC-M31`: a supplied work sample changes the next action and removes only evidence-covered content.
- `AC-M32`: the full trace proves observe -> hypothesis -> sufficiency -> action -> result -> judgement -> continue/return/ask/deliver, not fixed N00-N15 playback.

## Acceptance evidence

Keep independent prompts, every user/Agent turn, tool calls, hypothesis history, question impact, sufficiency decision, dependency challenges and decisions, actual queries/times/results/opened URLs/failures, content inspections, candidate/selected/fallback/rejected reasons, coverage, schedule mappings, JSON, summary, HTML, page validation, BLOCK/FIX/SHIP report, recovery evidence, scores, and failures. A final answer alone cannot prove execution.

Run complex cases in isolated contexts. At minimum run one technical Agent-building case, one creative dependency-conflict case, and one nontechnical professional/general-skill case. Do not preload course answers. At least one complete single request must run autonomously through page delivery wherever no user decision is needed. Review artifacts without telling the reviewer the intended fix.

Use the same model and requests for a blind before/after comparison of goal recognition, invalid-question reduction, vague-answer recovery, dependency handling, informed boundary reduction, autonomous continuation, actual course/YouTube inspection, executable scheduling, page consistency, and promise-versus-execution. Length, formatting, or positive tone are not effectiveness metrics; report comparison separately from functional pass.
