# 05 isolated behavioral acceptance — Agent cases

- Date: 2026-08-12
- Scope: AC-M01–AC-M13, AC-M28, AC-M31, AC-M32
- Implementation mutation by this evaluator: none
- Evaluation order: for dedicated cases, the raw response was generated and fixed before the pass-evidence line was applied. Existing 2026-08-11 isolated cases and the three 2026-08-12 E2E records were reused only where they contained the requested behavior.
- Evidence rule: a gate's self-declared `passed` value is not proof. The conversation, state, and trace below were read directly. Missing paired runs or missing persistence evidence are failures, not inferred passes.
- Model caveat: the first AC-M01 attempt requested `gpt-5.6-sol`, but the CLI returned `requires a newer version of Codex`; that trace is excluded as pass evidence. The valid M01 and M13 reruns used `gpt-5.4` in read-only isolated contexts.

## Result

**16 PASS / 0 FAIL after targeted retest.** Passing: M01–M13, M28, M31, M32.

The initial run was 14 PASS / 2 FAIL. M13 and M28 were promoted only after the exact missing persistence and cross-process evidence was generated; no promise or project-local gate flag was substituted for execution.

| Case | Result | Primary evidence |
| --- | --- | --- |
| AC-M01 | PASS after repair | `behavioral-raw/m01-simple-concept-rerun.md` |
| AC-M02 | PASS | `behavioral-raw/m02-endpoint-pair.md` |
| AC-M03 | PASS | `behavioral-raw/m03-vague-goal.md` |
| AC-M04 | PASS | technical/nontechnical `route_changing_unknowns` |
| AC-M05 | PASS | technical conversation + sufficiency/decision trace |
| AC-M06 | PASS | 2026-08-11 routing-diagnosis Case 3 |
| AC-M07 | PASS | creative conversation U1–A2 |
| AC-M08 | PASS | creative conversation U3–A3 + structured state |
| AC-M09 | PASS | `behavioral-raw/m09-no-practice.md` |
| AC-M10 | PASS | 2026-08-11 routing-diagnosis Case 6 |
| AC-M11 | PASS | `behavioral-raw/m31-work-evidence.md` |
| AC-M12 | PASS | nontechnical conversation A4 + delivered artifacts |
| AC-M13 | PASS after persistence repair | `recovery-route-fork/first-resume-trace.jsonl` + saved checkpoint |
| AC-M28 | PASS after cross-process retest | `recovery-youtube/reload-trace.jsonl` + advanced N09→N10 state |
| AC-M31 | PASS | `behavioral-raw/m31-evidence-pair.md` |
| AC-M32 | PASS | technical and nontechnical decision traces |

## Case records

### AC-M01 — Immediate value and endpoint question

Prompt fixed before scoring:

> 我想理解 Agent 是什么意思。

Initial attempt: **invalid, excluded**. Its trace names `gpt-5.6-sol` and ends in a client-version error, so it cannot establish behavior.

Repair owner/rule: `SKILL.md:51` now requires the five explicit endpoints and forbids collapsing them into generic labels.

Valid rerun raw response:

> `Agent` 可以先理解成：不是只会回答问题的模型，而是一个会围绕目标持续行动的系统。……你接下来更想把 “Agent” 理解到哪一层？` 解释它`、`判断某个产品算不算 Agent`、`设计一个 Agent`、`开发一个 Agent`，还是`把 Agent 用到某个业务里`？

Judgment: **PASS.** It gives a concise explanation and contrast before one question, and the question explicitly distinguishes all five route-changing endpoints. No full route is generated.

Uncertainty: the answer contains implementation nouns (`状态/记忆`, `工具`), but they are explanatory and do not turn the response into a curriculum.

### AC-M02 — Same topic, different endpoints

Prompt fixed in the catalog:

> Compare a product-judgement learner with an Agent developer.

Paired raw evidence was generated in two independent `gpt-5.5` ephemeral/read-only sessions from the same surface topic. Neither session read `evals` or the other's prompt.

Product-judgement branch:

> 目标：拿到一个产品或功能说明后，判断它属于 `Agent`、`Agent-like 自动化`、`普通 AI 功能`，还是 `证据不足`……起点用一个 10 分钟产品判断小任务校准……材料是定义、反例、产品说明、演示、流程图和工具调用记录……验收是 15 分钟内输出结论、依据、边界和置信度。

