# 创作者工具链版本

**当前版本 [v0.1.0](v0.1.0.md)**　·　[接下来的计划](PLAN.md)　·　[回到创作者首页](../README.md)

这里记录创作者工具、示例和文档的版本。每个版本对应一个固定的 Git 标签。工具链版本、个人作品版本、M1 SDK 和 Launcher 的版本分别记录。

| 版本 | 改了什么 | 取得同一版 |
| --- | --- | --- |
| [v0.1.0](v0.1.0.md) · 2026-12-24 | 按任务开始创作、检查本机环境、分开构建与预览、保留交接信息 | [源码](https://github.com/AICookie-Go/AICookie-Demoday/tree/v0.1.0) · [ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/tags/v0.1.0.zip) |
| [编号前的记录](../docs/CHANGELOG.md#创作者仓库首轮迭代) | 最初导入、单文件工作台、示例与行为回放 | [基线 71262a7](https://github.com/AICookie-Go/AICookie-Demoday/tree/71262a7066558f1f670c82a0bdf32a9ba0cfa472) |

## 查看和切换版本

- 读 [VERSION](VERSION)，或运行 `python3 tools/creator.py version`。Windows 可用 `py -3`。没有 Git 和编译器也能查版本。
- 要复现问题，另记 `git rev-parse HEAD`、本地改动或 ZIP 摘要。`main` 会继续前进，活动和复测请用指定标签。
- 升级或回到旧版时，先[备份个人作品](../docs/development/project-handoff.md)，在新文件夹解压目标版本，复制一份作品验证。保留原目录。仓库 ZIP 不含你的 `ideas/`。

## 维护者怎样发布下一版

1. 从[计划](PLAN.md)选择一个用户目标，先复现，记录它关联的 R 或 S 编号。保留其他任务的原编号和验证结果。
2. 在独立分支改动。兼容修复递增末位，增加能力递增中位，破坏兼容性时先提供迁移说明。版本号采用 `主版本.次版本.修订号`。
3. 更新 `VERSION`，按[模板](TEMPLATE.md)新增单独的 `vX.Y.Z.md`。同步本页、首页、[变更索引](../docs/CHANGELOG.md)和计划。新版本留新记录，旧版本按标签查原文。
4. 执行[仓库回归](../docs/development/ci/CI-validation.md)，从干净 ZIP 走通目标场景及一条相邻路径。对照上版，列出实测、未测和遗留问题。
5. 经授权将同一提交同步到主分支和同名 Git 标签，核对远端版本、工作流与下载包。已发布标签保持不动。发现问题发布修订版。

普通作品修改无需阅读本目录或更新版本号。
