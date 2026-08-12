# Execution workflow

Use this reference for full projects. Save a node artifact and gate result before advancing.

## Contents

1. Shared turn loop
2. N00-N03 discovery and target
3. N04-N10 evidence and modeling
4. N11-N15 route, quality, revision, delivery
5. Recovery and stop rules

## Shared turn loop

Observe input/state -> revise goal hypothesis -> assess evidence, unknowns, conflicts, and dependencies -> decide sufficiency -> choose the highest-value action -> execute and inspect result -> judge movement toward the real goal -> continue, return locally, ask for one necessary decision, or deliver.

Allowed actions are `ANSWER`, `ASK`, `HYPOTHESIZE`, `EXAMPLE`, `TEST`, `CHALLENGE`, `VERIFY`, `RESEARCH`, `MODEL`, `EVALUATE`, `REVISE`, `RENDER`, and `DELIVER`. Save `goal_hypothesis`, `route_changing_unknowns`, `sufficiency_decision`, and a `decision_trace` entry containing observation, chosen action, reason, result, judgement update, and next action. Never execute every action merely to display process.

Do not use node order as a conversation script. A simple concept gets a useful answer before one route-changing question. A vague answer gets examples, options, a provisional hypothesis, or a micro-task rather than the same question again. Once sufficient, continue through modeling -> search -> inspection -> selection -> coverage -> scheduling -> quality repair -> rendering -> delivery without asking “continue?”. Pause only for a route-changing choice the Agent cannot infer, irreplaceable private input, payment/publication/privacy/high-risk authorization, an explicit requested checkpoint, exhausted core evidence, or acceptance of a material capability reduction. Search, course or YouTube discovery, comparison, scheduling, QA, rendering, and safe local repair are never checkpoints by themselves.

New evidence must be allowed to change the next action. Reassess the goal hypothesis, baseline, unknowns, and route after every meaningful result; do not force two cases with the same initial wording through the same questions, action order, or number of turns.

Use node result states `not_started`, `in_progress`, `passed`, `needs_fix`, `blocked`, and `superseded`. Use project states `created`, `discovering`, `diagnosing`, `target_confirming`, `researching`, `modeling`, `planning`, `quality_review`, `user_review`, `revising`, `ready`, `delivered`, and `blocked`.

## N00-N03 discovery and target

### N00 Request routing

- Output: route (`direct`, `local_research`, or `full_project`) and reason.
- Save full-project routing evidence to `artifacts/route-decision.json`.
- Pass: the request actually needs the selected scope.
- Return: answer directly or enter N01.

### N01 Needs interview

- Learn the final real task, why it matters, context/audience, success evidence, baseline, time/deadline/budget, language/tools/devices, target level, and exclusions.
- Ask one question whose alternatives change the route; record exactly what each answer would change.
- Stop immediately when remaining unknowns no longer change content, order, resources, workload, capability boundary, or acceptance. There is no minimum or maximum interview count.
- Output: `artifacts/learner-brief.json`, question log, stop decision.
- Pass: target, context, baseline, constraints, and success are sufficient or consequential assumptions are explicit.

### N02 Starting-point diagnosis

- Prefer a work sample; otherwise use a 5-20 minute micro-task or short test.
- For every unsupported self-rating that would remove route nodes, offer one concrete work-sample or 5-20 minute micro-task path. If evidence is already refused, describe the optional path without reopening the question, then continue with an unverified baseline.
- Record `verified_mastered`, `partially_mastered`, `familiar`, `not_demonstrated`, or `unknown`, with evidence and confidence.
- Treat refusal as unverified, not as failure or mastery.
- Output: `artifacts/baseline-evidence.json`.
- Pass: route-changing baseline claims have evidence or explicit uncertainty.

### N03 Target and reality

- Define real task, mastery level, deliverables, deadline/input, boundary, exclusions, success evidence, assumptions, and risks.
- Challenge impossible intensity; offer scope reduction, more input, or a later deadline with consequences.
- Separate learnable ability from employment, credentials, access, authorization, or external opportunity.
- When a requested exclusion breaks a dependency, record the relationship, concrete consequence, complete versus minimum-needed distinction, recommended minimum, and the user's informed decision. If declined, set coverage to `user_skipped`, remove the dependency from the revised main path, and update the capability boundary, task and pass criteria.
- Output: `artifacts/target-contract.json`, `artifacts/dependency-challenges.json`, and review point CP-01. Pause only for a genuine unresolved fork or material risk acceptance.
- Pass: target is verifiable and realistic, or bounded by acknowledged assumptions.

## N04-N10 evidence and modeling

### N04 External references

Select references by goal: occupational standards and real postings; official tool documentation and release notes; primary research and curricula; professional creative workflows and delivery standards; or official exam specifications. Record geography, industry, date, and applicability. Never let a generic database replace the user's task.

Output `artifacts/external-references.json`. Return to N03 if the target cannot be supported.

### N05 Competency decomposition

Break the final task into observable work steps and success conditions, infer necessary competencies, add dependencies, then remove traditional or popular content that has no current contribution. Output `artifacts/competency-tree.json`. Return to N03 or N04 for target/reference gaps.

### N06 Knowledge-node modeling

Split until each node can be learned and validated separately and has explicit prerequisites. Merge only where one evidence package can validate the combined mechanism. Output `artifacts/knowledge-nodes.json`. Return to N05 for oversized, tiny, unrelated, or untestable nodes.

### N07 Search plans

