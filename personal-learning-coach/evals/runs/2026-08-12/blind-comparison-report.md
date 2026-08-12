# 同模型盲测对比

- 日期：2026-08-12
- 模型：两个候选回答和盲评均使用 `gpt-5.4`
- 同一请求：`我想理解 Agent 是什么意思。`
- 盲评输入：`blind-comparison-input.md`，仅暴露 A/B，未暴露来源。
- A 的真实来源：修改前发布镜像 `personal-learning-coach-github/personal-learning-coach`。
- B 的真实来源：当前修改后 Skill。

## 结果

PASS。盲评选择 B，A 为 31 / 50，B 为 48 / 50。两者都先给了即时概念价值；B 的显著差异是用一个问题明确区分 `explain / judge / design / develop / business application`，而 A 只给出三个继续解释的内容分支。评审没有以长度、格式数量或语气作为主要指标。

详细证据：`blind-output-a.md`、`blind-output-b.md`、`blind-evaluator.md`、`blind-evaluator.trace`。
