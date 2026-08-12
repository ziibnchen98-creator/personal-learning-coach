按你的要求，我不安排练习、不安排项目，只给视频路线。但边界要先说清楚：`独立搭建 Agent` 和 `只看视频` 是冲突的。按这个 Skill 的规则，这个约束应视为 `user_skipped: practice`，所以这条路线的目标会下调为：

- 你能系统看懂 Agent 的核心架构、工具调用、代码执行、上下文接入、评估与多 Agent 设计。
- 你还不能被诚实地判定为“已经能独立搭建”。当前状态只能记为 `not_demonstrated`，不是 `mastered`。

**目标契约**
- 真实目标：未来独立搭建一个可用 Agent。
- 当前输入：只接受视频学习，不做任何练习或项目。
- 本次交付：一条只看视频的最小充分路线。
- 成功标准：形成完整实现地图，而不是宣称你已具备独立交付能力。
- 最大风险：会产生“我看懂了 = 我会做了”的错觉。

**只看视频路线**
1. 先看 [Agentic AI](https://www.deeplearning.ai/courses/agentic-ai) ，这是主干课。优先看 Module 1 的 agentic workflow / autonomy / task decomposition / evals / design patterns，Module 3 的 tools / code execution / MCP，Module 4 的 evals / error analysis / optimization，Module 5 的 planning / multi-agent / communication patterns。按课程页列出的时长，约 `2小时28分`。这是最重要的一门，因为它先把“Agent 到底是什么、怎么拆、怎么评估”讲清楚。

2. 然后看 [Building Coding Agents with Tool Execution](https://www.deeplearning.ai/courses/building-coding-agents-with-tool-execution) 。优先看 `Inside a Coding Agent`、`Your First Coding Agent`、`Tool Execution Environments`、`Running Code in the Cloud`、`Full Stack Agent`，约 `52分`。这门课把“能写代码、能执行代码、能处理文件”的 Agent 形态讲得最直接，离“独立搭建”最近。

3. 接着看 [MCP: Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/alpha/short-courses/mcp-build-rich-context-ai-apps-with-anthropic) 。优先看 `Why MCP`、`MCP Architecture`、`Creating an MCP Server`、`Creating an MCP Client`、`Connecting the MCP Chatbot to Reference Servers`、`Adding Prompt and Resource Features`、`Creating and Deploying Remote Servers`，约 `1小时33分`。这一步解决的是 Agent 怎么接外部工具、数据和上下文，不然你只会停留在 demo 级聊天机器人。

4. 再看 [Building and Evaluating Data Agents](https://www.deeplearning.ai/courses/building-and-evaluating-data-agents) ，建议 8 节全看，约 `1小时59分`。重点是 planner、sub-agents、observability、GPA alignment、inline eval。很多人能“搭出来”，但不会判断 Agent 是否真的可靠，这门课补这个短板。

5. 最后按兴趣二选一。若你关心网页自动化，看 [Building AI Browser Agents](https://www.deeplearning.ai/courses/building-ai-browser-agents) ，约 `55分`。若你关心角色分工式编排，看 [Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/courses/multi-ai-agent-systems-with-crewai) ，约 `2小时41分`。

这条主线总长大约 `6小时50分`，加一个选修分支后是 `7小时45分` 到 `9小时30分` 左右。按 2026 年 8 月 12 日我核对时的课程页信息，这些页面都提供视频课程；部分课程把测验、项目或证书放在 Pro/额外功能里，但视频本身可看或标注为可免费访问，后续可用性仍可能变化。

看完这条路线后，你应当能清楚回答这 5 个问题：Agent loop 是什么；什么时候该用 tools；什么时候要让 Agent 执行代码；MCP/外部上下文怎么接；为什么没有 eval 的 Agent 基本不算可交付。你仍然不能诚实声称自己“已经能独立搭建”，因为你主动排除了唯一能验证这件事的证据链。

如果你以后愿意接受一个不超过 10 分钟的验证动作，我只会给你一个最小验证：照着 [OpenAI Agents SDK Quickstart](https://openai.github.io/openai-agents-python/quickstart/) 跑通一个 `单 agent + 一个 tool` 的 hello world。现在我不要求你做，只把它作为保留的验证入口。

