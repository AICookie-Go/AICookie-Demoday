# 用 WorkBuddy 或 Codex 做第一个作品

在编程工具里选一个电脑上的工作目录。已下载仓库时选择同时包含 `AGENTS.md` 和 `workbuddy.py` 的文件夹。已有项目无需再下载。第一次从空目录开始，复制[首页指令](README.md#复制给-ai)即可。没写想法时，助手会先问你。

## 第一次说什么

> 做一个九宫格点灯游戏，方向键移动，A 翻转当前灯和相邻灯，全部亮起就赢，B 重开。请按 AGENTS.md 直接实现并启动本机试玩。

如果 AI 只给出文字，告诉它“请在这个文件夹里写源码并运行”。想换玩法，直接描述第一步操作、结果和目标。例如让画板记录每天喝水的杯数，或把接星星改成分类回收。

也可以做工具，比如“做一个秒表，A 开始、暂停或继续，暂停时按 B 清零”。可按[能力索引](examples/README.md)查看现有例子。

## 如何改第二版

> 保留刚才的作品和操作。加入步数显示，赢了以后告诉我用了几步。请在同一份源码上改，重启原试玩页并验证。

作品在 `ideas/` 下，默认不会提交 Git。续改时直接说作品名和修改内容，不必重复首次指令。若要再做一件，明确说“新建”，原作留在原处。把完整项目文件夹留在电脑上。换一个 AI 继续时，把这个文件夹和作品名交给它。只移动源码时也要保留版本、玩法说明和素材授权。

如果旧地址仍显示上一版，让助手用当前源码重新启动，打开新打印的网址并核对 `/status` 的源码摘要。别关掉其他作品的窗口。

## 换一个 AI 继续改

在原工程根目录让 AI 执行下面的命令，换成你的实际文件名。

```sh
python3 tools/creator.py handoff ideas/my-star.c
```

命令会打印一段可复制的指令，包含相对路径、当前源码和接口的 SHA-256。它不包含源码正文，也不会上传文件。让新助手打开**同一份本地工程**，粘贴这段话，在最后补充修改要求，例如“每接五颗星，奖励一次漏接机会，其他规则不动”。若文件已变，先核对最新版本。

换电脑前先[备份自己的源码、用例和素材](docs/development/project-handoff.md#备份作品)。运行 `python3 tools/creator.py version` 查工具链版本，从[版本记录](iterations/README.md)取得同版仓库，按[恢复步骤](docs/development/project-handoff.md#换电脑后恢复)继续。下载官方 ZIP 无法找回本机作品。

## 第一次准备电脑

告诉 AI「请按仓库的电脑试玩环境教程检查这台电脑，只准备源码试玩需要的工具，完成后继续刚才的作品」。已有工具可以复用。需要安装时按提示确认系统权限，助手负责复查。没有 Python 也能按 [Mac 和 Windows 教程](docs/development/engineering/host-setup.md)开始。

## 自己跑一遍

首次试玩需要 Python 3.9+、本机 C 编译器和现代浏览器。macOS 可用 Xcode 命令行工具，Linux 可用 GCC，Windows 可尝试 MinGW-w64 GCC，把示例的 `python3` 换为 `py -3`。Windows 的完整交互流程仍待实机验证。不需要账号、设备、ESP-IDF 或额外的 npm 包。

```bash
python3 tools/creator.py doctor
python3 tools/creator.py list
python3 tools/creator.py new my-star --from-example falling_star
python3 tools/creator.py check ideas/my-star.c
python3 workbuddy.py ideas/my-star.c
```

同名时停止，原文件不变。已经创建过的作品从检查命令继续。左右移动接星星，漏三颗结束，按 A 重开。编译和玩法结果分别记录。这个程序直接运行本机 C 代码，没有隔离沙箱，只使用自己信任的源码。

想单独核对逻辑，可让助手按[作品测试说明](docs/development/behavior-tests.md)执行本机回放。结果与浏览器实际试玩分别记录。

## 常见情况

| 情况 | 处理方式 |
| --- | --- |
| GitHub 暂时不可用 | 使用完整[离线包](docs/offline.md)。编译工具须已准备好。模型服务需要单独的网络连接 |
| 没有自动开网页 | 打开终端实际输出的本机网址，确认能按键和看到变化 |
| 端口已占用 | 不结束其他人的进程。在命令末尾加 `--port 0`，使用新地址 |
| 改完仍是旧版 | 保存后在自己的运行终端按 Ctrl+C，再用原命令、同端口加 `--no-open` 启动。原源码页会重新连接。必要时手动刷新 |
| 缺少硬件能力 | 先看[接口清单](docs/sdk.md)。[联网和存档](docs/development/services.md)可在电脑上用，掌机端仍待接入。麦克风需额外接口 |

## 满意后再考虑掌机

**原玩法换屏时**　复制[旧作升级提示词](IPS.md)。如果已经确认是 1.2.1 IPS，可直接说“保留当前玩法，用 `--hardware m1-121-ips` 重新出包，检查源码摘要、IPS 初始化表和存档分区，给我 BIN 与报告，不刷机。”其他版本按[选包表](sdk/m1/README.md#选包表)核实。

- [Game SDK](sdk/m1/README.md) 已随本版提供。第一次请助手按[环境准备](docs/development/engineering/environment-setup.md)复用或补齐 ESP-IDF 6.0.1。已配置就直接[生成 BIN](docs/development/engineering/build-and-test.md#生成独立应用)。旧版工程缺套件时，[保留原目录并迁移作品](docs/development/engineering/environment-setup.md#旧版工程如何升级)。
- 完成时会得到 `authored_play.bin` 和构建报告。只有源码 ZIP 时，作品已经备份，掌机固件还没生成。
- 本机试玩页的设备按钮只显示说明。联调包不直接写机。[预览已有 BIN](docs/development/engineering/simulator-testing.md#预览已有-bin) 另需预览工具，目前尚未随仓提供。