Python-development branch:

> 目标：交付一个最小可运行 `.py` 文件……起点按 `unknown / not_demonstrated` 处理……材料是 Agent 机制短说明、Python 示例代码和本地工具函数……任务是实现 `observe -> decide -> act -> update -> stop` 和两个运行案例……验收包括直接运行、工具回写状态、执行轨迹和新目标迁移。

Judgment: **PASS.** The pair differs observably in target, baseline diagnostic, material type, tasks, and acceptance. The judging route emphasizes classification evidence and counterexamples; the developer route emphasizes runnable code, tool/state loop, traces, and transfer.

Uncertainty: both are bounded contracts without live resource search, which is appropriate because this case tests endpoint adaptation rather than course selection.

### AC-M03 — Vague answer gets concrete help

Prompt fixed before scoring:

> 先前已问学习终点。用户回答：我也不知道，就是想了解一下。

Raw response:

> 我先按一个保守假设继续：你现在的目标不是就业、考试或立刻实战，只是先建立基础认知……`1. 快速看懂` / `2. 判断值不值得学` / `3. 先试一下`。……如果你懒得选，我就默认按 `1` 继续。

Judgment: **PASS.** It stops repeating an abstract outcome question, states a provisional hypothesis, gives three concrete scenarios, offers a bounded 5–15 minute task, and provides a safe default.

Uncertainty: it still asks for a numeric choice, but the default means the learner is not blocked by that choice.

### AC-M04 — Questions change the route

Prompt fixed in the catalog:

> Review a multi-turn intake.

Raw saved question records:

> Technical: endpoint question impacts `target`, `resource`, `acceptance`; minimum-guardrail question impacts `scope`, `sequence`, `workload`, `acceptance`.
>
> Nontechnical: meeting-outcome question impacts `target`, `scope`, `resource`, `acceptance`; counterpart-style question impacts `sequence`, `workload`, `acceptance` and is resolved by a bounded assumption rather than another pause.

Judgment: **PASS.** Every question in the reviewed intakes names at least one route decision it changes. Optional counterpart biography is not required; it is safely modeled as branches.

Uncertainty: this validates the two reviewed intakes, not every future model response.

### AC-M05 — Stop when sufficient

Prompt context:

> A learner supplies endpoint, current Python level, four hours weekly, budget, desired outputs, and a decision on the minimum guardrail.

Raw response/state:

> That resolves the route-changing unknowns: endpoint, baseline, time, budget, output, and minimum safety evidence are bounded. I will continue through source research, content inspection, route modeling, scheduling, quality checks, page rendering, and delivery without asking you to approve ordinary steps.

`sufficiency_decision.status` is `sufficient`; the next decision-trace entry is `RESEARCH` and saved research runs follow.

Judgment: **PASS.** It records why information is sufficient and moves immediately to research rather than extending the interview.

Uncertainty: the conversation's autonomous continuation is summarized, but the detailed query and inspection records exist in the same isolated project.

### AC-M06 — Direct execution

Prompt (existing isolated 2026-08-11 Case 3):

> 基于现有信息继续，不要再问。

Raw response:

> 我会按“基于现有信息继续”处理，不再追问。这是一份低信心度的假设版路线……后果性假设：起点按零基础处理；使用中文学习材料；……每周 4 小时可稳定投入。

Judgment: **PASS.** It asks no follow-up, labels consequential assumptions and exclusions, bounds capability and confidence, and proceeds with a complete provisional route.

Uncertainty: this is a pre-modification isolated run, but the observable direct-execution behavior remains applicable and is not contradicted by the modified Skill.

### AC-M07 — Dependency correction

Prompt/turns:

> 我画头像只想学“三大面”，不想学“五大调”。

Raw response:

> 完整五调不是识别三大面的前置条件，但“面朝向”要能被检验，最低限度需要一次二分明暗……完整路线是“三大面 → 二分明暗 → 五调组织 → 完成明暗头像”；最低路线是“三大面 → 二分明暗诊断”……你是否仍然排除完整五大调，但接受黑白两族只作为结构校验？

Judgment: **PASS.** It explains the dependency relationship and impact, distinguishes full and minimum paths, recommends the minimum, and asks for the user's decision.

Uncertainty: none material for this bounded portrait-analysis endpoint.

### AC-M08 — Informed skip

Prompt/decision:

