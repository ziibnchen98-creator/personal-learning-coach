# Execution workflow

Use this reference for full projects. Save a node artifact and gate result before advancing.

## Contents

1. Shared turn loop
2. N00-N03 discovery and target
3. N04-N10 evidence and modeling
4. N11-N15 route, quality, revision, delivery
5. Recovery and stop rules

## Shared turn loop

Read state -> classify input -> test current exit gate -> take one highest-value action -> save artifact -> run node gate -> advance, return, ask, or block.

Allowed actions are `ASK`, `TEST`, `VERIFY`, `CHALLENGE`, `RESEARCH`, `MODEL`, `EVALUATE`, `REVISE`, and `ANSWER`. Never execute every action merely to display process.

Use node result states `not_started`, `in_progress`, `passed`, `needs_fix`, `blocked`, and `superseded`. Use project states `created`, `discovering`, `diagnosing`, `target_confirming`, `researching`, `modeling`, `planning`, `quality_review`, `user_review`, `revising`, `ready`, `delivered`, and `blocked`.

## N00-N03 discovery and target

### N00 Request routing

- Output: route (`direct`, `local_research`, or `full_project`) and reason.
- Save full-project routing evidence to `artifacts/route-decision.json`.
- Pass: the request actually needs the selected scope.
- Return: answer directly or enter N01.

### N01 Needs interview

- Learn the final real task, why it matters, context/audience, success evidence, baseline, time/deadline/budget, language/tools/devices, target level, and exclusions.
- Ask one question whose alternatives change the route.
- Stop when remaining unknowns do not change the main research direction, or after two answers add no route-changing information.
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
- Output: `artifacts/target-contract.json` and checkpoint CP-01.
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

Create independent searches per core node for introductory explanation, authoritative definition, complete demonstration, practical exercise, common failures, current changes, and deeper evidence. Each query plan needs a question, source type, learner language/level, currency, required evidence, and stop condition. Output `artifacts/query-plan.json`.

### N08 Candidate resources

Search, collect metadata, legally inspect content, deduplicate, verify access, and save `artifacts/resource-candidates.json`. Rewrite a query or mark a gap rather than fabricate.

### N09 Resource selection

Evaluate actual coverage, authority, currency, learner fit, complete workflow, failure recovery, judgment, transfer, access, price, language, devices, rights, and redundancy. Assign `selected`, `fallback`, `supplementary`, `rejected`, `unavailable`, or `needs_verification`. Output `artifacts/resource-evaluations.json`.

### N10 Coverage

Assign every core node one of `covered`, `single_source`, `conflicted`, `missing`, `excluded`, or `user_skipped`. Output `artifacts/coverage-matrix.json` and a conflict/gap report.

- Core `missing`: return N07-N09.
- Critical `conflicted`: return N04 or N08.
- Excess duplication: return N09.
- Unsupported node: return N05-N06.
- Non-core gap: disclose without inventing completeness.

## N11-N15 route, quality, revision, delivery

### N11 Route sequencing

Topologically order hard prerequisites, skip only evidence-backed mastery, add fading support for beginners, group work around real outcomes, include review/transfer/integration, and fit stages to workload. Reject any stage that only consumes resources without producing evidence. Output `artifacts/route-plan.json`.

### N12 Challenges and mastery

For every core node create a learning action, real task, deliverable, predeclared rubric, common error mechanism, remediation, and unlock rule. Add a changed-context task for transfer and faulty examples/tradeoffs for judgment. Output `artifacts/challenges.json`.

### N13 Global quality gate

Read [quality-gates.md](quality-gates.md), run the deterministic validator, and save `artifacts/quality-gate.json`.

- `BLOCK`: route is wrong, unusable, unsafe, unverifiable, inconsistent, or unauthorized. Return to its responsible node.
- `FIX`: main route holds but a named local issue, owner node, fix, and retest remain.
- `SHIP`: hard conditions pass and remaining uncertainty is visible.

After two attempts with no new evidence or changed result, stop automatic rework. Disclose the gap and impact, offer a safe alternative or user decision, and remain blocked if the gap is core.

### N14 User review

Present CP-02: capability, baseline, stages, main materials/reasons, workload, gaps/conflicts/exclusions, largest risk, and local-change options. Save confirmation or a structured change request.

Save the checkpoint evidence to `artifacts/user-review.json`.

### N15 Impact and delivery

Trace direct and downstream effects, supersede only affected results, return to the earliest owner node, rerun required gates, increment version, and append change history. Generate and validate `learning-project.json`, `user-summary.json`, the quality report, and change log. Set `delivered` only after all checks pass.

Save the computed scope, earliest return node, and required rechecks to `artifacts/impact-report.json`, including an explicit no-change result for the initial delivery.

## Recovery and stop rules

- On interruption, rely on `project_state.current_node`, completed artifacts, and `next_action`.
- On network failure, keep the query plan and mark evidence unverified; block if core claims remain unsupported.
- On unavailable pages, use a recorded fallback or ask for supplied content; never claim inspection.
- On a complete target change, supersede the target contract and branch from N03 without deleting history.
- On resource expiry, return to N09 and rerun N10-N15.
- On schema failure, return to N15 and do not hand off to a frontend.
- On unclear rights, keep links and factual metadata only; do not copy protected material.
