<h1 align="center">AICookie 创作机</h1>

<p align="center">
  <strong>想个玩法，说给 AI 听，打开浏览器就能试。</strong><br>
  游戏、工具、像素画，都能从一个点子开始。
</p>

<p align="center">
  <a href="#复制给-ai">开始创作</a> ·
  <a href="examples/README.md">试玩示例</a> ·
  <a href="#我从哪里开始">找到起点</a> ·
  <a href="docs/sdk.md">开发接口</a> ·
  <a href="docs/README.md">全部文档</a>
</p>

<p align="center">
  <img src="tools/m1_play/host/m1-front.png" alt="AICookie 创作机正面示意图，横屏、方向键和实体按键" width="296">
</p>

把通勤的五分钟变成一局接星星，给练琴做个计时器，或者用方向键画一幅像素画。用 WorkBuddy、Codex 等编程助手写出第一版，试过手感，再告诉 AI 下一处想怎么改。

| 先在电脑上玩 | 每个作品都有源码 | 按需扩展 |
| --- | --- | --- |
| 浏览器试玩无需登录、绑定掌机或安装 ESP-IDF | 代码留在自己的文件夹，换个助手也能继续改 | 从一个 C 文件开始，需要更多能力时接入原生组件 |

## 我从哪里开始

按现在想做的事选一行。已有作品就打开原工程，直接说要改什么。

