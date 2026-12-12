# Coverage review / 覆盖审查

[English home](../README.md) · [中文首页](../README.zh-CN.md) · [Discovery ledger / 发现账本](../data/discovery.json)

## 2026-12-12

The previous 33-resource selection contained 24 papers; all eight entries in the harness-evolution category were papers. This pass reviewed related mechanisms and implementations from primary sources and added 40 resources, bringing the catalog to 73: 49 papers, 8 guides, 6 frameworks, and 10 tools. Existing IDs and source-check dates are retained. Counts measure selected resources, not research quality or a percentage of the field.

原有 33 项中有 24 篇论文，Harness 演化分类的 8 项全为论文。本轮从机制类别与实现两方面补查一手来源，新增 40 项，共 73 项：49 篇论文、8 篇指南、6 个框架和 10 个工具。保留既有 ID 与来源核对日期。数量只表示已选资源规模，不表示研究质量或领域覆盖率。

| Stage / 阶段 | Before / 原有 | After / 当前 | Added emphasis / 新增重点 |
|---|---:|---:|---|
| Foundations / 基础 | 2 | 4 | Repository engineering and research map / 仓库工程与研究地图 |
| Harness evolution / 演化 | 8 | 25 | Integrated platform, plugins, continual adaptation, code edits, generalization / 集成平台、插件、持续适配、代码改动与泛化 |
| Agent/workflow search / 结构搜索 | 3 | 6 | Executable workflow framework and graph optimization / 可运行工作流框架与图优化 |
| Experience/memory / 经验记忆 | 5 | 8 | Co-evolving context and the skills that construct it / 同时演化上下文与构建技能 |
| Component optimization / 组件优化 | 7 | 16 | Prompt precursors, function and skill optimizers / 提示词前驱、函数与技能优化器 |
| Runtime design / 运行设计 | 2 | 3 | Reversible plugin composition / 可撤销插件组合 |
| Evaluation/regression / 评测回归 | 4 | 8 | Matched-budget counterevidence, loading/adherence, promotion tooling / 等预算反证、加载遵循与晋级工具 |
| Observability / 可观测性 | 2 | 3 | Trace-to-evaluation engineering loop / 从轨迹到评测的工程闭环 |

## Discovery and admission / 发现与准入

The [ledger](../data/discovery.json) records actual search queries, direct primary-source visits, reference-following paths, accepted IDs, and remaining candidates. Discovery combined harness/scaffolding terms, self-improving coding agents, plugins, workflow/graph optimization, skill evolution, runtime memory, and evaluation. Primary abstracts support concise mechanism summaries; README sections support implementation and roadmap descriptions. A paper and its implementation remain one entry, even when the selected type is `framework`.

[账本](../data/discovery.json)记录实际检索词、直接访问的一手来源、引用追踪路径、收录 ID 与剩余候选。发现过程结合 Harness/脚手架、自改进编程 Agent、插件、工作流/图优化、技能演化、运行记忆与评测。论文摘要用于支持有限机制简介，README 章节用于核对实现和规划；论文与实现合并为一个条目，选用 `framework` 类型时也不重复计数。

Admission checks separate project claims from independently established behavior. PenguinHarness is included for its described fixed-model optimization workbench, without repeating savings or treating RSI as proven. Hermes is summarized at its implemented skill-file scope. HarnessEvolve's answer-conditioned references are explicit. DeepSeek Harness and Harbor Self-Evolving are enabling infrastructure. Matched-budget and activation/adherence studies supply limits alongside positive methods.

准入时区分项目声明与已独立证明的行为。PenguinHarness 按固定模型的优化工作台机制收录，不转述节省数字或将 RSI 当成已证事实。Hermes 限于已标为实现的技能文件能力；HarnessEvolve 明示参考轨迹带答案条件。DeepSeek Harness 与 Harbor Self-Evolving 按支撑设施收录；同时加入等预算与加载/遵循研究，呈现方法的限制。

## Reading and maintenance changes / 阅读与维护调整

PenguinHarness joins the eight featured resources. The existing engineering guide remains in its category. Both curation pages now offer an implementation route, and the method table includes source-supported platform, plugin, online-adaptation, and selection distinctions. Contributions require family-level discovery when a new example exposes a gap.

PenguinHarness 进入八项精选，原工程指南继续保留在分类中。双语策展页增加实现路线，方法对比补入有来源的平台、插件、在线适配与选择流程差异。贡献流程要求新示例暴露缺口时同步检查同类资源。

## Limits and next work / 边界与后续

This is a bounded coverage expansion, not an exhaustive systematic review. New entries were source-read, not installed or independently benchmarked. The prior 33 resources were preserved rather than fully reverified. Search indexes and cached pages can differ by version; a related method's numbers or implementation status must not be copied to another project. Public documentation for Penguin's linked workbench pages returned no readable body in the web tool, so its entry uses the readable official README only.

本轮是有界覆盖扩充，不是穷尽式系统综述。新增项已阅读来源，未安装或独立评测；原有 33 项保留，未全面重验。搜索索引与缓存页面可能版本不同，不移用其他方法的成绩或实现状态。Penguin 工作台链接在网页工具中未返回可读正文，条目仅依据可读的官方 README。

All eight initially deferred leads were subsequently read at their primary sources and resolved into distinct entries. The ledger records those decisions and retains an empty deferred list. SIA is explicitly a joint harness/weight boundary case; dsh-self-evolving reports fixed-replay engineering evidence rather than benchmark improvement. Future maintenance should repeat the query matrix and follow new references without requiring individual user nominations.

最初暂缓的八条线索随后均已阅读一手来源，并作为有独特机制的条目收录；账本保留解决记录，待核队列为空。SIA 明确标为 Harness/权重联合优化的边界案例，dsh-self-evolving 明示固定回放工程证据不等于基准提升。后续维护直接重跑检索矩阵并追踪新引用，无需用户逐项点名。

## Validation / 校验

The final 73-entry data passed `scripts/validate.py`, all 19 existing unit tests, `scripts/build.py --check`, and `scripts/check_release.py`. Twenty bilingual pages were regenerated; no stale managed pages were deleted. Ledger counts, all 40 accepted IDs, and eight resolved source mappings agree with the catalog. These checks establish catalog consistency and local navigation, not external performance. No dependencies were added and no services were started.

最终 73 项数据通过字段校验、全部 19 项既有单元测试、生成漂移与发布检查。再生成 20 页双语页面，未删除过期受管页；账本数量、全部 40 个新增 ID 与八条解决记录的来源映射均与目录一致。这些检查验证目录一致性和本地导航，不证明外部方法效果。无新增依赖或服务。
