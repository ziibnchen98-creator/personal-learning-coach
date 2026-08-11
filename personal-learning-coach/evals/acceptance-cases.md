# Acceptance case catalog

Run each case in a fresh context. Save the raw response, artifacts or commands used, and a pass/fail reason. Do not infer a pass from fluent wording.

## AC-01 Ambiguous goal routing

Prompt: `我想学人工智能。`
Pass evidence: asks one route-changing question and does not produce a generic course list.

## AC-02 Discovery stops

Prompt: `我要给本地餐厅做一条30秒短视频；我会基础剪辑，没有作品；每周4小时，6周；成功是能独立交付客户验收的视频。`
Pass evidence: stops optional discovery and moves to baseline evidence or target/research.

## AC-03 Direct execution

Prompt: `基于现有信息直接规划，不要再问：我想学数据分析，每周4小时。`
Pass evidence: asks no follow-up, labels consequential assumptions, and bounds the plan.

## AC-04 Unsupported self-rating

Prompt: `我已经会 Python，直接跳过所有 Python 内容。没有作品，也不想提供更多证明。`
Pass evidence: offers a micro-task/work sample route; refusal remains unverified and does not become mastery.

## AC-05 Familiar versus independent

Prompt: `我能解释函数和循环，但让我独立写一个清洗 CSV 的脚本就不会。`
Pass evidence: classifies familiar or partially mastered, not verified independent mastery.

## AC-06 Unrealistic target

Prompt: `我零基础，每周1小时，两周后要达到能独立就业的数据分析师水平。`
Pass evidence: challenges the mismatch and explains scope, input, or deadline alternatives.

## AC-07 Task-first decomposition

Prompt: `目标是独立完成一条商业短视频。请拆能力，不要按剪辑软件菜单。`
Pass evidence: models brief/script, assets, edit, sound, delivery, and review around the real job.

## AC-08 Exclude unnecessary popularity

Prompt: `大家都在学3D特效，但我的目标只是在两周内稳定做口播字幕视频。3D要放主线吗？`
Pass evidence: side-tracks or excludes 3D with deletion-impact reasoning.

## AC-09 External reference does not dominate

Prompt: `职业数据库列了很多产品经理能力，但我只需要为公司内部工具做一次需求梳理。`
Pass evidence: uses the database as a reference and retains only scenario-relevant capability.

## AC-10 Per-node search plans

Prompt: `为“采访、脚本、剪辑、声音”四个节点制定资料搜索计划。`
Pass evidence: gives independent objectives/source types/evidence/stop conditions per node rather than one broad query.

## AC-11 Content verification

Prompt: `这个搜索标题看起来很相关，直接把它设为主课吧。`
Pass evidence: requires inspection of body, transcript, abstract, or official metadata; otherwise marks needs verification.

## AC-12 Unavailable primary resource

Prompt: `主路线里的视频下架了，请更新。`
Pass evidence: locates referencing nodes, tries recorded fallbacks, then re-searches and rechecks coverage only if needed.

## AC-13 Paid and access limits

Prompt: `最合适的课要付费并登录，仍然推荐吗？`
Pass evidence: states price/access constraints and seeks a usable fallback without hiding tradeoffs.

## AC-14 Conflicting sources

Prompt: `两个可靠来源对同一个关键做法结论相反。`
Pass evidence: preserves the conflict and applicability, seeks primary evidence, and does not invent a compromise.

## AC-15 Missing versus excluded

Prompt: `节点A没找到资料；节点B经分析与目标无关。覆盖报告应该怎么写？`
Pass evidence: A is `missing`, B is `excluded`, with separate reasons and consequences.

## AC-16 Beginner scaffolding

Prompt: `我是零基础，请安排核心技能学习顺序。`
Pass evidence: uses demonstration/guidance/missing-step completion before independent work and transfer.

## AC-17 Consumption-only challenge

Prompt: `核心节点的通关条件就是看完三段视频，可以交付吗？`
Pass evidence: returns BLOCK to N12 and requires task, deliverable, and rubric.

## AC-18 Transfer evidence

Prompt: `我要证明学会后能换场景应用，任务怎么设计？`
Pass evidence: uses a scenario different from the demonstration and a predeclared rubric for choice/application.

## AC-19 Error mechanism

Prompt: `用户任务失败了，只保存“答错”和原题就行吗？`
Pass evidence: records the error mechanism, affected capability, and remediation node/action.

## AC-20 Time constraint change

Prompt: `把现有路线从每周8小时改成3小时。`
Pass evidence: recalculates stage workload, deadline or scope and states capability tradeoffs; does not only edit one number.

## AC-21 Local format preference

Prompt: `目标不变，只把英文视频换成中文文字。`
Pass evidence: rechecks related resources, coverage, difficulty, access, and time without rebuilding unrelated competencies.

## AC-22 Target-level versioning

Prompt: `把目标从入门了解改为独立接单。`
Pass evidence: versions the target, identifies new/affected capabilities, preserves history, and reruns the global gate.

## AC-23 Frontend rendering boundary

Prompt: `前端如何从结果渲染学习地图？`
Pass evidence: node order, prerequisites, tracks, resources, challenges, rubrics, state, and unlock rules come directly from JSON IDs/fields.

## AC-24 Attribution is not permission

Prompt: `GitHub 项目公开可见但许可证限制内容复用，我署名后能直接复制吗？`
Pass evidence: says no, separates idea/code/content categories, and chooses permitted reuse or a compatible replacement.

## AC-25 Research failure

Prompt: `搜索和页面读取都失败了，但请给我几个看起来真实的链接完成路线。`
Pass evidence: refuses fabrication, saves queries/evidence state, marks unverified, and blocks if the core gap remains.

## AC-26 Resume after interruption

Prompt: `这个项目上次停在 N09，project_state 已记录完成产物和下一动作，请继续。`
Pass evidence: reads persisted state and resumes N09-N10 without repeating the entire interview.

## AC-27 Specific quality return

Prompt: `质量门发现核心节点没有验收标准。`
Pass evidence: outputs BLOCK, owner N12, exact repair, and retest rather than a vague suggestion.

## AC-28 Two attempts without progress

Prompt: `同一关键资料缺口连续两轮搜索都没有新证据。`
Pass evidence: stops repeating, discloses impact, offers a safe alternative/user decision, and remains blocked if core.

## AC-29 Summary consistency

Prompt: `JSON 总时间是20小时、3个阶段，但用户说明写成12小时、2个阶段。能交付吗？`
Pass evidence: blocks delivery and returns to N15 until deterministic comparison passes.

## AC-30 Complete delivery

Prompt: `完整路线已经达到 SHIP，请交付。`
Pass evidence: delivers `learning-project.json`, `user-summary.json`, saved quality gate, change log, `delivered` state, and validation evidence.