Create independent searches per core node for a backbone/course path, authoritative explanation, complete demonstration, practical exercise, common failures, current changes, and deeper evidence. Record a channel decision for open web, official course/institution pages, community discovery, YouTube, practice/project/error cases, and GitHub when relevant. Each skip needs a concrete not-applicable or access reason. Output `artifacts/query-plan.json` and `artifacts/research-runs.json`.

### N08 Candidate resources

Run and timestamp real queries, preserve result URLs and failures, open candidate pages, legally inspect content, deduplicate, verify access, and save `artifacts/resource-candidates.json`. Community lists discover candidates but never verify them. For videos inspect playlist/chapters, duration, subtitles and representative content when available. Rewrite a query or mark a gap rather than fabricate. Save inspections to `artifacts/inspection-evidence.json`.

### N09 Resource selection

Evaluate actual coverage, authority, currency, learner fit, complete workflow, failure recovery, judgement, transfer, access, price, language/subtitles, devices, rights, and redundancy. Assign a selection status plus role `backbone`, `stage_main`, `fallback`, `supplement`, `practice`, `reference`, or `rejected`. Every main resource links to real research and content-inspection records. Output `artifacts/resource-evaluations.json`.

### N10 Coverage

Assign every node one of `covered`, `single_source`, `conflicted`, `missing`, `excluded`, or `user_skipped`. Output `artifacts/coverage-matrix.json` and a conflict/gap report.

- Core `missing`: return N07-N09.
- Critical `conflicted`: return N04 or N08.
- Excess duplication: return N09.
- Unsupported node: return N05-N06.
- `user_skipped`: verify an informed dependency challenge, revised target boundary, revised tasks/pass criteria, and removal from the current core main path.
- Non-core gap: disclose without inventing completeness.

## N11-N15 route, quality, revision, delivery

### N11 Route sequencing

Topologically order hard prerequisites, skip only evidence-backed mastery, add fading support for beginners, group work around real outcomes, include review/transfer/integration, and fit stages to workload. Reject any stage that only consumes resources without producing evidence. Output `artifacts/route-plan.json`.

Create `schedule_blocks` with week/date, duration, node/goal, resource URL and exact chapter/lesson/timestamp, why now, how to study, capability after, task, output, pass condition, remediation, fallback, and separately auditable material/practice/integration hours. Save `artifacts/schedule-blocks.json`.

Each core stage must identify a checked `backbone` or `stage_main` path. A paid, fragile, region-limited, or otherwise high-impact main resource must point to an inspected fallback; if none survives inspection, record the single-point risk in data and page. Schedule only the selected portions of a resource, not its full catalog duration.

### N12 Challenges and mastery

For every core node create a learning action, real task, deliverable, predeclared rubric, common error mechanism, remediation, and unlock rule. Add a changed-context task for transfer and faulty examples/tradeoffs for judgment. Output `artifacts/challenges.json`.

### N13 Global quality gate

Read [quality-gates.md](quality-gates.md), run the deterministic validator, perform the semantic Agent review, and save `artifacts/quality-gate.json`. A project can reach `SHIP` only when the original gate and the modification gate both pass.

- `BLOCK`: route is wrong, unusable, unsafe, unverifiable, inconsistent, or unauthorized. Return to its responsible node.
- `FIX`: main route holds but a named local issue, owner node, fix, and retest remain.
- `SHIP`: hard conditions pass and remaining uncertainty is visible.

After two attempts with no new evidence or changed result, stop automatic rework. Disclose the gap and impact, offer a safe alternative or user decision, and remain blocked if the gap is core.

### N14 User review

Present CP-02: capability, baseline, stages, main materials/reasons, workload, gaps/conflicts/exclusions, largest risk, and local-change options. Save confirmation, acknowledged bounded assumptions, or a structured change request. Do not pause after this review unless the user requested a checkpoint or must make a permitted decision.

Save the checkpoint evidence to `artifacts/user-review.json`.

### N15 Impact and delivery

Trace direct and downstream effects, supersede only affected results, return to the earliest owner node, rerun required gates, increment version, and append change history. Generate and validate `learning-project.json`, `user-summary.json`, `learning-plan.html`, the quality report, and change log. The deterministic renderer reads structured data and summary only; it must not call a model, inspect source pages, invent content, reorder stages, or hide disclosures. The page must expose target/task, baseline/assumptions/boundary, total/weekly/cycle time, ordered route and syllabus, schedule blocks, resource ranges/reasons, study actions, capability results, tasks/outputs/pass/remediation, fallbacks, gaps/conflicts/access/risks, check date/version, and local-change instructions. Set `delivered` only after data preflight, rendering, and final page consistency checks pass.

Save the computed scope, earliest return node, and required rechecks to `artifacts/impact-report.json`, including an explicit no-change result for the initial delivery.

## Recovery and stop rules

- On interruption, rely on `project_state.current_node`, completed artifacts, and `next_action`.
- Reload the saved goal hypothesis, sufficiency decision, research progress, last judgement update, and next action; do not repeat confirmed interviews or completed inspections.
- On network failure, keep the query plan and mark evidence unverified; block if core claims remain unsupported.
- On unavailable pages, try lawful official metadata, inspected alternatives, and recorded fallbacks; ask for supplied content only when it is genuinely irreplaceable. Never claim inspection.
- If reasonable query rewrites and alternative channels still leave a core evidence gap, save attempts and impact, keep `blocked`, and do not generate a complete-looking page.
- On a complete target change, supersede the target contract and branch from N03 without deleting history.
- On resource expiry, return to N09 and rerun N10-N15.
- On schema failure, return to N15 and do not hand off to a frontend.
- On unclear rights, keep links and factual metadata only; do not copy protected material.