| 我想…… | 从这里开始 |
| --- | --- |
| 在电脑上试玩一个现成的作品 | [挑选示例](examples/README.md) · [电脑试玩环境](docs/development/engineering/host-setup.md) |
| 用 AI 做个新作品 | [复制创作指令](#复制给-ai) · [新手教程](WORKBUDDY.md) · [AI 开发指南](docs/development/ai-guide.md) |
| 接着改，或换一个助手 | [继续修改](WORKBUDDY.md#如何改第二版) · [交接原作](WORKBUDDY.md#换一个-ai-继续改) |
| 准备编译环境，生成 M1 应用 BIN | [环境准备](docs/development/engineering/environment-setup.md) · [构建与测试](docs/development/engineering/build-and-test.md) |
| 直接预览手里的 BIN | [固件预览](docs/development/engineering/simulator-testing.md#预览已有-bin) · [预览套件](sdk/preview/README.md) |
| 扩展硬件能力或参与开发 | [接口能力](docs/sdk.md) · [硬件指南](docs/hardware-design/README.md) · [贡献代码](.github/CONTRIBUTING.md) |

**本机试玩已可用。** 正式 M1 SDK 和固件预览套件待补齐。首次出包先查环境，已准备好可直接构建。已有 BIN 预览无需重新编译。

## 复制给 AI

在 WorkBuddy 或 Codex 里选一个本机文件夹，复制下面的指令。有想法就写在最后。也可以先看[新手教程](WORKBUDDY.md)，或[下载主分支 ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/heads/main.zip)。

```text
请帮我创作 AICookie 作品。已有工程请读本地 README.md 入口表和 AGENTS.md，保留我的修改。
没有工程请先读 https://raw.githubusercontent.com/AICookie-Go/AICookie-Demoday/main/create/index.md
如果我还没说想做什么，先问我。只走当前任务对应的流程。新作品先在本机试玩。
```

**试试做一个「心算十秒」的小游戏。** 按 A 开始倒数，屏幕暗下来后开始默数，再按一次 A，看看自己离 10 秒差多少。按 B 重来。

<details>
<summary><strong>怎么描述需求，第二版怎么改？</strong></summary>

告诉助手要看到什么、按什么、怎样才算成功。以下两句可以分两次发给 AI。

> 开始时只显示 3、2、1，倒数结束才计时。计时中只留一双闭着的猫眼。停下后告诉我快了还是慢了，精确到 0.1 秒。

> 保留按键和计时规则。再帮我记下这次打开以来最接近 10 秒的一次成绩，重开一局也要保留。

首次试玩需要 Python 3.9+、本机 C11 编译器和浏览器。由助手先检查、复用已有工具，必要时按授权补齐。源码会作为本机程序执行，只运行可信工程。自己的作品在 `ideas/`，默认不进 Git，请另外备份。

</details>

## 从示例里找灵感

每个示例都附带源码和能重复运行的按键用例。可以借用一段计时或碰撞逻辑，照自己的想法设计画面和操作。

| 作品 | 怎么试 | 可以复用什么 | 检查 |
| --- | --- | --- | --- |
| [接星星](examples/original/falling_star.c) | 左右移动接星星，漏三颗结束，A 重开 | 连续移动、碰撞、计分、结算 | [用例](examples/original/falling_star.test.json) |
| [秒表](examples/original/stopwatch.c) | A 启停，暂停时 B 清零 | 时间差、暂停恢复、局部绘制 | [用例](examples/original/stopwatch.test.json) |
| [点灯](examples/original/glow.c) | 方向键选位置，A 翻转，B 重置 | 按键响应、棋盘状态、胜利判断 | [用例](examples/original/glow.test.json) |
| [画板](examples/original/ink.c) | 方向键移动，A 换色，B 清空 | 色块、光标和局部刷新 | [用例](examples/original/ink.test.json) |

<details>
<summary><strong>自己运行一次，或从示例改编</strong></summary>

在工程根目录运行，Windows 把 `python3` 换成 `py -3`。第一条检查环境，第二条验证秒表的操作，第三条打开浏览器。

```sh
python3 tools/creator.py doctor
python3 tools/creator.py test examples/original/stopwatch.c
python3 workbuddy.py examples/original/stopwatch.c
```

想改编时，让 AI 把秒表另存为自己的新作品，并按新规则补[行为测试](docs/development/behavior-tests.md)。原示例保留。

</details>

## 从电脑到掌机

**M1 目标**　ESP32-S3 · 320 × 240 横屏 · 方向键与实体按键 · [硬件指南](docs/hardware-design/README.md)

| 到了这一步 | 怎样知道结果可信 |
| --- | --- |
| 玩法、交互和画面 | [源码试玩](WORKBUDDY.md)打开目标版本，实际按一次键，看到预期变化 |
| 构建独立应用 BIN | [构建报告](docs/development/engineering/build-and-test.md#核对本次结果)记录同一份源码的版本、产物路径、大小和 SHA-256 |
| 预览已有 BIN | [面板](docs/development/engineering/simulator-testing.md#预览已有-bin)返回的镜像与输入一致，再看实际页面和按键响应 |

> [!IMPORTANT]
> 根目录 LVGL 工程用于练习。M1 Launcher 需要匹配板型的独立应用 BIN，不能用练习镜像或整机固件替代。安装、推送和公开发布都要单独确认。

<details>
<summary><strong>查看接口能力和限制</strong></summary>

| 方向 | 可用范围 |
| --- | --- |
| 游戏和互动工具 | [play.h](tools/m1_play/open/play.h) 提供逻辑按键、毫秒时间、矩形、ASCII 文字、短音和区域提交 |
| 图片、中文与音频 | 先查[素材与字形](assets/README.md)。图片解码、中文字库和长音频需要相应的资源与接口 |
| 传感器、联网、语音、AI 助手 | 按[能力表](docs/sdk.md)核对实际实现。需要原生组件或第三方 SDK 的功能单独接入和验证 |
| 真机验证 | 对照板号和 Launcher 版本，分别检查启动、显示、按键、退出和再次进入 |

</details>

## 项目结构

<details>
<summary><strong>找到自己的代码、示例和工具</strong></summary>

| 目录 | 用途 |
| --- | --- |
| `ideas/` | 首次创作后生成，存放个人源码和测试 |
| [examples/](examples/README.md) · [templates/](templates/README.md) | 作品示例与新作骨架 |
| [tools/](tools/) · [sdk/](sdk/README.md) | 本地检查、构建脚本、M1 套件约定 |
| [components/](components/README.md) · [main/](docs/architecture.md) | 可复用组件、运行模块和练习工程 |
| [create/](create/index.md) · [skills/](skills/README.md) | 首次引导与 AI 按任务使用的技能 |

</details>

## 文档索引

| 主题 | 入口 |
| --- | --- |
| AI 协作 | [AGENTS.md](AGENTS.md) · [开发指南](docs/development/ai-guide.md) · [按任务选技能](skills/README.md) |
| 工程与验证 | [作品测试](docs/development/behavior-tests.md) · [固件与工程](docs/development/engineering/README.md) · [离线包](docs/offline.md) · [故障诊断](skills/play-debug/SKILL.md) |
| 硬件与平台 | [规格说明](docs/hardware-design/specifications.md) · [开发接口](docs/sdk.md) · [交付规范](docs/platform/README.md) |
| 经验与协作 | [经验库](docs/reference/README.md) · [贡献指南](.github/CONTRIBUTING.md) · [迭代计划](docs/roadmap.md) · [变更记录](docs/CHANGELOG.md) |

[参与贡献](.github/CONTRIBUTING.md) · [获取帮助](.github/SUPPORT.md) · [安全反馈](.github/SECURITY.md) · [MIT 许可](LICENSE)
