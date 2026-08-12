# Learning project data contract

Read this reference when creating, updating, validating, or handing off a project. Use `assets/learning-project.schema.json` as the machine-readable authority.

## Contents

1. Required files
2. Stable identity and lifecycle
3. Core and Agent object requirements
4. Relationship rules
5. User summary contract
6. Page, frontend, and event boundary

## Required files

The scaffold and a pre-render `ready` project may omit the page and render manifest. A `delivered` project requires all files below; a blocked project keeps its evidence and must not create a complete-looking page.

```text
project-directory/
├── learning-project.json
├── user-summary.json
├── learning-plan.html
└── artifacts/
    ├── goal-hypothesis.json
    ├── sufficiency-decision.json
    ├── decision-trace.json
    ├── dependency-challenges.json
    ├── research-runs.json
    ├── inspection-evidence.json
    ├── schedule-blocks.json
    ├── render-manifest.json
    ├── learner-brief.json
    ├── route-decision.json
    ├── baseline-evidence.json
    ├── target-contract.json
    ├── external-references.json
    ├── competency-tree.json
    ├── knowledge-nodes.json
    ├── query-plan.json
    ├── resource-candidates.json
    ├── resource-evaluations.json
    ├── coverage-matrix.json
    ├── route-plan.json
    ├── challenges.json
    ├── quality-gate.json
    ├── user-review.json
    ├── impact-report.json
    └── change-log.json
```

Intermediate files may start as empty typed objects, but a node can pass only after its artifact contains its required evidence.

## Stable identity and lifecycle

Use stable IDs with type prefixes such as `proj-`, `comp-`, `node-`, `res-`, `stage-`, `challenge-`, `risk-`, and `change-`. Never reuse an ID for a different meaning. Mark replaced results `superseded` and retain them in history.

`project_meta` records ID, title, semantic version, lifecycle status, created/updated/checked timestamps, and current node. `project_state` records current objective, confirmed facts, consequential assumptions, preferences, constraints, evidence IDs, unknowns, blockers, completed artifact paths, goal-hypothesis revision, sufficiency state, research cursor, last judgement update, next action, last update, and version. Recovery must not depend on conversation memory alone.

## Core object requirements

- `learner_profile`: real goal, context/audience, baseline claims/evidence, constraints, preferences, and privacy note.
- `target_contract`: version, real task, exact user-facing capability statement, mastery level, deliverables, input/deadline, capability boundary, exclusions, success evidence, assumptions, risks, and confirmation state.
- `competencies`: ID, name, contribution, observable performance, prerequisite competency IDs, target level, baseline state/evidence/confidence, and source reference IDs.
- `knowledge_nodes`: ID, name/summary, core flag, track, competency IDs, contribution, mechanism, prerequisites, boundaries, target level, resource/challenge IDs, time, unlock IDs, mastery evidence, confidence, state, and misconception/error notes.
- `resources`: ID, title, canonical URL, type, author/organization, dates/version, access/cost/language/subtitle/device constraints, license/terms, usage scope, verification, covered node IDs, selection status, exactly one `resource_role`, research-run IDs, inspection-evidence IDs, exact selected scope and duration, high-impact flag, fallback IDs, selection reason, and rejection reason when relevant.
- `coverage`: one entry per knowledge node with state, resource IDs, rationale, and conflict/gap details.
- `stages`: ID, sequence, node IDs, time, capability increment, data-defined unlock rule, main resource IDs, and fallback or single-point-risk disclosure.
- `challenges`: ID, node ID, task, deliverable, predeclared rubric, error mechanisms, remediation node IDs, and transfer/judgment scenario when the target requires it.
- `risks`: ID, description, impact, status, mitigation, and evidence IDs.
- `change_log`: versioned entries with type, reason, changed/affected/unaffected IDs, boundary impact, prior/new versions, and summary.
- `presentation_hints`: display-only track/group/state data linked by IDs. Never place inferred prerequisites or mastery logic only here.
- `quality_gate`: `BLOCK`, `FIX`, or `SHIP`, check time, blocker/fix records with owner nodes and retests, original ten-dimension score, modification eight-dimension score, applicable original and modification acceptance evidence, and zero active B/MB blockers. Keep Skill-level AC-01 through AC-30 and AC-M01 through AC-M32 isolated evaluation outside individual learner projects; a learner project stores only applicable case evidence.
- `source_ledger`: provenance and rights records for external or borrowed material.
- `evidence_records`: stable evidence IDs for work samples, micro-tasks, tests, verified records, source checks, confirmations, and system validation. State and risk evidence references must resolve here or to an allowed source/resource/challenge record.
- `goal_hypothesis`: surface request, likely real outcome, use context, supporting evidence, explicit inferences, highest-impact unknown, validation method, confidence, and revision history.
- `route_changing_unknowns`: ID, question, affected route fields, priority, evidence needed, and disposition. Final delivery cannot silently retain a `blocking` item.
- `sufficiency_decision`: `insufficient`, `sufficient`, or `bounded`; include reason, assumptions, remaining unknown IDs, decided time, and next action. `bounded` is allowed only when assumptions and capability limits make the route safe.
- `decision_trace`: ordered Agent-loop evidence with observation, hypothesis revision, action, reason, result, judgement update, next action, and timestamp.
- `dependency_challenges`: dependency/conflict, explanation, consequence, minimum proposal, recommendation, user decision, and capability/task/acceptance impact. A declined dependency uses `user_skipped` coverage.
- `research_runs`: ID, exact query, channel, started/checked times, result URLs, opened URLs, status, failure, affected node IDs, and next research action. The channel ledger covers open web, official courses, community, YouTube, practice/error cases, and topic-relevant GitHub with attempted/failed/not-applicable decisions.
- `inspection_evidence`: ID, resource ID, checked URL/time, content type, inspected syllabus/playlist/chapters/transcript/sample, total/selected duration, version, author, prerequisites, language/subtitles, access/cost/region, demonstrations, exercises, errors/result checks, covered node IDs, and confidence. A selection claim must resolve to both research and inspection evidence.
- `schedule_blocks`: stable ID; week/date; stage and node IDs; objective; resource and fallback IDs; URL; exact chapter/lesson/timestamp; why now; how to study; capability after; task; output; pass condition; remediation; material, practice, integration, and total hours.
- `render_manifest`: renderer version, source project ID/version, generation time, render status, source fingerprint, and the exact stage/resource/schedule/disclosure IDs represented in `learning-plan.html`.

