# 4周本地 Git 独立实践路径：运行报告

## 结果

- 项目目录：end-to-end-git-project
- 项目状态：delivered
- 质量门：SHIP
- 语义质量分：93.12/100
- 工作量：4周，每周3小时，共12小时
- JSON 解析：19/19 文件通过
- 项目校验器：通过
- Skill 测试集：34/34 通过

项目保持结构化学习逻辑与前端渲染分离：learning-project.json 是节点、依赖、资源、挑战、解锁、覆盖和能力边界的唯一逻辑来源；presentation_hints 只链接既有 ID，前端不需要从文章或说明中重新推断路线。

## 本次执行

1. 将请求路由为完整学习项目，并遵守“不再追问”的要求，以显式假设继续。
2. 把“没用过 Git”记录为 not_demonstrated，没有把自述当成零能力、失败或掌握；第1周首任务兼作10分钟起点诊断。
3. 从最终真实任务反推6项能力、7个核心学习节点和1个明确排除节点。
4. 设计4个每周3小时阶段：环境与状态、提交与自检、分支与冲突、无步骤独立通关。
5. 为每个核心节点配置材料、真实任务、交付物、预先评分表、常见错误原因、补救节点和解锁条件。
6. 保存 N00-N15 所需证据，包括路线、基线、目标、资料、覆盖、质量、用户回顾和影响报告。
7. 依据校验器错误迭代修复数据契约、资源双向链接、阶段解锁、质量维度和摘要一致性。
8. 按最终契约增加类型化 evidence_records、每项资源的 source_ledger_ids、完全一致的节点/覆盖资源集合和严格反向 unlock_ids。项目 N13 只记录项目相关的 AC-30，并指向 evidence-system-validation；Skill 级 AC-01 至 AC-30 结果由独立验收记录维护。

## 资料核验

所有核心资料均在 2026-08-11 实际打开核验，来源为 Git 官方站点：

- [Pro Git 中文版：安装 Git](https://git-scm.com/book/zh/v2/%E8%B5%B7%E6%AD%A5-%E5%AE%89%E8%A3%85-Git.html)与[初次配置](https://git-scm.com/book/zh/v2/%E8%B5%B7%E6%AD%A5-%E5%88%9D%E6%AC%A1%E8%BF%90%E8%A1%8C-Git-%E5%89%8D%E7%9A%84%E9%85%8D%E7%BD%AE)：核验 macOS 安装检查、配置层级和身份信息。
- [Pro Git 中文版：Git 是什么](https://git-scm.com/book/zh/v2/%E8%B5%B7%E6%AD%A5-Git-%E6%98%AF%E4%BB%80%E4%B9%88%EF%BC%9F.html)、[获取仓库](https://git-scm.com/book/zh/v2/Git-%E5%9F%BA%E7%A1%80-%E8%8E%B7%E5%8F%96-Git-%E4%BB%93%E5%BA%93)与[记录更新](https://git-scm.com/book/zh/v2/Git-%E5%9F%BA%E7%A1%80-%E8%AE%B0%E5%BD%95%E6%AF%8F%E6%AC%A1%E6%9B%B4%E6%96%B0%E5%88%B0%E4%BB%93%E5%BA%93)：核验快照、工作区、暂存区、初始化、状态和提交。
- [git-add](https://git-scm.com/docs/git-add)、[git-status](https://git-scm.com/docs/git-status)、[git-diff](https://git-scm.com/docs/git-diff)与[git-log](https://git-scm.com/docs/git-log)：核验索引、未合并状态、提交前差异和图形历史。
- [git-switch](https://git-scm.com/docs/git-switch)：页面显示手册已更新到 Git 2.55.0（2026-06-29），用于校准当前分支创建与切换行为。
- [git-merge](https://git-scm.com/docs/git-merge)：核验合并前保持工作区干净、冲突标记、编辑后 add 并继续/提交，以及 merge --abort 的使用边界。
- [Pro Git 中文版：分支的新建与合并](https://git-scm.com/book/zh/v2/Git-%E5%88%86%E6%94%AF-%E5%88%86%E6%94%AF%E7%9A%84%E6%96%B0%E5%BB%BA%E4%B8%8E%E5%90%88%E5%B9%B6)：保留为中文完整情境；其中 checkout/master 示例用当前手册校准为本路线的 switch/main。

权利处理：Pro Git 页面声明 CC BY-NC-SA 3.0；项目只保留链接、署名和原创摘要/任务，不复制原文、图片、代码或模板。命令手册只作链接与事实性概括。

## 校验输出

项目校验器最终输出：

    PASS (final delivery): schema, IDs, references, DAG, coverage, challenges, workload, presentation, quality gate, artifacts, and summary are consistent

Skill 自带验证与测试输出：

    Skill is valid!
    Ran 34 tests in 4.576s
    OK
    PASS (final delivery): schema, IDs, references, DAG, coverage, challenges, workload, presentation, quality gate, artifacts, and summary are consistent

本次只创建和修改 evals/runs/2026-08-11/end-to-end-git-project 下的运行产物，没有为了通过案例而修改 Skill 实现。

## 限制

- 学习者尚未实际执行任务，所以“项目通过校验”不等于“学习者已经掌握”；能力必须由最终无步骤挑战产生证据。
- 当前 macOS 是否已安装 Git、Git 的实际版本以及 Terminal 基础尚未验证；第1周首任务负责判断。
- 12小时对完全没有 Terminal 基础的学习者偏紧。节点未通过时应局部补做并顺延，不应降低评分标准。
- 路线只覆盖单人、本地、命令行、小型文本项目和普通文本冲突；远程托管、多人协作、rebase、历史重写、二进制冲突与复杂恢复明确不在能力承诺内。
