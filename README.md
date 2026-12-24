# AICookie 创作者仓库

用 WorkBuddy 或 Codex 做一个游戏、计时器或互动工具。作品源码保存在你自己的电脑上，可以反复修改，也可以换一个助手接着做。

## 我从哪里开始

| 我想做什么 | 下一步 |
| --- | --- |
| 第一次创作 | 在编程助手里选一个本机文件夹，复制下面的指令。已有想法可以直接附在最后 |
| 继续修改 | 打开原工程，说出作品名和修改要求。个人源码在 `ideas/`，换助手可用[交接指令](WORKBUDDY.md#换一个-ai-继续改) |
| 再做一个 | 在原工程说“新做一个……”即可。想找灵感，按[示例能力](examples/README.md)挑一个 |
| 扩展功能 | 先查[接口与硬件能力](docs/sdk.md)，再选可复用的组件或[原生工程](docs/architecture.md) |
| 准备上机 | 查[正式 M1 条件](tools/m1_play/README.md)。根目录的 LVGL 练习固件不能安装到正式 M1 |

## 复制给 AI

```text
请帮我创作 AICookie 作品。已有工程就读本地 README.md 和 AGENTS.md 继续，保留我的修改。
没有工程时先读 https://raw.githubusercontent.com/AICookie-Go/AICookie-Demoday/main/create/index.md
如果我还没说想做什么，先问我。先在本机试玩。
```

本机试玩需要 Python 3.9+、C11 编译器和浏览器，无需账号、掌机或 ESP-IDF。只运行可信源码。个人作品默认不进 Git，请单独备份。

[新手教程](WORKBUDDY.md) · [首次指南](create/index.md) · [下载源码 ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/heads/main.zip) · [离线使用](docs/offline.md) · [开发文档](docs/README.md) · [迭代计划](docs/roadmap.md) · [贡献](.github/CONTRIBUTING.md) · [许可](LICENSE)
