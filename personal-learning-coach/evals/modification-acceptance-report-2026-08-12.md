# 修改验收报告

## 结论

PASS。

- 新增硬性门：MB-01 至 MB-27，27 / 27 通过，失败编号为空。
- 修改验收得分：95.0 / 100；前七维均高于各自满分的 80%。
- 新增强制用例：AC-M01 至 AC-M32，32 / 32 通过。
- 原标准回归：AC-01 至 AC-30，30 / 30 通过。
- 自动化回归：58 / 58 通过；技术、创作、非技术三个最终 E2E 全部通过。
- 确定性页面门：JSON、用户摘要、HTML 字节与内嵌 manifest 一致。
- 安装门：开发与安装目录差异为 0；安装后全新上下文真实任务已自主运行到页面交付并通过父会话独立校验。

## 新增硬性门

| 硬性门 | 结果 | 主要证据 |
| --- | --- | --- |
| MB-01–MB-10 目标、提问、依赖与自主推进 | 10 / 10 PASS | `runs/2026-08-12/behavioral-agent-cases.md`；M13 真实暂停与恢复轨迹 |
| MB-11–MB-18 真实研究、内容检查、备用与时间表 | 8 / 8 PASS | 三个 E2E 的 `research_runs`、`inspection_evidence`、`schedule_blocks`；M29 原始 `web_search` 轨迹 |
| MB-19–MB-22 页面交付与一致性 | 4 / 4 PASS | `render_learning_plan.py`、`validate_project.py`、三个 `learning-plan.html` 最终校验 |
| MB-23 GitHub 与许可证 | PASS | `references/github-borrowing-review.md` |
| MB-24–MB-27 真执行、恢复、动态动作和追踪 | 4 / 4 PASS | M27/M28/M29 原始轨迹；三 E2E `decision_trace`；安装后新上下文轨迹 |

失败编号：无。硬性门的实现约束与自动检查亦见 `references/quality-gates.md`和 `evals/test_scripts.py`。

## 修改维度评分

| 维度 | 得分 | 百分比 | 主要扣分或风险 |
| --- | ---: | ---: | --- |
| 主动理解与目标假设 | 13 / 14 | 92.9% | 安装后案例没有学习者现成作品，起点依然是明示假设 |
| 提问质量与充分性判断 | 13 / 14 | 92.9% | 语义评审仍需隔离用例，不能只由 schema 代替 |
| 依赖发现与专业纠偏 | 13 / 14 | 92.9% | 创作域用例已覆盖知情跳过，但仍需按领域复核依赖语义 |
| Agent 自主推进 | 13 / 14 | 92.9% | 外部网页响应时间可变，不属于内部停顿 |
| 真实资料研究与筛选 | 19 / 20 | 95.0% | 历史 E2E 日志有编辑摘要；已用 M29 和安装触发的原始搜索事件交叉验证 |
| 资料排期与学习动作 | 10 / 10 | 100% | 时长是可核对估算，不是学习者实测耗时 |
| 页面交付与数据一致性 | 10 / 10 | 100% | 页面是确定性渲染器，未担任学习逻辑推理 |
| 状态、恢复与可追溯 | 4 / 4 | 100% | M13 与 M28 初次失败已保留，修复后用独立进程重试 |
| **总分** | **95 / 100** | **95.0%** | 通过线 88 |

## 新增强制用例

AC-M01 至 AC-M32：32 / 32 PASS。逐案状态、证据路径、实际发现和不确定性全部保存在 `evals/modification-acceptance-results.json`。

| 用例组 | 结果 | 核心证据 |
| --- | --- | --- |
| AC-M01–M13 | 13 / 13 PASS | `runs/2026-08-12/behavioral-agent-cases.md`、配对端点回答、路由分叉跨进程恢复 |
| AC-M14–M20 | 7 / 7 PASS | GitHub 借鉴审查、三域研究记录、原始搜索轨迹、主资料备用 |
| AC-M21–M27 | 7 / 7 PASS | schedule artifacts、三个 HTML、确定性渲染与篡改负测试、M29 原始研究轨迹 |
| AC-M28–M32 | 5 / 5 PASS | 中断恢复、无资料 BLOCK、三领域 E2E、新证据配对、Agent-loop 迹线 |

精确的每案不确定性没有在此表中抹去；它们与对应 PASS 证据在上述 JSON 中逐条并列。

## 原标准回归

- AC-01 至 AC-30：30 / 30 PASS，逐案索引见 `evals/acceptance-results.json`。
- 原完整报告：`evals/acceptance-report-2026-08-11.md`。
- 当前安装副本回归：`python3 evals/run_all.py` 返回 Skill valid、58 / 58 单测通过和三个 E2E 最终交付 PASS。

