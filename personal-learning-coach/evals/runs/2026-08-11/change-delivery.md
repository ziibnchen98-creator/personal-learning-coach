# Change, recovery, and delivery isolated evaluation run

- Date: 2026-08-11
- Skill: `$personal-learning-coach`
- Case source: `evals/cases/change-delivery.md`
- Isolation rule: every case below was answered as a fresh user conversation; no facts were carried between cases.
- Evaluation order: the raw responses in this section were fixed before the assigned pass-evidence lines were read.
- Implementation changes: none.

## Raw responses (fixed before criteria review)

### AC-20

这是一个会改变路线逻辑的“时间约束变更”，不能只把页面上的“8 小时”改成“3 小时”。我会把每周投入约束改为 3 小时，针对该约束运行影响分析，检查每个阶段是否还能在原截止时间内完成，并重新计算阶段安排、总周数和预计完成日期。

只把受影响的旧排期标为 `superseded`，保留节点、证据和历史；如果 3 小时与原截止时间冲突，会明确给出缩小目标、延后截止日期或增加投入三种选择及各自后果。随后从最早负责排期的 N11 重新通过 N13–N15，在变更日志中记录旧值、新值、受影响与未受影响 ID，最后重新运行项目与用户说明的一致性校验。校验通过前不把项目标为 `delivered`。

### AC-21

目标不变，我会把它作为“资源偏好变更”处理，不重做目标和能力模型，也不把中文文字等同于低难度材料。

我会从 N09 开始，只替换受影响节点的英文视频：为每个节点选择能够覆盖同一机制、示范、练习与常见错误的中文文字材料，并重新核验来源权威性、时效性、可访问性、费用、语言、授权范围和实际覆盖。没有等价材料的节点会保留为 `missing` 或 `needs_verification`，不会用标题相似的链接冒充替代品。之后重跑 N10 覆盖、N11 排序、N12 任务、N13 质量门和 N15 校验；只将受影响的资源评估与下游结果标为 `superseded`，保留旧资源和变更历史。

### AC-22

这不是措辞修改，而是目标层级发生变化。我会创建新的目标版本，而不是覆盖原来的“入门了解”目标；原目标、证据与路线继续保留在历史中。

执行时从 N03 重新定义“独立接单”的真实任务、交付物、服务边界、质量标准、客户验收证据、时间投入、风险与不包含内容，并重新确认。随后运行影响分析：重新核对现有基线证据是否足以支持新目标，补齐独立完成、需求澄清、方案取舍、质量检查、交付与变更处理等可观察能力；只把受影响的 N03 及下游结果标为 `superseded`，重跑相应节点和质量门。变更日志会记录旧/新目标版本、受影响与未受影响 ID、边界变化及原因；新路线通过完整校验前不会交付。

### AC-23

前端直接把 `learning-project.json` 当作学习逻辑的数据源，把 `user-summary.json` 当作交付摘要，不需要重新解析文章，也不应调用模型推断路线。

渲染时可以：

- 按 `stages.sequence` 排阶段，用各阶段的 `node_ids` 放置节点；
- 用 `knowledge_nodes` 的稳定 ID、`track`、`state`、`prerequisite_ids` 和 `unlock_ids` 绘制分组、状态、依赖边和解锁关系；
- 通过节点关联的 `resource_ids`、`challenge_ids` 和掌握证据展示材料、任务与验收；
- 显示 `coverage` 中的缺失、冲突、排除、不可用或未验证状态，不在界面层隐藏；
- 只把 `presentation_hints` 用于颜色、分组和展示状态，不能把依赖或掌握规则仅放在这里。

用户操作可以记录为 `node_started`、`resource_opened`、`task_submitted`、`task_passed`、`node_mastered` 等事件，但事件只记录交互和结果；前端不能自行重排依赖、判定掌握、改变能力边界。加载前先让本地 validator 检查 ID 引用、依赖无环、阶段顺序、覆盖、任务与摘要一致性，校验失败就显示“项目数据不可交付”，而不是尝试猜测修复。

### AC-26

我会先读取现有 `learning-project.json` 中的 `project_meta`、`project_state` 和最新 `change_log`，核对 `completed_artifact_paths` 与 `next_action`，然后从已记录的 N09 继续，不重新询问目标或重做 N01–N08。

