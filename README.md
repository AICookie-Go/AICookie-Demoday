# AICookie 创作者仓库

把一个想法做成掌机上的游戏或小工具。先在电脑上体验第一版，再和 WorkBuddy 或 Codex 一起改。作品是一份保存在本地的 C 源码。

## 复制给 AI，从一句话开始

在编程工具中选一个本机文件夹，复制下面的内容。最后一行换成自己的想法。

```text
请阅读 https://raw.githubusercontent.com/AICookie-Go/AICookie-Demoday/main/create/index.md
在当前本机目录获取或复用 https://github.com/AICookie-Go/AICookie-Demoday
按仓库里的 AGENTS.md 为我创作一款 AICookie 作品，保留已有文件。
请完成环境检查、源码编写、编译和本地试玩。告诉我操作方法和实际测试结果。
先停在试玩，不上传、不推送、不操作设备。
我的想法是：左右移动篮子接星星，连续接住五颗获得奖励，漏三颗结束，按 A 再来。
```

**首次使用**　需要 Python 3.9+、系统 C 编译器和浏览器。试玩不需要 ESP-IDF、AICookie 账号或掌机。只运行自己信任的源码。已有项目可以直接让 AI 继续修改。

[新手指南](WORKBUDDY.md)　[下载整仓 ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/heads/main.zip)　[离线包与校验](docs/offline.md)　[给 AI 的执行说明](create/index.md)　[可用接口](docs/sdk.md)

## 先试一个现成作品

下载并解压整个仓库，在根目录选一条命令运行。Windows 把 `python3` 换成 `py -3`。

| 作品 | 可以怎么改 | 运行命令 |
| --- | --- | --- |
| [接星星](examples/original/falling_star.c) | 加连击、调速度、改失败条件 | `python3 workbuddy.py examples/original/falling_star.c` |
| [九宫格点灯](examples/original/glow.c) | 换初始图案，增加步数挑战 | `python3 workbuddy.py examples/original/glow.c` |
| [像素画板](examples/original/ink.c) | 加颜色、画笔和橡皮擦 | `python3 workbuddy.py examples/original/ink.c` |

完成后按 Ctrl+C 退出。自己的作品放在 `ideas/`，默认不进入 Git。想换一个 AI 继续改？使用 [handoff 生成带版本号的交接指令](WORKBUDDY.md#换一个-ai-继续改)。完整操作见[示例目录](examples/README.md)。

## 选择开发路径

| 要做什么 | 从哪里开始 | 能得到什么 |
| --- | --- | --- |
| 用 AI 做原创游戏或工具 | [创作入口](create/index.md) 和 [play.h](tools/m1_play/open/play.h) | 一份能在本机继续修改的 C 文件 |
| 扩展图形、输入和音频 | [接口与能力表](docs/sdk.md) 和 [运行模块](main/play_runtime/README.md) | 现有接口、实现位置与需要补的能力 |
| 研究 ESP32-S3、LVGL 和板级组件 | [练习模板](templates/README.md) 和 [构建指南](docs/development/engineering/build-and-test.md) | 独立的练习固件，不能安装到正式 M1 |
| 评估作品上机 | [M1 工程要求](tools/m1_play/README.md) 和 [交付条件](docs/platform/内容包格式与上架.md) | 匹配授权 SDK 后的独立应用候选，真机另验 |
| 反馈问题或贡献代码 | [支持](.github/SUPPORT.md) 和 [贡献指南](.github/CONTRIBUTING.md) | 可复现的反馈、样例、经验或 PR |

**注意用途。** 根工程编译的是 LVGL 练习项目。要继续开发自己的原创作品，请保留 `ideas/` 中的源码。正式 M1 的按键、首次启动确认和返回 Launcher 仍需同版本真机验证。正式构建依赖对应板型的 SDK 和 Launcher，仓库不附私有 SDK、凭据或设备备份。

[仓库结构](docs/architecture.md)　[完整文档](docs/README.md)　[协作规则](AGENTS.md)　[MIT 许可](LICENSE)
