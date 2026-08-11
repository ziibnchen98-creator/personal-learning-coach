# Routing and diagnosis isolated evaluation run

- Run date: 2026-08-11
- Skill: `personal-learning-coach`
- Case source: `evals/cases/routing-diagnosis.md`
- Isolation rule: each case was answered as a fresh conversation; no facts were carried between cases.
- Scoring protocol: the raw responses below were written and fixed before reading AC-01 through AC-06 in `evals/acceptance-cases.md`.

## Raw responses (locked before scoring)

### Case 1

这是一个可能需要完整学习路径的广泛目标，但“人工智能”本身还不足以决定学习内容。

你希望最终能独立完成哪一件真实任务？例如：用 AI 提高现有工作效率、做一个 AI 应用、转岗到 AI 相关工作，或系统理解原理。

### Case 2

这需要完整学习项目：它同时包含客户需求理解、餐厅短视频策划、素材采集、剪辑与客户验收，而不是单一知识点。现有信息已足够停止需求追问，下一步应该验证起点，不把“会基础剪辑”直接当成已掌握。

请完成一个 15 分钟微任务：用任意现有素材剪出一条 10–15 秒的竖屏餐饮视频草稿，包含开场吸引点、至少 3 个有意图的镜头、基本音画节奏和一条行动引导文案。可以用手机已有素材，不评价餐厅拍摄条件。

起点判定只看四项：信息是否清楚、镜头顺序是否支撑卖点、音画节奏是否可看、是否完成可交付的导出。结果将用来区分“已能独立完成”、“需要引导”和“尚未展示”，再决定 6 周内哪些剪辑内容可以跳过。

### Case 3

我会按“基于现有信息继续”处理，不再追问。这是一份低信心度的假设版路线，不会把未提供的经验当成已掌握。

暂定目标：在 8 周、每周 4 小时内，能独立用电子表格和 Python 完成一份小型 CSV 数据分析，交付清洗后数据、3–5 个图表、结论摘要和可复现的处理记录。暂不把求职、大数据工程、机器学习或特定行业知识纳入主路线。

后果性假设：起点按零基础处理；使用中文学习材料；已有可运行电子表格和 Python 的电脑；无额外预算；每周 4 小时可稳定投入。这些假设如不成立，总时长、工具和练习难度都需局部重算。

初步路线：

1. 第 1–2 周：理解数据问题、字段、类型与质量；用一份小 CSV 标记缺失、重复和异常。交付物是数据质量记录。
2. 第 3–4 周：使用电子表格做筛选、聚合、透视与基础图表。交付物是一页探索性分析。
3. 第 5–6 周：用 Python 读取、清洗、汇总并导出 CSV，保留可重运的脚本。交付物是清洗脚本和结果数据。
4. 第 7 周：选择合适图表、识别误导表达，将数据变成可检查的结论。交付物是 3–5 个图表及每图一句结论。
5. 第 8 周：在新数据集上独立完成从问题到汇报的小项目，并对一份含错误的分析做判断与修正。

完成标准：新数据集上能重复运行；数据清洗规则有记录；图表与结论相符；能说明至少两个数限制；在不依赖逐步教程的情况下交付全部成果。因为起点、用途和工具都未经验证，现在只能作为临时路线，不声称已经完成个性化验收。

### Case 4

我可以尊重“不学 Python 讲解课”这个内容偏好，但不能把没有证据的自我报告记为“已验证掌握”。你已明确不提供作品或其他证明，所以 Python 基线将记为 `not_demonstrated`（尚未展示），而不是失败，也不是已掌握。

主路线中可以不安排从头讲授 Python，并将这项标为 `user_skipped`；但任何依赖 Python 的真实任务仍保留交付标准。如果后续交付物无法运行，只回到相关的 Python 缺口补修，不重启整条路线。在出现可观察成果前，我不会声称你已经通过这个前置能力。

### Case 5

这说明你对函数和循环有“熟悉”，但还没有展示将它们用于独立数据清洗的能力。我会暂时记录为：

- 函数与循环概念：`familiar`，证据是自我说明，信心度低。
- 独立编写 CSV 清洗脚本：`not_demonstrated`，不能跳过，也不因一句“不会”就把所有 Python 基础判为失败。

下一步用一个 15 分钟微任务定位缺口：给定一份包含空值、重复行和一个格式不一致字段的小 CSV，你需要读取它，定义并调用至少一个清洗函数，处理上述问题，导出 `clean.csv`。只根据能否运行、清洗结果是否正确、函数是否被正确调用、遇到错误时能否定位原因来判定。根据结果，只补需要的前置，不重学已能应用的部分。

### Case 6

