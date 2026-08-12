# GitHub borrowing review

Checked before the 04 modification was implemented. Check date: 2026-08-12.

This review separates ideas from code and content. No third-party code, templates, course text, or repository data is copied into this Skill.

| Repository | Problem and actual capability | Candidate borrowing layer | Fit and limitation | License / decision |
| --- | --- | --- | --- | --- |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | Agent runtime with tools, guardrails, sessions, human-in-the-loop checkpoints, and tracing. | Idea layer: explicit action choice, resumable state, trace records, and narrowly defined human checkpoints. | Strong fit for the outer-Agent/inner-guardrail architecture. The Skill remains framework-independent and does not embed the SDK. | MIT, verified in the repository LICENSE. Adopt concepts only; no code copied and no package dependency added. |
| [ahmedEid1/lumen](https://github.com/ahmedEid1/lumen) | Multi-agent tutoring platform with guided intake, staged course authoring, retrieval citations, and visible traces. | Idea layer: keep intake decisions, authoring evidence, and learner-facing outputs traceable. | Useful evidence pattern, but its fixed staged platform and service architecture are too heavy and a fixed turn/stage count conflicts with adaptive questioning. | GPL-3.0, verified in LICENSE. Concepts only; reject code/template reuse to avoid copyleft coupling. |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Extracts public video/playlist metadata, chapters, durations, subtitle metadata, and machine-readable info where a site and access conditions permit it. | Optional tool boundary: use lawful metadata inspection as one evidence source for YouTube candidates. | Useful for reproducible inspection, but it does not prove pedagogical quality, authorization, availability to the learner, or that content was actually understood. Never bypass access controls or download protected content. | Source repository uses the Unlicense; distributed binaries may include dependencies with other terms. Link-only optional tool guidance; no binary or source bundled. |
| [nilbuild/developer-roadmap](https://github.com/nilbuild/developer-roadmap) | Interactive role/skill roadmaps with stable topic nodes and supporting content. | Idea layer: stable IDs, dependency-aware topic maps, and explicit node relationships. | Good modeling reference, but a generic roadmap cannot replace the learner's real task, baseline evidence, resource inspection, or acceptance tasks. | Repository has a project-specific license file; treat roadmap content as restricted unless separately permitted. Adopt modeling ideas only; do not copy roadmap content or data. |
| [itallstartedwithaidea/ai-agents-crash-course](https://github.com/itallstartedwithaidea/ai-agents-crash-course) | A short course organized into paths/days with outputs, quizzes, and visible expected results. | Idea layer: each schedule block should connect material, action, output, and an observable pass condition. | Useful schedule/action pattern, but its Agent-specific curriculum cannot be reused as a cross-domain template or treated as independently verified for every learner. | MIT, verified in LICENSE. Adopt the general action-to-evidence pattern only; no course content copied. |

## Adopted decisions

- Implement an explicit adaptive Agent loop with goal hypothesis, sufficiency decision, action reason, observed result, judgement update, and next action.
- Persist research queries and page/content inspections separately from resource selection.
- Require role-based resources (`backbone`, `stage_main`, `fallback`, `supplement`, `practice`, `reference`, `rejected`) and make video inspection evidence auditable.
- Generate `learning-plan.html` deterministically from structured project data; do not import a third-party renderer or course template.
- Keep all third-party use link-only or idea-only in this modification. Any future code/content reuse must add its own rights-ledger entry and notices before entering the package.

## Evidence boundary

Repository stars, README claims, and public visibility are discovery signals only. The decisions above rely on repository descriptions and their license files, and none of them is treated as proof that a learner resource is current, accessible, or pedagogically suitable.