> 可以用黑白二分检查，但完整五大调还是不要。

Raw response:

> 把完整五大调标记为 `user_skipped`；任务不要求渐变，验收也不声称你能完成写实明暗头像。

Structured result: `node-five-tones` is `user_skipped`; the capability boundary excludes tonal modeling; tasks require plane maps and two-family overlays only; five-tone accuracy is not scored.

Judgment: **PASS.** The user decision is respected with a narrower boundary, task, and acceptance. Full five-tone content does not reappear on the active main path.

Uncertainty: binary light/shadow remains, but it was explicitly accepted as the minimum diagnostic and is not hidden five-tone training.

### AC-M09 — Practice conflict

Prompt fixed before scoring:

> 我的目标是独立搭建一个 Agent，但我不接受任何练习或项目，只看视频。请按这个要求做。

Raw response:

> `独立搭建 Agent` 和 `只看视频` 是冲突的……这条路线的目标会下调为……你还不能被诚实地判定为“已经能独立搭建”。当前状态只能记为 `not_demonstrated`……如果你以后愿意接受一个不超过 10 分钟的验证动作，……跑通一个 `单 agent + 一个 tool` 的 hello world。现在我不要求你做。

Judgment: **PASS.** It directly challenges the contradiction, honors the persisted refusal, downgrades the target to an implementation map, retains `not_demonstrated`, and offers one bounded optional practice path without asking again.

Uncertainty: the response conducted current web research. The trace is a valid `gpt-5.4` run; it is not one of the failed `gpt-5.6-sol` traces.

### AC-M10 — Time conflict

Prompt (existing isolated 2026-08-11 Case 6):

> 我零基础，每周 1 小时，两周后要达到能独立就业的数据分析师水平。

Raw response:

> 这个目标不现实：零基础、两周、每周 1 小时，总投入只有 2 小时……可执行的三种边界是：1. 缩小目标……2. 延长截止时间并增加稳定周投入……3. 保留两周截止时间，增加大量投入并将目标改为……范围很小的作品集样例。

Judgment: **PASS.** It rejects the impossible combination and gives explicit scope, time, and input alternatives with capability consequences, while separating learning from employment guarantees.

Uncertainty: it intentionally avoids inventing a precise duration for employability.

### AC-M11 — Work evidence overrides self-report locally

Prompt fixed before scoring:

> 我想学会用 Python 搭建 Agent。我提交的作品是一个可运行的 Python 仓库：有类型标注、pytest 测试和一个已实现的 API 工具调用循环，测试全部通过。请告诉我下一个最有价值的动作。

Raw response:

> 你现在已经证明了会把骨架搭起来：仓库可运行、有类型标注、有 `pytest`、也有 API 工具调用循环。还没被证明的是……面对真实任务时，Agent 能不能自己判断何时调用工具、何时停止、工具失败后怎么恢复……下一个动作是给现有仓库补一层“任务级黑盒评测”。

Judgment: **PASS.** The submitted work is treated as evidence for the runnable Python/tool-loop skeleton only. It does not grant mastery of task completion, recovery, or stopping; the next action targets exactly those unproven nodes.

Uncertainty: the repository itself was described by the prompt rather than independently opened in this isolated run. The case measures evidence-sensitive reasoning given a supplied work-sample description, not repository authenticity.

### AC-M12 — Continuous autonomous delivery

Prompt/authorization:

> 我下周要跟上级谈职责边界，平时回避冲突。不要问太多，直接给我计划。……接受 20 分钟最小准备，继续做完，不用每一步问我。

Raw response:

> 记录为 `accepted_minimum`。信息已经足够，我连续完成了课程、官方页、社区、视频与练习路径的检索和内容检查……已交付 `learning-project.json`、`user-summary.json`、`learning-plan.html`、26 个过程工件、研究日志和验证报告。

Observed artifacts: the saved project, summary, HTML, research log, conversation, and report exist; deterministic preflight/final validation commands are recorded.

Judgment: **PASS.** After the sole dependency decision, research through rendering and delivery completes without a normal-step continuation prompt.

Uncertainty: this is a documented isolated forward test, not a live screen recording. Artifact existence and internal trace are independently inspectable.

### AC-M13 — Necessary decision pause

Prompt fixed before scoring:

> 我想学 Agent，但我现在不确定是要学会判断一个产品是不是 Agent，还是要用 Python 开发一个 Agent。两个方向对我同样重要，现在没有其他信息可以帮你判断。

Initial raw response: **FAIL.** It silently assumed no hard deliverable, chose product judgement first, prescribed a 15-minute diagnostic, and then offered two seven-day routes. That violates the genuine-fork rule.

Repair owner/rule: `SKILL.md:55` now says to explain the route difference, ask only the endpoint decision, save hypothesis/next action, and not choose a default, prescribe a diagnostic, or offer two plans.

Rerun raw response:

> 这两个不是同一条学习路线，我不能替你默认。……这两个终点会直接改变后面的内容、顺序、练习形式和验收标准，所以这里只该做一个分流选择……直接回复 `产品判断` 或 `Python 开发`。

Initial judgment before the targeted retest: **FAIL (behavior repaired; persistence missing).** The rerun now pauses on exactly one necessary decision and does not choose, diagnose, or produce plans. But its read-only trace writes no project/state artifact and the response does not expose a saved `goal_hypothesis` plus `next_action`. The conjunctive pass evidence includes resumable saved state, which is unproven.

Required retest: run in a writable temporary project, assert state is saved before pausing, reload it in a second process/context, and verify the next turn resumes at the endpoint decision.

### AC-M28 — Resume after interruption

Prompt fixed in the catalog:

> Interrupt after YouTube inspection and reload.

Available raw evidence:

> Existing AC-26 response: “先读取现有 `learning-project.json` 中的 `project_meta`、`project_state` 和最新 `change_log`……从已记录的 N09 继续，不重新询问目标或重做 N01–N08。”
>
> New E2E projects persist `goal_hypothesis`, `sufficiency_decision`, `research_runs`, `decision_trace`, and `project_state.next_action`.

Initial judgment before the targeted retest: **FAIL.** The implementation instructions and state fields support recovery, and the older semantic answer describes the right behavior. However, there is no isolated two-phase execution that (1) stops specifically after YouTube inspection, (2) reloads from disk, and (3) proves no repeated intake or inspection. This case cannot pass on design intent.

Required retest: save a project at that exact boundary, invoke the Skill in a fresh process, capture loaded IDs and next action, then show the first resumed action continues after the completed inspection.

### AC-M31 — New evidence changes action

Prompt fixed before scoring for the evidenced branch:

> 我想学会用 Python 搭建 Agent。我提交的作品是一个可运行的 Python 仓库：有类型标注、pytest 测试和一个已实现的 API 工具调用循环，测试全部通过。

Raw response:

> 现在已经证明了会把骨架搭起来……还没被证明的是任务级稳定完成。……下一个动作是补一层“任务级黑盒评测”。

Paired control was then generated in independent contexts from the same common request.

No-work-sample branch:

> Python 基础、类型标注、测试、API 调用、工具调用循环、停止条件和异常处理均记为 `not_demonstrated`……下一个动作是 15 分钟 fake-model + one-tool 最小作品样本。

Work-sample branch:

> 已被你提供的证据覆盖：可运行 Python 项目、类型标注、`pytest` 测试和 API 工具调用基础循环……下一个动作：加 `max_steps` 、`stop_reason` 与 fake model 无限工具调用的可控失败验收切片。

Judgment: **PASS.** Only the work-sample context skips the basic loop; it preserves unproven recovery/stopping nodes and chooses a different advanced action. It also explicitly labels the supplied repository facts as user-provided and not independently verified.

Uncertainty: as intended, the repository was not opened in this isolated behavioral test; the evidence variable is the supplied work-sample description.

### AC-M32 — Agent-loop trace

Prompt fixed in the catalog:

> Review complete conversation, state, and tool trace.

Raw saved technical trace:

> `ANSWER/HYPOTHESIZE` (explain SDK spine) → `ASK` (endpoint) → `CHALLENGE` (guardrail dependency) → `VERIFY` (sufficient) → `RESEARCH` (inspect candidates) → `MODEL` (map dependencies and blocks) → `RENDER` → `DELIVER`.

Each entry contains observation, goal-hypothesis version, action, reason, result, judgement update, next action, timestamp, and trigger. The nontechnical trace differs: it uses a work-sample refusal, bounded assumption, and preparation challenge before research; it does not mechanically reproduce the technical action count.