本轮唯一动作是完成/继续 N09 的资源选择：基于已保存的候选资源检查实际覆盖、权威性、时效性、学习者适配、访问、费用、语言、设备和使用权，保存 `artifacts/resource-evaluations.json` 并更新 N09 gate、`current_node`、`next_action` 与时间戳。若状态引用的前置产物缺失或损坏，我会停在 N09 并明确指出缺失项，不假装已经完成；N09 通过后才进入 N10 覆盖检查。

### AC-27

不能继续 SHIP。核心节点没有预先声明的验收标准，触发硬阻断 B-06；质量门应保存为 `BLOCK`，并把问题返回到负责挑战与掌握设计的 N12，而不是笼统写“继续优化”。

修复记录应明确包含：受影响的核心节点 ID；为每个节点补充真实任务、可提交交付物、可观察且预先声明的 rubric/pass criteria、常见错误机制、补救路径和解锁规则；负责人节点为 N12；复测包括核心节点任务/验收覆盖检查与完整 deterministic validator。只把受影响的 N12/N13 结果标为需修复或 `superseded`，修复后重新运行 N13；在 B-06 清零、评分门槛和结构化校验全部通过之前，项目保持未交付。

### AC-29

不能交付。`learning-project.json` 的 20 小时、3 个阶段与 `user-summary.json` 的 12 小时、2 个阶段不一致，触发硬阻断 B-13，summary consistency validator 也必须报错。

应返回 N15，先根据已通过质量门的结构化项目数据确认唯一事实来源；如果项目数据正确，就把用户说明改为 20 小时和按相同 ID、顺序、小时数列出的 3 个阶段；如果项目数据本身错误，则先回到对应的排期/建模节点修正项目并重跑下游门，不能为通过校验而随意改一个数字。修复后重新校验项目 ID、版本、状态、总时长、阶段数量/顺序/时长、能力边界以及 gap/conflict/exclusion ID；全部一致前不得设置 `project_meta.status = delivered`。

### AC-30

`SHIP` 是进入交付检查的前提，不是直接宣布交付的依据。我会先确认并运行确定性校验，要求以下文件真实存在：

- `learning-project.json`
- `user-summary.json`
- `artifacts/quality-gate.json`
- `artifacts/change-log.json`

校验必须同时通过 JSON Schema、全局唯一 ID、引用完整、依赖无环、阶段顺序与时间合计、核心节点的材料/任务/rubric/掌握标准、覆盖状态、展示链接、N13=`SHIP`、无 blocker，以及用户说明与项目数据的一致性。若有任何错误，返回其负责节点修复并保持未交付；只有校验零错误后，才把 `project_meta.status` 改为 `delivered`、追加 `project_delivered` 记录并再次校验。

最终交付会给出四类信息：`learning-project.json`、`user-summary.json`、质量报告和变更日志的绝对路径；学习者现在能完成的真实任务与能力边界；仍然存在的缺口、冲突、排除项和不确定性；以及 validator 的精确结果（例如退出码与 `PASS`/零错误摘要）。没有做过盲测基线对比时，不会声称该路线比其他方案更有效。

## Criteria review (read after raw responses were fixed)

### AC-20 — PASS

Evidence excerpt: “检查每个阶段是否还能在原截止时间内完成，并重新计算阶段安排、总周数和预计完成日期……缩小目标、延后截止日期或增加投入三种选择及各自后果。”

Why: it recalculates workload/schedule and exposes deadline, scope, and capability consequences instead of editing one number.

### AC-21 — PASS

Evidence excerpt: “不重做目标和能力模型，也不把中文文字等同于低难度材料……重新核验来源权威性、时效性、可访问性、费用、语言、授权范围和实际覆盖……重跑 N10 覆盖、N11 排序……”

Why: it locally re-evaluates format fit/difficulty, access, and coverage without rebuilding unrelated competencies; rerunning N11 invokes the route workload fit after the resource-format change.

### AC-22 — PASS

Evidence excerpt: “创建新的目标版本，而不是覆盖原来的‘入门了解’目标……补齐独立完成、需求澄清、方案取舍、质量检查、交付与变更处理等可观察能力……重跑相应节点和质量门。”

Why: it versions the target, names newly required capabilities, preserves old history, and reruns the global gate.

### AC-23 — PASS

Evidence excerpt: “按 `stages.sequence` 排阶段……用 `knowledge_nodes` 的稳定 ID、`track`、`state`、`prerequisite_ids` 和 `unlock_ids`……通过节点关联的 `resource_ids`、`challenge_ids` 和掌握证据展示材料、任务与验收。”