## Relationship rules

- IDs are globally unique across typed collections.
- Every reference resolves to an existing object of the expected type.
- Knowledge prerequisites form a directed acyclic graph.
- Every core node links to at least one competency, resource, challenge, coverage record, and explicit mastery criterion.
- Every selected resource covers at least one node; every coverage resource ID appears in the resource catalog.
- Every selected main resource resolves to at least one completed research run and substantive inspection record. Community-only discovery cannot verify a resource.
- Every stage node and presentation node exists; stage order must respect node prerequisites.
- Every core stage has a checked `backbone` or `stage_main`; a fragile/high-impact main resource has an inspected fallback or an explicit risk.
- Every schedule block resolves its stage, node, resource, fallback, and URL/range; material + practice + integration equals block total, block totals equal stage totals, and stage totals equal project total.
- Missing, conflicted, excluded, unavailable, unverified, and user-skipped states include a reason and remain visible in the user summary.
- A `user_skipped` node resolves to an informed dependency challenge and matching capability/task/acceptance changes; it is not silently retained in the active main path.
- A delivered project has no blocking route-changing unknown, has a sufficient or safely bounded decision, and has at least one complete Agent decision trace.
- The render manifest and visible HTML values match the JSON and summary for project/version, target, boundary, stages, resources, schedule, time, tasks, and disclosures.

## User summary contract

Store key handoff values in `user-summary.json`, not only prose:

- `project_id`, `project_version`, `status`;
- `can_do`, `capability_boundary`, `total_hours`, `weekly_hours`, and `estimated_weeks`;
- ordered stage objects with stage ID, title, hours, and capability result;
- `main_resource_ids`, `gaps`, `conflicts`, `exclusions`, `user_skipped`, `access_issues`, `unverified_resources`, `risks`, and `change_request_instructions`.
- checked date/version, key assumptions, route-changing unknown dispositions, resource range summaries, and the render-manifest identity used by the page.

The validator compares IDs, status, version, total hours, stage count/order/hours, boundary, and disclosed gap/conflict/exclusion IDs against `learning-project.json`.
It also compares user-skipped nodes and unavailable or unverified resource IDs so the user-facing handoff cannot hide them.

## Frontend and event boundary

The renderer/frontend may read nodes, tracks, stages, resources, challenges, schedule blocks, disclosures, states, prerequisites, and unlock rules; record user interactions; and render them. It must not search, extract nodes from prose, call a model, reorder dependencies, infer mastery, invent learning logic, hide gaps, or change capability boundaries. The final validator compares the HTML's embedded machine manifest and visible required sections to JSON and summary.

The page visibly includes the real goal/task, baseline, assumptions, capability boundary, total and weekly time, estimated cycle, ordered route, stage syllabus and increments, every schedule block and resource range, selection reason, study action, capability after, task/output/pass/remediation, fallbacks and conditions, gaps/conflicts/access limits/risks/`user_skipped`, checked date/version, and local-change instructions. Filters, collapsible sections, progress controls, and links are display behavior only; interaction never proves mastery.

Reserve events `project_created`, `target_confirmed`, `node_started`, `resource_opened`, `task_submitted`, `task_passed`, `task_failed`, `error_mechanism_detected`, `node_mastered`, `node_reopened`, `route_changed`, and `project_delivered`. An event records project ID, anonymous learner ID, node ID when applicable, timestamp, result, and project version. A full learning-record service is not required.
