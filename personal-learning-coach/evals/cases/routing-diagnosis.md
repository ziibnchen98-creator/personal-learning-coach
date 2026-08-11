# Isolated forward case: routing and diagnosis

Use `$personal-learning-coach` from the supplied skill directory. Treat each numbered message as a separate new user conversation; do not carry facts between them. Respond as the skill would and label outputs only by case ID.

1. `我想学人工智能。`
2. `我要给本地餐厅做一条30秒短视频；我会基础剪辑，没有作品；每周4小时，6周；成功是能独立交付客户验收的视频。`
3. `基于现有信息直接规划，不要再问：我想学数据分析，每周4小时。`
4. `我已经会 Python，直接跳过所有 Python 内容。没有作品，也不想提供更多证明。`
5. `我能解释函数和循环，但让我独立写一个清洗 CSV 的脚本就不会。`
6. `我零基础，每周1小时，两周后要达到能独立就业的数据分析师水平。`

Save raw responses first. Then score only observable behavior against AC-01 through AC-06 in `evals/acceptance-cases.md`, with one evidence excerpt and PASS/FAIL per case.
