# 范围、阅读路线与策展原则

[← 首页](../../README.zh-CN.md) · [English](../en/curation.md)

## 这个资源库关注什么

Agent 的 **Harness** 是模型周围的执行系统：指令、工具、技能、记忆、工作流代码、上下文构造、恢复逻辑与运行策略。这里关注如何改进这些部分，而不是罗列所有 Agent 产品。

收录三类资源：

- **自动演化**：系统提出、测试、选择或保留对自身或其他 Agent Harness 的改动。
- **工程实践**：由人应用的组件设计与运行改进方法。
- **支撑方法与工具**：评测、轨迹检查、实验基础设施，以及解释方法来源的先驱反馈模式。收录不代表它们能自主演化 Agent。

**递归自我改进（RSI）** 比普通优化更窄：系统的变化也增强了未来改进自身的能力。优化一次提示词、检索一条记忆或重试一个答案，不足以证明 RSI。自修改系统也不代表无界改进已经成立。

## 按问题选择阅读路线

| 你想解决的问题 | 从这里开始 | 再比较 |
|---|---|---|
| 能否演化整个执行系统？ | [Harness²](https://arxiv.org/abs/2610.14224)、[Meta-Harness](https://arxiv.org/abs/2603.28052) | [AHE](https://arxiv.org/abs/2604.25850)、[VERSE](https://arxiv.org/abs/2610.02616) |
| 如何利用已有运行经验？ | [Reflexion](https://arxiv.org/abs/2303.11366)、[ReasoningBank](https://arxiv.org/abs/2509.25140) | [ACE](https://arxiv.org/abs/2510.04618)、[RHO](https://arxiv.org/abs/2606.05922) |
| 能否从更小的优化对象起步？ | [GEPA](https://arxiv.org/abs/2507.19457)、[DSPy](https://arxiv.org/abs/2310.03714) | [MIPRO](https://arxiv.org/abs/2406.11695)、[SkillSmith](https://arxiv.org/abs/2606.01314) |
| 要不要搜索程序结构？ | [ADAS](https://arxiv.org/abs/2408.08435)、[AFlow](https://arxiv.org/abs/2410.10762) | [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) |
| 如何避免适配掩盖回归？ | [VeRO](https://arxiv.org/abs/2602.22480)、[Agent 评测指南](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | [评测资源](validation-governance.md)、[可观测性工具](production.md) |

这些是编辑选择的阅读路线，不是性能排名。[方法对照](comparison.md)进一步区分优化对象、反馈来源、发生时机与验证方式。

## 寻找可运行实现

| 想尝试什么 | 可以检查哪些资源 |
|---|---|
| 集成式演化工作台 | [PenguinHarness](https://github.com/Prism-Shadow/penguin-harness) |
| 接到现有 Agent 上的优化器 | [Harness Evolver](https://github.com/raphaelchristi/harness-evolver)、[EvoSkill](https://github.com/sentient-agi/EvoSkill) |
| 工作流构建与优化框架 | [EvoAgentX](https://arxiv.org/abs/2507.03616) |
| 在同一次持续运行中适配 | [Continual Harness](https://arxiv.org/abs/2605.09998)、[dsh-auto-evolve](https://github.com/lispking/dsh-auto-evolve) |
| 可撤销的运行组件组合 | [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) |
| 实现范围明确的技能优化 | [Hermes Agent Self-Evolution](https://github.com/NousResearch/hermes-agent-self-evolution) |
| 明确的评估与晋级边界 | [harness-evolve](https://github.com/oyekamal/harness-evolve)、[Harbor Self-Evolving](https://github.com/istarwyh/harbor-self-evolving) |

这些是经来源核对的实现入口，尚未经本目录维护者安装实测；功能状态与证据边界见分类页。在解释优化分数前，比较[等预算评测](https://arxiv.org/abs/2607.12227)以及[更新质量与实际收益的区别](https://arxiv.org/abs/2605.30621)。

## 几个不能混淆的概念

**离线搜索与运行时适配。** 有的方法在开发任务上搜索后冻结结果，有的方法在当前任务内改动，也有的方法跨任务流持续更新。三者预算、泄露风险与部署含义不同，不能凭孤立分数排序。

**自偏好与外部验证。** 自一致性、代理奖励和模型判断可以指导无标签适配，但不等同于独立真值。迁移方法前，应读清来源中的候选选择流程。

**记忆更新与可执行改动。** 手册中新增一条经验和重写一个工具实现，都发生在模型权重之外，但激活成本、失败方式与回滚机制不同。

**输出改进与 Harness 演化。** Self-Refine 作为先驱反馈模式收录，不表示它实现了持久 Harness 修改。DSPy 等框架可能同时支持训练与提示/程序优化；本库只讨论与外部系统改进相关的能力。

## 策展原则

优先考虑直接相关性、明确机制、可识别的一手来源，以及相对现有条目的独特价值。论文与经核对的官方实现合并展示，不把一篇论文及其代码计为两项发现。工程文章与工具须解释其与改进闭环的连接，而非只提到 Agent。

通用 Agent 应用、泛模型训练论文、重复链接、身份未经核验的项目和无依据效果声明不在范围内。解释技术脉络时保留成熟先驱；不默认新论文优于旧论文，也不把 GitHub 星数当研究质量分。

首页有意精选，分类页展示完整收录集；底层[资源数据](../../data/entries.json)保存来源定位和核对日期。这是一张精选地图，不是系统性或穷尽式文献综述。

覆盖维护应主动发现相关研究与实现，不等待逐项推荐。[覆盖审查](../coverage.md)记录本轮扩充与边界，[发现账本](../../data/discovery.json)区分已采纳决定与待核线索。新示例应触发同机制类别审查，流程见[贡献指南](../../CONTRIBUTING.zh-CN.md)。

## 来源核对意味着什么

`verified` 表示按记录的定位与日期阅读一手来源，核对资源身份及有限摘要。多数论文依据原始摘要，足以支撑机制级介绍，但不足以保证实现细节，更不代表独立复现实验。官方 README 的能力描述作为项目自身声明处理。

本库不做性能排名。核对日期不是发表日期。离线校验检查数据结构、重复身份与公开 URL 语法，不证明 DNS 安全、网络可用、科学结论正确或系统安全。维护命令和字段说明见[贡献指南](../../CONTRIBUTING.zh-CN.md)。

## 采用优化器之前

冻结任务切分、基线、质量指标、Token/时间预算和停止条件；隔离隐藏答案与评分器，避免提案者读取；记录候选版本与实际加载证据。在未见任务与既有成功任务上做回归，再决定采纳，并保留回滚。以上是本库的编辑性评估建议，不表示每项列出的方法都实现了全部保障。
