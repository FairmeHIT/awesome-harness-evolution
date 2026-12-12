# 贡献指南

[English](CONTRIBUTING.md) | [简体中文](CONTRIBUTING.zh-CN.md)

优先少而可信的精选，不追求链接堆积。欢迎提供一手论文、作者维护的仓库和官方工程文章，但必须说明具体 Harness 改进机制，或直接支撑改进的实践与工具。

## 提交资源

1. 阅读一手来源，不能仅凭 HTTP 状态或搜索摘要。核对标题、身份与简介中的每项陈述。抓取时设置有界网络超时，不绕过访问控制；无法读取时不要标为已核对。
2. 修改 `data/entries.json`，不要直接修改生成的 README 或分类页。必填：`id`、`name`、`type`、`stage`、`url`、双语 `summary`（`en`、`zh-CN`）、`tags`、`mode`、`status`、`added`，以及包含 `checked`、`source_url`、`locator` 的 `verification`。日期用 `YYYY-MM-DD`，ID 和标签用小写连字符格式。
3. 从 `data/taxonomy.json` 选择一个主要阶段。区分自动演化 `automated-evolution`、人工实践 `manual-practice` 和支撑工具 `enabling-tool`；有反馈不等于 RSI。说明改变什么、由什么反馈驱动、与权重外改进有什么关系。工具和实践不能暗示自主闭环。
4. 记录实际阅读的一手 URL、章节等稳定定位和日期。核对限于身份和简述，不代表性能复现。不添加无依据的增益、会议、排名、星数或许可假设。不大段复制受版权保护的原文。
5. 不提交凭据、内部报告、本地路径、私有结果、隐藏评测材料或专有轨迹。链接资源保留自身许可，原创贡献遵循本仓库 MIT 许可。
6. 避免重复：arXiv abs/pdf/版本/追踪参数及 GitHub 大小写/末尾斜杠/`.git` 变体视为同一资源。陈述过时应修正或删除，不编造证据。空分类优于牵强收录。

## 主动维护覆盖

收到资源推荐时，同步审查它所属的机制类别、相关实现与引用，不以补入用户点名的单项为止。沿八阶段地图，交叉检查论文、可运行框架、插件/技能、工程实践及评测/负结果。除 `harness` 外，还检索 `scaffolding`、`agent optimization`、`workflow search`、`skill evolution` 等相邻术语，并回到一手来源。

在[覆盖审查](docs/coverage.md)和[发现账本](data/discovery.json)记录实际检索词、来源路径、收录 ID、排除项，以及附原因和下一步的待核候选。账本只供维护，不参与公开条目生成；仅来源已核对的资源进入 `entries.json`。区分已实现与路线图、自报与复现、仅改 Harness 与更新模型权重的设置。

每轮内容维护应交付可用更新：有来源的新增、双语再生成、代表性阅读路线及明确剩余缺口。结构检查通过或分类齐全不能替代内容覆盖。本流程在维护仓库时执行，不表示已经配置无人值守的定时检索。

## 面向读者的字段

保留全部既有必填字段。以下可选字段用于展示，不构成新证据：

- `year`：2000 至下一年的整数。`blurb`：含 `en`、`zh-CN` 的双语简短单句，省略时首页使用 `summary`。分类页摘要保持一至两句。
- `links`：仅包含可选的 `code`、`docs` 公开 HTTP(S) URL。论文的实现链接放在这里，不另建重复资源。
- `featured`：唯一的 1–8 整数，表示推荐阅读顺序。全目录精选 6–8 个真正适合入门的资源，这是编辑路线而非质量排名。旧数据完全没有此字段时，按稳定顺序取前八项。
- `order`：0–999 整数，省略视为 999，再按名称及 ID 稳定排序。首页每类先展示五项，其余在展开区中可见；分类页保留完整简述与来源。
- `comparison`：可选对象，可含 `target`、`feedback`、`timing`、`validation`，每项均为双语字符串。只记录一手来源支持的陈述，不补推断；缺失单元格显示“—”。方法标题直接引用资源 URL。
- `comparison_source`：可选非空定位字符串，指向既有核对来源中支持对照陈述的位置。可用非空字符串 `verification.note` 说明核对范围，不能替代必填来源 URL、定位和日期。

类型为 `paper`、`guide`、`framework`、`tool`。八个阶段为 `foundations`、`harness-evolution`、`automated-search`、`trajectory-reflection`、`component-optimization`、`runtime-efficiency`、`validation-governance`、`production`。分类说明应以双语回答具体读者问题。参阅[收录方法与术语](docs/zh-CN/curation.md)。

首页保持紧凑，不重复核对元数据。分类页及对照页的折叠区保留完整来源。空分类仍生成以保留稳定 URL，但首页只标记待贡献缺口，不提供空浏览入口。数量仅表示覆盖范围，不代表质量。

## 本地检查

仅需 Python 3.11+ 标准库。在本仓库根目录运行：

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
python scripts/build.py
python scripts/build.py --check
python scripts/check_release.py
```

提交数据修改时同时提交更新的生成页。README、分类页及 `docs/{lang}/comparison.md` 由脚本生成；`docs/{lang}/curation.md` 为手写文档。`--check` 只读，检查缺失、变更及带生成标记的过期页。普通构建会删除此类过期受管页，但保留无关手写页。提交前回看双语内容与导航。

校验器仅检查结构和 URL 语法，不抓取、不解析 DNS、不跟随重定向，也不保证可信或安全。贡献者仍须完成一手来源语义核对。CI 不需凭据，不进行来源网络核对。

修改脚本先添加回归测试，保持排序确定性与 UTF-8/LF 输出。保留八阶段阅读地图及双语名称和说明，不为凑数而填补缺口。

发布检查覆盖本地链接与锚点、公开 Markdown 中明显的本机路径，以及双语首页和分类页的条目可发现性；它不是外链检查器或完整秘密扫描器。独立目录发布步骤见[发布指南](docs/PUBLISHING.md)。