## 真实研究证据

- 技术域：`runs/2026-08-12/technical-agent-build/`，包含官方文档、GitHub、YouTube、课程和社区发现，完成 5 项主选资料的内容级检查。
- 创作域：`runs/2026-08-12/creative-three-planes/`，实查 Proko 课程正文/作业、官方 YouTube、社区发现和练习，拒绝不符合时间/价格约束的长课。
- 非技术域：`runs/2026-08-12/nontechnical-negotiation/`，分开官方课程、清单、角色扮演和社区发现；YouTube 搜索失败被保留并切换合法官方文稿备选。
- 反伪造证据：`runs/2026-08-12/m29-blocked-project/initial-trace.jsonl`保存真实 `web_search` 事件；虚构 API 多通道仍无合格核心资料时，项目保持 `blocked` 且不生成 HTML。
- 安装后新触发：`/Users/chenzibin/Desktop/Workbench/30_skills 技能/personal-learning-coach-installed-trigger/raw-trace.jsonl`，13 次已完成实时搜索，5 次研究运行，8 项内容检查，8 项资料映射到 4 个时间块。

## 页面验证

三个领域 E2E 与安装后新触发都存在可直接打开的 `learning-plan.html`。最终 validator 从同一份 JSON 和 summary 重算 HTML，进行 UTF-8 字节相等比较，并核对内嵌 manifest。资源 URL 仅允许 `http/https`，负测试已证明 `javascript:` 不会被渲染或放行。

## 端到端案例

| 领域 | 案例 | 结果 |
| --- | --- | --- |
| 技术 | 理解并搭建 Agent | PASS；研究、内容检查、3 个时间块/9 小时、HTML 最终门通过 |
| 创作 | 三大面与知情排除五大调 | PASS；`user_skipped` 与能力边界/任务/验收收缩一致，2 个时间块/6 小时 |
| 非技术 | 谈判和对话练习 | PASS；非编程渠道、角色扮演、失败备选和 HTML 最终门通过 |

另有一个安装后全新非技术任务，从单次完整请求自主运行到反馈谈话学习页面交付，见 `/Users/chenzibin/Desktop/Workbench/30_skills 技能/personal-learning-coach-installed-trigger/run-report.md`。

## 对比验收

修改前后使用相同 `gpt-5.4` 和相同请求，评审者仅看到 A/B。盲评选择修改后的 B：A 31 / 50，B 48 / 50。差异来自真实终点路由和下一决策清晰度，不是回答长度或格式。证据见 `runs/2026-08-12/blind-comparison-report.md`。

## 最严重问题

严格审查初期的最严重问题属于 MF20/MF23：早期 validator 能接受过于空洞的研究/内容检查证据，且 E2E 曾把多个 AC-M 绑定到同一条泛化证据。

- 责任文件：`scripts/validate_project.py`、`evals/test_scripts.py`、三个 E2E `modification_gate`。
- 修复：禁止 placeholder/保留域/危险 URL；要求有实质内容的 observation、locator、run/result 关系和每步 trace evidence；项目只声明有实际证据的适用 AC-M。
- 复验：新增 placeholder、metadata-only、空 coverage、无 evidence trace、`javascript:`、时间块乱序等负测试；58 / 58 全通过，并用 M29 和安装后原始轨迹做反伪造交叉检查。

M13/M28 的首轮恢复证据不足曾严格记为 FAIL，没有用文字承诺改写成通过。补上持久化 checkpoint 和新进程 reload 后才将它们更新为 PASS，原失败和修复记录均保留在 `behavioral-agent-cases.md`。

## 安装验证

- 开发目录：`/Users/chenzibin/Desktop/Workbench/30_skills 技能/personal-learning-coach`。
- 安装目录：`/Users/chenzibin/.codex/skills/personal-learning-coach`。
- 同步后 `diff -qr` 返回 0 条差异。
- 安装目录内运行 `python3 evals/run_all.py`：Skill valid，58 / 58，三个 E2E final PASS。
- 安装后真实触发：从空目录启动会话 `019ff441-f245-7db0-b299-f46806635f9d`，明确读取安装副本，进行实时搜索，从首次预检的 2 个问题修复到 `delivered`。
- 父会话独立复验：`PASS (final delivery)`；8 项资料、5 次研究、8 项内容检查、4 个时间块、12 小时、26 / 26 artifacts。

本报告没有使用 `CONDITIONAL PASS`，也没有把计划、模拟回答或自报状态当作最终完成。