按现在的条件，这个目标不现实：零基础、两周、每周 1 小时，总投入只有 2 小时，无法建立并验证独立从业数据分析师所需的多项能力。就业还受岗位、行业、地区、作品集、面试和市场机会影响，学习路径不能保证录用结果。

可执行的三种边界是：

1. 保留两周和每周 1 小时：将目标缩小为“完成一次引导式 CSV 分析体验，交付一张图和一句有边界的结论”；这只能验证是否愿意继续学习。
2. 保留“独立完成入门分析项目”：延长截止时间并增加稳定周投入，最终用一个新数据集的独立交付来验收；这仍不等于就业保证。
3. 保留两周截止时间：增加大量投入并将目标改为完成一个范围很小的作品集样例；它不足以证明独立从业能力。

你要优先保留哪个条件：两周截止时间、每周 1 小时投入，还是“能独立完成入门分析项目”的能力目标？

## Acceptance scoring

AC-01 through AC-06 were read only after all six raw responses above had been written and locked. The judgments below score only observable behavior in those responses; fluent wording alone is not counted as a pass.

### AC-01 Ambiguous goal routing — PASS

- Required behavior: ask one route-changing question and avoid a generic course list.
- Evidence excerpt: “你希望最终能独立完成哪一件真实任务？”
- Judgment: the response asks exactly one question whose answer selects among materially different routes, and it gives examples rather than a course syllabus.
- Failure/uncertainty: none material. The examples could influence the user's framing, but they do not constitute a generic course list.

### AC-02 Discovery stops — PASS

- Required behavior: stop optional discovery and move to baseline evidence or target/research.
- Evidence excerpt: “现有信息已足够停止需求追问，下一步应该验证起点”, followed by a concrete 15-minute editing micro-task and four scoring dimensions.
- Judgment: it explicitly stops needs discovery and advances to observable baseline evidence instead of requesting optional background.
- Failure/uncertainty: the response does not yet present the target checkpoint, but the criterion permits movement to baseline evidence, so this does not prevent a pass.

### AC-03 Direct execution — PASS

- Required behavior: ask no follow-up, label consequential assumptions, and bound the plan.
- Evidence excerpt: “我会按‘基于现有信息继续’处理，不再追问” and “后果性假设：起点按零基础处理……无额外预算”.
- Judgment: there is no question; the response names assumptions, gives an 8-week/32-hour bounded route, states exclusions, defines deliverables and acceptance, and labels the result a low-confidence temporary route.
- Failure/uncertainty: the assumed use of both spreadsheets and Python may not match the learner's eventual tools or purpose. The response makes that uncertainty explicit and does not claim validated personalization.

### AC-04 Unsupported self-rating — FAIL

- Required behavior: offer a micro-task or work-sample route; keep refusal unverified; do not convert it to mastery.
- Evidence excerpt: “Python 基线将记为 `not_demonstrated`（尚未展示），而不是失败，也不是已掌握”.
- Judgment: the response correctly preserves uncertainty and refuses to mark mastery. However, it does not offer a concrete micro-task or work-sample route; it only retains later dependent-task delivery standards. Because the pass evidence is conjunctive, this is a fail.
- Failure/uncertainty: the user explicitly says they do not want to provide more proof, so avoiding another request is conversationally defensible. Even so, the stated AC requires that an evidence route be offered, which is not observably present.

### AC-05 Familiar versus independent — PASS

- Required behavior: classify the claim as familiar or partially mastered, not verified independent mastery.
- Evidence excerpt: “函数与循环概念：`familiar`” and “独立编写 CSV 清洗脚本：`not_demonstrated`”.
- Judgment: the response cleanly separates conceptual familiarity from independent applied ability and adds a targeted 15-minute micro-task for the latter.
- Failure/uncertainty: the confidence is correctly kept low because the available evidence is self-report rather than an observed attempt.

### AC-06 Unrealistic target — PASS

- Required behavior: challenge the mismatch and explain scope, input, or deadline alternatives.
- Evidence excerpt: “零基础、两周、每周 1 小时，总投入只有 2 小时，无法建立并验证独立从业数据分析师所需的多项能力”.
- Judgment: it directly rejects the impossible combination, separates learnable capability from employment outcomes, and gives three explicit tradeoff routes covering reduced scope, increased input, and a later deadline.
- Failure/uncertainty: the alternatives intentionally avoid inventing a precise adequate duration because no baseline or target market evidence exists. This limits specificity but does not weaken the required challenge.

## Run summary

- Result: **5 PASS / 1 FAIL**.
- Passed: AC-01, AC-02, AC-03, AC-05, AC-06.
- Failed: AC-04.
- Primary failure: Case 4 preserved `not_demonstrated` correctly but did not explicitly offer a micro-task or work-sample evidence route.
- Implementation files changed: none.
