# 12.20 现场创作｜做一款圣诞掌机游戏

每人独立创作，玩法自由。把[这个仓库](https://github.com/AICookie-Go/AICookie-Demoday)和一句想法发给自己电脑上的 AI 编程助手，就可以开始了。

> 请基于这个仓库做一款圣诞雪橇游戏。按 A 刹车，停得越靠近烟囱，分数越高。做好后打开给我玩。

还没想好，可以让助手给你三个点子。11:30 开始展示。

## 编程助手执行说明

先读 [AGENTS.md](AGENTS.md)，按仓库里的 [aicookie-game](.agents/skills/aicookie-game/SKILL.md) 直接开发。未发现本地工程时，助手自行取回官方 Starter。用同一台电脑上的独立工程保存源码和素材，保留已有文件。

- 在工程根目录运行 `python tools/workshop.py init`，修改 `my-game/game.c`。
- 首次和每次修改后运行 `python tools/workshop.py build --play`。编译与校验通过后自动启动或复用本机预览。无需人工处理构建产物。
- 自动打开受阻时，给本人脚本输出的本机试玩链接。详细排查见[本机预览](docs/development/engineering/simulator-testing.md)。若工具只能远程执行，先切回本机任务。
