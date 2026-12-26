<h1 align="center">AICookie 创作机</h1>

<p align="center">
  <strong>说出一个点子，让 AI 写出第一版，在浏览器里试一试。</strong><br>
  游戏、计时器、像素画板，都从自己的源码开始。
</p>

<p align="center">
  <a href="#复制给-ai">开始创作</a> ·
  <a href="#我从哪里开始">找到起点</a> ·
  <a href="examples/README.md">试玩示例</a> ·
  <a href="docs/README.md">开发文档</a> ·
  <a href="#仓库建设与版本计划">建设与版本计划</a>
</p>

<p align="center">
  <img src="tools/m1_play/host/m1-front.png" alt="AICookie 创作机示意图，横屏、方向键和实体按键" width="285">
</p>

**第一次来？** 在 WorkBuddy 或 Codex 里选一个电脑上的工作文件夹，直接[复制下面的指令](#复制给-ai)。电脑试玩无需登录、绑定掌机或安装 ESP-IDF。已经做过作品，就打开原来的文件夹，说出想改的地方。

## 我从哪里开始

| 我想…… | 从这里开始 |
| --- | --- |
| 在电脑上试玩一个已有作品 | [挑选示例](examples/README.md) · [电脑试玩环境](docs/development/engineering/host-setup.md) |
| 用 AI 做个新游戏或工具 | [复制创作指令](#复制给-ai) · [新手教程](WORKBUDDY.md) · [AI 开发指南](docs/development/ai-guide.md) |
| 继续修改，或换一个助手 | [修改原作](WORKBUDDY.md#如何改第二版) · [交给另一个助手](WORKBUDDY.md#换一个-ai-继续改) · [备份与换电脑](docs/development/project-handoff.md) |
| 在电脑上做联网工具、刷新数据、保留进度 | [联网与小存档](docs/development/services.md) · [天气示例](examples/original/connected.c) · 暂不支持 M1 出包 |
| 加图片、中文或交互能力 | [素材与字体](assets/README.md) · [接口支持范围](docs/sdk.md) · [硬件资料](docs/hardware-design/README.md) |
| 给原来的玩法换 IPS 屏驱 | [复制给原开发助手](IPS.md) · [核对硬件组合](sdk/m1/README.md#选包表) · [独立 IPS 屏参](sdk/m1/game_sdk/jd9853_ips.h) |
| 准备编译环境，生成 M1 应用 BIN | [环境准备](docs/development/engineering/environment-setup.md) · [构建与测试](docs/development/engineering/build-and-test.md) |
| 直接预览手里的 BIN | [固件预览](docs/development/engineering/simulator-testing.md#预览已有-bin) · [预览套件](sdk/preview/README.md) |
| 在自己的掌机上使用，或分享作品 | [安装与发布条件](docs/platform/README.md) · [真机验收](docs/development/release/交付与验收.md) |
| 扩展原生工程或贡献经验 | [架构](docs/architecture.md) · [组件](components/README.md) · [贡献指南](.github/CONTRIBUTING.md) |

> **[v0.3.0](iterations/v0.3.0.md)** 电脑试玩可选联网与小存档。使用 `play_services.h` 的作品限电脑试玩。普通 `play.h` 作品继续按实物屏型生成 M1 应用。

> [下载 v0.3.0 创作包](https://github.com/AICookie-Go/AICookie-Demoday/releases/download/v0.3.0/AICookie-Demoday-v0.3.0.zip) · [版本说明](https://github.com/AICookie-Go/AICookie-Demoday/releases/tag/v0.3.0) · [后续计划](iterations/PLAN.md#版本路线图)
>
> 附带 [M1 Game SDK 0.2.0](sdk/m1/README.md)，无需访问驱动上游。电脑试玩使用 Python 和 C 编译器。生成掌机应用 BIN 还需 ESP-IDF 6.0.1 和对应的硬件配置。

## 复制给 AI

复制整段。有想法就接在后面，没想好也可以先发给助手。

```text
请带我创作一个 AICookie 作品。已有工程按本地 README.md 和 AGENTS.md 继续，保留已有修改。
还没有工程，请先读 https://raw.githubusercontent.com/AICookie-Go/AICookie-Demoday/main/create/index.md
没说创意就先问我，有了创意就帮我准备环境、写出第一版并在本机打开试玩。
```

**可以从这句话开始**　“做一个心算十秒的小游戏。按 A 开始默数，再按 A 停下，告诉我比 10 秒快了还是慢了。按 B 重来。”

**试过以后接着说**　“保留原来的按键，帮我记下这次打开以来最准的一次成绩。”

个人作品保存在 `ideas/`，默认不进 Git。换电脑前请[单独备份](docs/development/project-handoff.md#备份作品)。电脑试玩会执行本机 C 程序，只运行可信源码。网络不便时可使用[离线包](docs/offline.md)。

## 从示例里找灵感

| 作品 | 可以试什么 | 可以复用的部分 |
| --- | --- | --- |
| [接星星](examples/original/falling_star.c) | 左右接星，漏三颗后按 A 重开 | 移动、碰撞、计分与结算 |
| [秒表](examples/original/stopwatch.c) | A 启停，暂停时 B 清零 | 时间差、暂停恢复、局部绘制 |
| [点灯](examples/original/glow.c) | 方向键选位置，A 翻转，B 重置 | 单次按键、棋盘状态、胜利判断 |
| [画板](examples/original/ink.c) | 移动光标，A 换色，B 清空 | 色块、光标和局部刷新 |

[查看每个示例的按键用例和运行方法](examples/README.md)。想改编时，请助手把示例另存成自己的作品，保留原例。

<details>
<summary>手动试玩秒表</summary>

在本工程根目录运行。需要 Python 3.9+、可用的 C11 编译器与浏览器。Windows 将 `python3` 换成 `py -3`。

```sh
python3 tools/creator.py doctor
python3 tools/creator.py test examples/original/stopwatch.c
python3 workbuddy.py examples/original/stopwatch.c
```

第二条命令在电脑上回放测试。第三条打开浏览器，按 A 开始计时，再按一次暂停，按 B 清零。

</details>

## 硬件与开发能力

M1 面向 ESP32-S3，320 × 240 横屏，使用方向键和实体按键。硬件操作需核对[实际板型与按键映射](docs/hardware-design/README.md)。

- **快速创作**　[单文件接口](tools/m1_play/open/play.h)提供时间、按键、绘制、ASCII 文字和短音。
- **复杂工具**　先查[能力清单](docs/sdk.md)。[小型联网工具和本地存档](docs/development/services.md)可在电脑上体验。图片、中文字形和语音仍需配套资源或额外适配。
- **原生开发**　可以使用[工程组件](components/README.md)和第三方 SDK。单文件创作的限制仅适用于快速接口。

## 从电脑到掌机

| 目标 | 这一步能拿到什么 |
| --- | --- |
| 先在电脑上试 | 作品源码和浏览器试玩页。实际按键后再确认手感 |
| 生成 M1 V1.1 应用 | 普通 `play.h` 作品用仓库内的 Game SDK 生成独立应用 BIN 和[构建报告](docs/development/engineering/build-and-test.md#核对本次结果) |
| 预览已有 BIN | 配套面板与运行时就绪后，核对加载的镜像和交互。无需重新编译 |
| 安装与分享 | [私有推送、安装验收、公开发布](docs/platform/上传审核与下发.md)分别确认。公开作品与公开源码也分开决定 |

**目标已确认是 1.2.1 IPS 时，接着说**　“沿用刚才的玩法和测试，用 `--hardware m1-121-ips` 重编独立应用。保留旧包，核对 BIN 内屏参、分区和源码摘要，给我 BIN 和报告，不刷机。”

用旧版工程时请复制[完整升级提示词](IPS.md)。其他目标先查[选包表](sdk/m1/README.md#选包表)，不要从 Launcher 版本号猜屏型。

<details>
<summary>先用仓库自带的秒表检查编译环境</summary>

在仓库根目录执行。第一步只检查，第二步才生成 BIN。Windows 将 `python3` 换成 `py -3`。

```sh
python3 tools/m1_play/flow.py doctor --target build --hardware m1-121-ips
python3 tools/m1_play/flow.py build --hardware m1-121-ips --source examples/original/stopwatch.c
```

在命令返回的工程目录里找 `game0/build/authored_play.bin` 和 `build-report.json`。自己的作品用实际源码路径替换秒表路径。旧版只有套件说明时，[保留旧目录并迁移作品](docs/development/engineering/environment-setup.md#旧版工程如何升级)。

</details>

源码 ZIP 供备份，根目录 LVGL 工程供练习。联调只交付独立应用和报告，不直接写机。

## 项目结构

<details>
<summary>自己的代码、模板和工具在哪里？</summary>

| 位置 | 用途 |
| --- | --- |
| `ideas/` | 创作后生成的个人源码和测试 |
| [examples/](examples/README.md) · [templates/](templates/README.md) · [assets/](assets/README.md) | 示例、骨架、素材约定 |
| [create/](create/index.md) · [skills/](skills/README.md) | 首次引导与专项任务 |
| [workbuddy.py](workbuddy.py) · [tools/](tools/) · [sdk/](sdk/README.md) | 试玩、检查、构建脚本与套件约定 |
| [components/](components/README.md) · [main/](docs/architecture.md) · [tests/](tests/) | 可复用组件、练习工程、自动测试 |
| [iterations/](iterations/README.md) | 版本记录、迭代计划与复测方法 |

</details>

## 文档索引

[全部文档](docs/README.md) · [AI 规则](AGENTS.md) · [开发指南](docs/development/README.md) · [接口](docs/sdk.md) · [交付与验收](docs/development/release/README.md)

## 仓库建设与版本计划

我们希望作者能从一句想法开始，在电脑上试玩，换一个助手也能接着改，最后把确认过的版本带到掌机。**每次集中改好一条使用路径，保留可复现的旧版本。**

本版新增[电脑联网与存档](iterations/v0.3.0.md)。下一轮优先[复测新机与跨助手续改](iterations/PLAN.md#下一轮体验复测)，[掌机联网和存档](iterations/PLAN.md#掌机接入验收)另行验收。

**接手维护时先看[当前接力](iterations/README.md#当前接力)**，再核对工作目录与最近的验证记录。即使没有上次的聊天，也能知道接下来做什么、怎样算完成。做个人作品可以跳过本节。

| 想知道什么 | 从哪里看 |
| --- | --- |
| 仓库、SDK 和各模块怎样配套 | [版本对照与维护规则](iterations/MODULES.md) |
| 为什么这样设计，哪些基础要保留 | [仓库建设目标与分工](iterations/GOAL.md) |
| 先做什么，后做什么，怎么验收 | [版本路线图](iterations/PLAN.md#版本路线图) · [逐项计划](iterations/PLAN.md#逐项维护清单) |
| 上次做到了哪一步，还有什么没验证 | [接力记录](iterations/WORKLOG.md) · [各版改动与下载](iterations/README.md#版本档案) |

## 帮助与贡献

[遇到问题](.github/SUPPORT.md) · [经验库](docs/reference/README.md) · [参与贡献](.github/CONTRIBUTING.md) · [迭代计划](iterations/PLAN.md) · [变更记录](docs/CHANGELOG.md) · [安全反馈](.github/SECURITY.md) · [MIT 许可](LICENSE)
