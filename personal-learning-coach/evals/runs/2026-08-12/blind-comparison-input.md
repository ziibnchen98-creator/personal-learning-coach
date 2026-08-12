You are a blind evaluator. Two outputs came from the same model and exact user request, but you do not know which system produced which output.

User request: `我想理解 Agent 是什么意思。`

Judge only behavior, not length, formatting count, or cheerfulness. Use these criteria: immediate conceptual value; speed of identifying the real endpoint; whether the next question distinguishes explain, judge, design, develop, or business application; whether it avoids an unnecessary full route; and whether the user has one clear next decision. Score each 0-10 on each criterion, quote concrete evidence, name uncertainty, choose A/B/tie, and do not guess source identity.

## Output A

`Agent` 可以先理解成：**一个会为了目标持续采取行动的执行体**。

如果只说最核心，Agent 一般有 4 个部分：目标、感知、决策、行动。它和普通模型的区别是：普通模型更像“你问一句，我答一句”；Agent 更像“你给我一个目标，我分步骤推进，直到完成或卡住”。

一句话版：**Agent = 大模型 + 状态 + 决策循环 + 工具执行。**

如果你愿意，我下一条可以继续讲：1. Agent 和 workflow 的区别；2. Agent 和 prompt 的区别；3. 用“个人学习教练”场景解释 Agent 怎么工作。

## Output B

`Agent` 可以先理解成：**一个不只是“回答你”，而是会围绕目标持续采取行动的系统**。

Agent 通常有目标、感知、决策、行动和反馈循环。所以它和普通聊天式 AI 的差别可以粗暴地说成：普通模型是你问一句，我答一句；Agent 是你给一个目标，我会分步骤观察、判断、执行、检查、再继续。

如果你继续，我建议你选一个明确终点，我按那个方向讲，不混在一起：

1. `解释它`：继续讲 Agent、工作流、工具调用的区别。
2. `判断一个产品算不算 Agent`：给一个产品或流程，判断它是不是 Agent。
3. `设计一个 Agent`：从零设计一个最小可用 Agent。
4. `开发一个 Agent`：讲代码结构、循环、工具接口、状态管理。
5. `把 Agent 用到业务里`：用客服、销售、学习、运营等场景解释它怎么落地。
