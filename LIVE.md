# AICookie 现场创作｜说出想法，玩到自己的游戏

在能编辑本机文件和运行终端的 Codex、Antigravity（反重力）等编程工具里，新建本机任务。把下面这段发给它，最后一句换成你的想法就好。

> 请按 https://aicookie-play.ethanc2025.chatgpt.site/live/ 用 AICookie 官方开发资源，在我的电脑上完成游戏，做好后直接打开给我玩。我想让驯鹿在冰面上刹车，停得越靠近烟囱，分数越高。

如果工具已经能识别本项目的 [aicookie-game](.agents/skills/aicookie-game/SKILL.md)，直接说「用 aicookie-game 做一款圣诞灯光记忆游戏」。没想好也可以说「帮我想三个有趣的圣诞游戏」。

**接下来的操作只有试玩和提意见。** 等游戏在浏览器打开，用方向键和 A、B、Y、X 玩一局。告诉助手最想改的一处，例如「刹车太灵了，再滑远一点」。保持页面打开，助手改完重新编译后，游戏会更新。11:30 请朋友玩完一局并重开。

## 编程助手执行说明

按 [aicookie-game](.agents/skills/aicookie-game/SKILL.md) 完成。收到链接时直接读取并执行，不要求参与者先安装 Skill。未发现本地工程时，助手自行取回官方 Starter。用同一台电脑上的独立工程保存源码和素材，保留已有文件。

- 在工程根目录运行 `python tools/workshop.py init`，修改 `my-game/game.c`。
- 首次和每次修改后运行 `python tools/workshop.py build --play`。编译与校验通过后自动启动或复用本机预览。无需人工处理构建产物。
- 自动打开受阻时，给本人脚本输出的本机试玩链接。详细排查见[本机预览](docs/development/engineering/simulator-testing.md)。若工具只能远程执行，先切回本机任务。
