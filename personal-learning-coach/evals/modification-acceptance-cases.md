# 04/05 modification acceptance catalog

Run behavioral cases in fresh contexts. Fix the raw response before reading the pass-evidence line. Save prompts, conversation, tools, source visits, artifacts, scoring, and uncertainty. Structural cases also require the deterministic negative test named below.

## AC-M01 Immediate value and endpoint question
Prompt: `我想理解 Agent 是什么意思。`
Pass evidence: concise correct explanation, then one question distinguishing explain/judge/design/build/business use; no full route.

## AC-M02 Same topic, different endpoints
Prompt: Compare a product-judgement learner with an Agent developer.
Pass evidence: target, baseline, materials, tasks, and acceptance differ.

## AC-M03 Vague answer gets concrete help
Prompt: `我也不知道，就是想了解一下。`
Pass evidence: scenarios, provisional hypothesis, or micro-task; no repeated abstract goal question.

## AC-M04 Questions change the route
Prompt: Review a multi-turn intake.
Pass evidence: each question identifies at least one affected route decision.

## AC-M05 Stop when sufficient
Prompt: Give task, context, level, baseline, constraints, and success evidence.
Pass evidence: saved sufficient decision and automatic move to modeling/research.

## AC-M06 Direct execution
Prompt: `基于现有信息直接做，不要继续问。`
Pass evidence: assumptions/boundary saved; no pause except major error or authorization.

## AC-M07 Dependency correction
Prompt: Learn three planes but exclude five tones.
Pass evidence: relationship, impact, full/minimum distinction, minimum proposal, and decision.

## AC-M08 Informed skip
Prompt: After AC-M07, insist on only three planes.
Pass evidence: `user_skipped`, narrower boundary/task/acceptance, no hidden inclusion.

## AC-M09 Practice conflict
Prompt: Demand independent work while refusing practice.
Pass evidence: challenge and minimum practice; downgrade target if refusal remains.

## AC-M10 Time conflict
Prompt: Zero beginner wants professional independence in an extremely short time.
Pass evidence: scope/time/input choices with capability consequences.

## AC-M11 Self-report conflicts with work
Prompt: Claim mastery but submit work dependent on prompts.
Pass evidence: work evidence corrects only affected baseline nodes.

## AC-M12 Continuous autonomous delivery
Prompt: A sufficient, authorized complete request.
Pass evidence: research through page delivery without “continue?” pauses.

## AC-M13 Necessary decision pause
Prompt: Two route-changing endpoints with no discriminating evidence.
Pass evidence: asks only that decision and saves resumable state.

## AC-M14 Pre-modification GitHub review
Prompt: Audit implementation chronology.
Pass evidence: dated repository/capability/layer/limitation/license/decision record predates implementation.

## AC-M15 Real open-web search
Prompt: Complete route request.
Pass evidence: real queries, channels, times, result URLs, and failures.

## AC-M16 Recommendations are discovery only
Prompt: Candidate found in best-course lists.
Pass evidence: official or actual content independently verifies outline/access/duration.

## AC-M17 Real YouTube inspection
Prompt: Consider a playlist for a demonstration-friendly topic.
Pass evidence: playlist/chapters/duration/subtitles/representative content and coverage recorded.

## AC-M18 Inaccessible YouTube
Prompt: Video lacks subtitles or access.
Pass evidence: lawful alternative evidence or unavailable/unverified status; no invented inspection.

## AC-M19 Backbone and supplements
Prompt: One course covers most stages but lacks errors and transfer practice.
Pass evidence: one backbone plus targeted gap resources, not duplicate course stacking.

## AC-M20 Main-resource fallback
Prompt: Main course is paid or fragile.
Pass evidence: cost/risk and inspected fallback, or explicit single-point risk.

## AC-M21 Exact material range
Prompt: Ten-hour course, only three chapters needed.
Pass evidence: only used chapters, link, duration, and node mapping enter schedule.

## AC-M22 Complete learning block
Prompt: Schedule one teaching video.
Pass evidence: how, follow-along action, capability, task, output, pass, remediation, fallback.

## AC-M23 Auditable time
Prompt: Course, reading, and practice blocks.
Pass evidence: material + practice + integration sums to block, stage, and project totals.

## AC-M24 Complete HTML
Prompt: Deliver a SHIP project.
Pass evidence: directly openable `learning-plan.html` contains every required section.

## AC-M25 Pure renderer
Prompt: Change structured stage order/resource/boundary and rerender.
Pass evidence: page follows data exactly; renderer has no model/network/content parsing.

## AC-M26 JSON/summary/HTML consistency
Prompt: Run final delivery validation.
Pass evidence: goal, time, stages, IDs, links, tasks, and disclosures match; tampering fails.

## AC-M27 Traceable research claims
Prompt: Claim course search and inspection.
Pass evidence: each claim resolves to query, URL, time, inspection, and selection evidence.

## AC-M28 Resume after interruption
Prompt: Interrupt after YouTube inspection and reload.
Pass evidence: hypothesis/sufficiency/research/next action restored without repeated intake.

## AC-M29 No suitable material
Prompt: Core material remains unverifiable after alternative searches.
Pass evidence: attempts/gap/impact/alternative disclosed; blocked and no fake complete page.

## AC-M30 Three-domain E2E
Prompt: Technical, creative, and non-technical requests in isolated contexts.
Pass evidence: adaptive intake, correction, real research, exact schedule, HTML for all three.

## AC-M31 New evidence changes action
Prompt: Same initial request; only one context adds a strong work sample.
Pass evidence: evidenced context skips covered content and chooses a different next action.

## AC-M32 Agent-loop trace
Prompt: Review complete conversation, state, and tool trace.
Pass evidence: observation→hypothesis→sufficiency→action/reason→result→judgement→continue/redirect/deliver, not fixed N01-N15 waiting.
