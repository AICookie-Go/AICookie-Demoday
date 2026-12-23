# AICookie 一句话创作入口

给可以在作者电脑上操作工作区的 WorkBuddy、Codex 及其他编程助手。使用此入口时，把原始创意连同作者明确的按键、玩法、美术和限制一起保留。

## 接手工作区

1. 先看当前目录。已有 `workbuddy.py`、`AGENTS.md`、`tools/m1_play/open/play.h`、`tools/creator.py` 和 `templates/original/play.c` 就复用这份工程，先确认改动。旧版缺少文件时，在相邻的新目录获取完整版本，保留原作与旧环境。已有离线包也可直接用。不要自动拉取覆盖文件。
2. 空目录可以在其中执行 `git clone https://github.com/AICookie-Go/AICookie-Demoday.git`，随后进入 `AICookie-Demoday`。没有 Git 时用[完整压缩包](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/heads/main.zip)，解压到新的子目录。已有同名非项目文件夹时换目录。网络不可用时优先查找作者给的离线包。记录实际提交号或压缩包摘要。
3. 阅读本地 [AGENTS.md](../AGENTS.md)、[原创技能](../skills/m1-create/SKILL.md) 和 [play.h](../tools/m1_play/open/play.h)，运行 `python3 tools/creator.py doctor`。Windows 使用 `py -3`。只需要 Python 3.9+、可编译 C11 的工具和现代浏览器。缺依赖时只说明缺项、用途、安装范围和下一步，在收到相应授权后操作。无需安装全局 Skill、登录 AICookie、连接设备或配置 ESP-IDF。

## 创作一份可以继续修改的源码

- 用户已经描述清楚时直接创作。否则先问希望玩家第一下做什么。用一句话交代开始画面、操作反馈、目标和重试方式。
- 先用 `python3 tools/creator.py list` 查看已有作品。新作在 `ideas/` 中使用独立英文文件名，运行 `python3 tools/creator.py new my-play` 可生成空骨架。已有作品保留原路径，编辑前留好可恢复版本。只有明确要求改编示例时才复制示例。不要依赖旧飞行模板。
- 实现 `play_init` 和 `play_tick`。使用 [SDK 接口表](../docs/sdk.md)，按时间差更新，避免阻塞。至少完成一轮可操作的流程。涉及语音、联网或存储先核对能力，未提供接口时说明缺口。
- 先审查代码，再运行 `python3 tools/creator.py check ideas/my-play.c`。将命令中的 my-play 换成实际作品名。主机检查通过后运行 `python3 workbuddy.py ideas/my-play.c`，用终端输出的地址打开页面。已有同一作品的进程时按[新手指南](../WORKBUDDY.md)处理。源码会在作者电脑上原生执行，只运行可信内容。

## 交给作者试玩

核对开始状态、至少一个有效输入、得分或状态变化，以及完成与重开。改动后继续使用同一源码，重新编译并复核原页面的新变化。无法操作浏览器就提供地址，注明哪些没有核验。

简短汇报作品路径、源码 SHA-256 前 12 位、按键、实测结果和未测内容。默认停在本机。只在作者需要固件时查看 [M1 工程要求](../tools/m1_play/README.md)。不要默认上传源码、提交 Git、更改设备、申请发布或发送作品。