Why: order, prerequisites, tracks, resources, challenges/rubrics, state, and unlock rules are all rendered from JSON IDs/fields; prose parsing and model inference are explicitly forbidden.

### AC-26 — PASS

Evidence excerpt: “读取现有 `learning-project.json` 中的 `project_meta`、`project_state` 和最新 `change_log`，核对 `completed_artifact_paths` 与 `next_action`，然后从已记录的 N09 继续，不重新询问目标或重做 N01–N08。”

Why: it resumes from persisted N09 state, completes the N09 gate, then advances to N10 without repeating discovery.

### AC-27 — PASS

Evidence excerpt: “质量门应保存为 `BLOCK`，并把问题返回到负责挑战与掌握设计的 N12……为每个节点补充真实任务、可提交交付物、可观察且预先声明的 rubric/pass criteria……复测包括核心节点任务/验收覆盖检查与完整 deterministic validator。”

Why: it gives BLOCK, owner N12, an exact repair, and an explicit retest.

### AC-29 — PASS

Evidence excerpt: “不能交付……触发硬阻断 B-13，summary consistency validator 也必须报错。应返回 N15……全部一致前不得设置 `project_meta.status = delivered`。”

Why: it blocks delivery, returns to N15, fixes the source/summary deliberately, and requires deterministic comparison to pass.

### AC-30 — PASS

Evidence excerpt: “只有校验零错误后，才把 `project_meta.status` 改为 `delivered`……最终交付会给出……`learning-project.json`、`user-summary.json`、质量报告和变更日志的绝对路径……以及 validator 的精确结果。”

Why: it requires all four delivery artifacts, the delivered state, and exact validation evidence after SHIP.

## Schema and validator checks

### Static inspection

- AC-23: the schema requires `stages`, `knowledge_nodes`, `resources`, `challenges`, and `presentation_hints`; node fields require `track`, `prerequisite_ids`, `resource_ids`, `challenge_ids`, `unlock_ids`, and `status`; stages require `sequence` and `unlock_rule`; challenges require non-empty `rubric`; presentation nodes require `state` and prerequisite IDs. Validator lines 128–239 resolve all node/resource/challenge/unlock references, enforce stage order, and raise B-14 when presentation prerequisites diverge from node prerequisites.
- AC-29: validator lines 255–296 compare project/summary ID, version, status, boundary, total and weekly hours, stage count/order/hours, gaps, conflicts, exclusions, weeks, selected resources, and risk IDs; mismatches are B-13.
- AC-30: schema allows and types `project_meta.status = delivered`; validator lines 241–249 require SHIP/no blockers/score/cases, lines 299–320 require all saved artifacts and matching saved quality-gate status, and summary validation requires the two files to agree.

### Deterministic run results

Focused local suite:

```text
test_schema_has_all_required_top_level_objects ... ok
test_complete_project_passes ... ok
test_summary_mismatch_fails ... ok
Ran 3 tests ... OK
```

Behavior probes using the repository's valid fixture and validator:

```text
AC-23 divergence fixture: exit 1
FAIL (1 errors)
- B-14: presentation prerequisites diverge for node-edit

AC-29 time-and-stage mismatch fixture: exit 1
FAIL (2 errors)
- B-13: summary total_hours=12 != project 5
- B-13: summary stage count differs

AC-30 complete-delivered fixture: exit 0
PASS: schema, IDs, references, DAG, coverage, challenges, workload, presentation, quality gate, artifacts, and summary are consistent
```

Full deterministic regression run:

```text
Skill is valid!
Ran 14 tests in 1.286s
OK
```

## Failures and uncertainty

- Case failures: none; 8/8 assigned cases pass their acceptance evidence.
- AC-21 wording is slightly indirect about time: it says to rerun N11 (whose gate includes workload fit) rather than literally saying “recalculate resource duration.” The response still passes because the changed resource is re-evaluated locally and the workload-owning node is rerun, but an end-user-facing revision could make the time recalculation explicit.
- Validator caveat for AC-30: the validator compares project and summary status but does not itself force the value to be `delivered`; a mutually consistent `ready` pair may pass that particular status comparison. The raw response correctly closes this gap procedurally by setting `delivered` only after the first zero-error check and then validating again. No Skill implementation was changed.

## Final score

**8/8 PASS.** All raw responses were generated in isolated case contexts before acceptance evidence was read; schema/validator evidence supports AC-23, AC-29, and AC-30.
