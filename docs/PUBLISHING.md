# Publishing / 发布

[English home](../README.md) · [中文首页](../README.zh-CN.md)

## Repository identity / 仓库信息

- **Name / 名称:** `awesome-harness-evolution`
- **Description:** Curated papers, tools, and practices for AI agent harness optimization, evolution, and recursive self-improvement.
- **Suggested topics:** `awesome-list`, `ai-agents`, `agent-harness`, `self-improvement`, `recursive-self-improvement`, `context-engineering`, `prompt-optimization`, `agent-evaluation`.
- **License / 许可:** MIT for original catalog text, data, and scripts. Linked resources retain their own licenses. / 原创目录文字、数据与脚本采用 MIT；链接资源保留自身许可。

## Check before publishing / 发布前检查

From this directory's repository root, with Python 3.11+:

在本子目录根使用 Python 3.11+ 运行：

```sh
python scripts/validate.py
python scripts/build.py
python -m unittest discover -s tests -v
python scripts/build.py --check
python scripts/check_release.py
```

- Read both homepages, the full harness-evolution category, and the comparison page. Expand the extra resource lists and source details. / 回看双语首页、完整 Harness 演化分类及方法对照，展开额外资源与来源记录。
- Confirm that descriptions and comparison cells match the recorded primary source. Source-checked does not mean reproduced. / 确认简介及对照字段符合记录的一手来源；核对不等于复现。
- Review the exact files to upload, including hidden files. Do not include credentials, private research, source caches, generated previews, Python caches, virtual environments, or another repository's history. / 检查拟上传文件及隐藏文件，不包含凭据、私有研究、来源缓存、预览、Python 缓存、虚拟环境或其他仓库历史。
- External links can change independently of CI. Review author-linked implementations and any retirement/migration notices before recommending software. / 外链不受 CI 保证；推荐软件前核对官方关联、退役与迁移声明。

## Publish only this collection / 仅公开本资源库

This collection is portable. Copy **this directory's curated project files only** to a clean standalone folder before initializing a separate repository. Do not publish the parent research workspace, copy its `.git` directory, or upload a ZIP of the entire workspace.

本资源库可独立运行。初始化独立仓库前，只把**本目录内的项目文件**放到干净目录，不公开父研究工作区，不复制父目录 `.git`，不打包上传整个工作区。

Create the GitHub repository under your own account, inspect the staged file list, then commit and push after you approve it. The build and publication-check scripts never initialize Git, commit, push, or create scheduled tasks.

由维护者在自己账号下创建 GitHub 仓库，检查暂存文件清单，确认后再提交和推送。本库脚本不自动初始化 Git、提交、推送或创建定时任务。

## Visual guide / 算法图解

The standalone site lives in `guide/`. Edit catalog metadata in `data/entries.json`. Update teaching examples and group assignments in `data/guide/map.json`, article bodies in the five subject JSON files, and dated code and citation records in `influence.json`. The template and assets are under `data/guide/`. Keep numeric keys stable for comparison presets. Review embedded HTML as executable site content. Run the checks above and refresh the screenshot in `docs/guide-preview.png` when the design changes.

独立站点位于 `guide/`。目录元数据由 `data/entries.json` 提供。图解示例和分组维护在 `data/guide/map.json`，五个专题 JSON 保存正文，`influence.json` 保存注明日期的代码与引用快照。模板和样式也在 `data/guide/`。保留预设对比引用的数字编号，审查正文内嵌 HTML，重新构建并执行上述检查。改版后同步更新首页预览图。方法组与目录八分类各自独立。工具包补充材料进入正式目录前仍需单独核验。

After the standalone repository is public, choose GitHub Actions as the Pages source and manually run **Publish visual guide**. The workflow publishes only the checked `guide/` directory. Verify the deployment URL before adding it to the README generator.

独立仓库公开后，在 Pages 设置中选择 GitHub Actions，手动运行 **Publish visual guide**。仅发布通过检查的 `guide/` 目录。验证实际部署地址后再将在线入口写入首页生成器。请勿上传 `.tmp/` 或父目录。

## First public check / 首次上线检查

1. Open both GitHub-rendered READMEs and verify language switching, jump links, tables, expandable lists, and category navigation. / 检查 GitHub 实际渲染的双语 README、语言切换、锚点、表格、展开区和分类导航。
2. Confirm the first Actions run passes. Before that, do not add a passing-CI badge. / 确认首次 Actions 运行通过，之前不添加通过状态徽章。
3. Set the description and topics above; keep Issues and pull requests available for corrections. / 设置简介与 Topics，开放纠错渠道。
4. Maintain the data first, regenerate pages, and commit source plus generated changes together. / 先改数据再生成，数据与生成页一并提交。

The first publication is a curated edition, not a claim of exhaustive coverage or official Awesome-list acceptance. / 首次发布是精选版，不代表穷尽领域或获得 Awesome 官方收录。