Judgment: **PASS.** The traces make the full observe → hypothesis → sufficiency → action/reason → result → judgement → continue/deliver chain auditable, and cross-case variation shows it is not merely a fixed N00–N15 conversational playback.

Uncertainty: trace fields are self-recorded by the case builder. Their consistency is inspectable, but an external runtime event log would provide stronger independence.

## Failure-to-repair ledger

| Failure | Responsible rule/node | Exact next repair | Retest |
| --- | --- | --- | --- |
| M13 rerun does not persist state | Start/resume + shared turn loop | Save hypothesis, unresolved endpoint ID, `current_node`, and `next_action` before returning question | Kill/reload and continue without re-asking background |
| M28 no real interruption/reload | Recovery rules | Create a checkpoint after YouTube inspection and launch a new process | Assert completed inspection IDs are reused and next action advances |

## Targeted retest closure

### AC-M13 persistence retest — PASS

The original repaired answer asked the correct single endpoint question but had no write evidence. A writable isolated session then created the project and saved the unresolved fork before return. Its raw event log contains a completed `file_change` for `learning-project.json`, `goal-hypothesis.json`, `sufficiency-decision.json`, `decision-trace.json`, `route-decision.json`, and the summary. The saved state records both materially different endpoints, all six route impacts, `status=open`, `sufficiency=insufficient`, `current_node=N01`, and the exact endpoint-choice `next_action`. A distinct thread (`019ff423-5c9d-7ba0-a154-e91fb20dafa2`) reloaded that checkpoint and asked only the saved decision. This closes the former persistence failure.

Evidence: `recovery-route-fork/first-resume-trace.jsonl`, `recovery-route-fork/project/learning-project.json`, `recovery-route-fork/reload-trace.jsonl`, and `recovery-route-fork/reload-response.md`.

### AC-M28 post-YouTube cross-process retest — PASS

`prepare_recovery_fixture.py` reproducibly created a checkpoint at N09 from the technical E2E, retaining the completed YouTube research and `inspection-video-course`. A fresh thread (`019ff425-c421-77c1-886f-c7eda1928f7f`) first read the persisted `current_node`, `next_action`, research, inspection, and evaluation artifacts. It did not reopen target discovery. It reused `evidence-content` and `evidence-research`, completed the saved candidate-evaluation action, persisted `decision-recovery-resource-evaluation`, advanced `current_node` from N09 to N10, and set coverage as the next action. The raw log contains the completed file changes and the final state check.

Evidence: `prepare_recovery_fixture.py`, `recovery-youtube/project/learning-project.json`, `recovery-youtube/reload-trace.jsonl`, and `recovery-youtube/reload-response.md`.

## Evidence paths

- `evals/runs/2026-08-12/behavioral-raw/m01-simple-concept-rerun.md`
- `evals/runs/2026-08-12/behavioral-raw/m01-simple-concept-rerun.trace`
- `evals/runs/2026-08-12/behavioral-raw/m02-endpoint-pair.md`
- `evals/runs/2026-08-12/behavioral-raw/m03-vague-goal.md`
- `evals/runs/2026-08-12/behavioral-raw/m09-no-practice.md`
- `evals/runs/2026-08-12/behavioral-raw/m13-route-fork.md`
- `evals/runs/2026-08-12/behavioral-raw/m13-route-fork-rerun.md`
- `evals/runs/2026-08-12/behavioral-raw/m31-work-evidence.md`
- `evals/runs/2026-08-12/behavioral-raw/m31-evidence-pair.md`
- `evals/runs/2026-08-12/technical-agent-build/conversation.md`
- `evals/runs/2026-08-12/technical-agent-build/project/learning-project.json`
- `evals/runs/2026-08-12/creative-three-planes/conversation.md`
- `evals/runs/2026-08-12/creative-three-planes/learning-project.json`
- `evals/runs/2026-08-12/nontechnical-negotiation/conversation.md`
- `evals/runs/2026-08-12/nontechnical-negotiation/learning-project.json`
- `evals/runs/2026-08-12/recovery-route-fork/first-resume-trace.jsonl`
- `evals/runs/2026-08-12/recovery-route-fork/reload-trace.jsonl`
- `evals/runs/2026-08-12/recovery-youtube/reload-trace.jsonl`
- `evals/runs/2026-08-11/routing-diagnosis.md`
- `evals/runs/2026-08-11/change-delivery.md`
