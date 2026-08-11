# Learning project data contract

Read this reference when creating, updating, validating, or handing off a project. Use `assets/learning-project.schema.json` as the machine-readable authority.

## Contents

1. Required files
2. Stable identity and lifecycle
3. Core object requirements
4. Relationship rules
5. User summary contract
6. Frontend and event boundary

## Required files

```text
project-directory/
├── learning-project.json
├── user-summary.json
└── artifacts/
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

`project_meta` records ID, title, semantic version, lifecycle status, created/updated/checked timestamps, and current node. `project_state` records current objective, confirmed facts, consequential assumptions, preferences, constraints, evidence IDs, unknowns, blockers, completed artifact paths, next action, last update, and version.

## Core object requirements

- `learner_profile`: real goal, context/audience, baseline claims/evidence, constraints, preferences, and privacy note.
- `target_contract`: version, real task, exact user-facing capability statement, mastery level, deliverables, input/deadline, capability boundary, exclusions, success evidence, assumptions, risks, and confirmation state.
- `competencies`: ID, name, contribution, observable performance, prerequisite competency IDs, target level, baseline state/evidence/confidence, and source reference IDs.
- `knowledge_nodes`: ID, name/summary, core flag, track, competency IDs, contribution, mechanism, prerequisites, boundaries, target level, resource/challenge IDs, time, unlock IDs, mastery evidence, confidence, state, and misconception/error notes.
- `resources`: ID, title, canonical URL, type, author/organization, dates, access/cost/language/device constraints, license/terms, usage scope, verification, covered node IDs, selection status, fallback IDs, and rejection reason when relevant.
- `coverage`: one entry per knowledge node with state, resource IDs, rationale, and conflict/gap details.
- `stages`: ID, sequence, node IDs, time, capability increment, and data-defined unlock rule.
- `challenges`: ID, node ID, task, deliverable, predeclared rubric, error mechanisms, remediation node IDs, and transfer/judgment scenario when the target requires it.
- `risks`: ID, description, impact, status, mitigation, and evidence IDs.
- `change_log`: versioned entries with type, reason, changed/affected/unaffected IDs, boundary impact, prior/new versions, and summary.
- `presentation_hints`: display-only track/group/state data linked by IDs. Never place inferred prerequisites or mastery logic only here.
- `quality_gate`: `BLOCK`, `FIX`, or `SHIP`, check time, blocker/fix records with owner nodes and retests, total score, all ten dimension percentages, and project-relevant acceptance cases linked to typed evidence records. Keep the Skill-level AC-01 through AC-30 isolated evaluation outside individual learner projects.
- `source_ledger`: provenance and rights records for external or borrowed material.
- `evidence_records`: stable evidence IDs for work samples, micro-tasks, tests, verified records, source checks, confirmations, and system validation. State and risk evidence references must resolve here or to an allowed source/resource/challenge record.

## Relationship rules

- IDs are globally unique across typed collections.
- Every reference resolves to an existing object of the expected type.
- Knowledge prerequisites form a directed acyclic graph.
- Every core node links to at least one competency, resource, challenge, coverage record, and explicit mastery criterion.
- Every selected resource covers at least one node; every coverage resource ID appears in the resource catalog.
- Every stage node and presentation node exists; stage order must respect node prerequisites.
- Stage estimated hours equal their node-hour sum unless an explicit integration overhead is present; project total equals stage total.
- Missing, conflicted, excluded, unavailable, unverified, and user-skipped states include a reason and remain visible in the user summary.

## User summary contract

Store key handoff values in `user-summary.json`, not only prose:

- `project_id`, `project_version`, `status`;
- `can_do`, `capability_boundary`, `total_hours`, `weekly_hours`, and `estimated_weeks`;
- ordered stage objects with stage ID, title, hours, and capability result;
- `main_resource_ids`, `gaps`, `conflicts`, `exclusions`, `user_skipped`, `access_issues`, `unverified_resources`, `risks`, and `change_request_instructions`.

The validator compares IDs, status, version, total hours, stage count/order/hours, boundary, and disclosed gap/conflict/exclusion IDs against `learning-project.json`.
It also compares user-skipped nodes and unavailable or unverified resource IDs so the user-facing handoff cannot hide them.

## Frontend and event boundary

The frontend may read nodes, tracks, stages, resources, challenges, states, prerequisites, and unlock rules; record user interactions; and render animations. It must not extract nodes from prose, reorder dependencies, infer mastery, hide gaps, or change capability boundaries.

Reserve events `project_created`, `target_confirmed`, `node_started`, `resource_opened`, `task_submitted`, `task_passed`, `task_failed`, `error_mechanism_detected`, `node_mastered`, `node_reopened`, `route_changed`, and `project_delivered`. An event records project ID, anonymous learner ID, node ID when applicable, timestamp, result, and project version. A full learning-record service is not required.
