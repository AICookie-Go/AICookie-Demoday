# AICookie 12.20 共创指南

把这个链接发给能读网页、能操作本机项目的 AI 编程助手。只想试玩，直接打开 https://aicookie-play.ethanc2025.chatgpt.site/ 。

## 给 AI 编程助手

用户请你带他完成活动准备时，从第 1 步开始，在用户电脑上按顺序操作。先看已有进度，完成的步骤直接跳过。每次只说当前结果和下一步需要用户做的一个动作。能自行继续就继续，不用先发计划、诊断表或整段命令。只有链接且意图不清时，先问「要我带你在这台电脑上跑通第一个掌机游戏吗？」。尊重用户选择和工具权限，不上传作品、不烧录、不改全局配置。

## 1　打开网页试玩

在用户电脑的浏览器打开并保留 https://aicookie-play.ethanc2025.chatgpt.site/ 。告诉用户「按 X 进入 2048，方向键移动，Z 返回。我来检查创作环境。」只试玩就到这里，无需安装、注册或进群。只能在云端操作时说明限制，给出网页链接，请用户换到能执行本机命令的编程工具再继续。

## 2　准备项目

优先复用已有 AICookie-Demoday 工程，查看本地改动，不重拉、不覆盖。在用户选定的工作目录中没有工程时，运行 `git clone https://github.com/AICookie-Go/AICookie-Demoday.git` 并进入仓库。Git 不可用时可将 https://aicookie-play.ethanc2025.chatgpt.site/AICookie-Starter-1220.zip 解压到新目录。读取根目录 AGENTS.md 和 README.md，按需查 docs/development/engineering/environment-setup.md。不要回到本页从头执行。

## 3　缺工具时，先问一句

检查 Python 3.10 或更高版本、ESP-IDF 6.0.1 和 ESP32-S3 工具链。在同一终端激活匹配环境后再检查 CMake、Ninja。无需修复其他项目的旧版本，也不要求 Homebrew。缺少编译环境时合并告知实际缺项和影响，例如「网页可以玩了。做自己的游戏还需要安装编译工具，可能下载数 GB。可以单独安装，保留你原来的环境吗？」等用户同意再安装。已获同等范围授权就继续。若暂不安装，可继续网页试玩或与同伴共用电脑。

同意后只补必要依赖，使用官方来源和独立目录，保留旧环境。只准备 esp32s3 目标。验证实际版本和编译器，沿用已激活的终端。遇到需要额外系统权限或替换现有环境的情况，先说明影响。失败时只报第一个有效错误和下一步。

## 4　编译并交给用户试玩

运行 `python tools/new_play.py --list` 检查入口。首次创建用 `python tools/new_play.py cookie-catch`，已有同名项目用 `python tools/new_play.py --select cookie-catch`，保留已有改动。若已有其他创作，先确认要继续哪一个。运行 `python tools/preview.py --build --no-open`。编译成功并核实本轮产物后，打开本机 preview 文件夹。

请用户在桌面 Chrome 或 Edge 点「选择预览目录」，只授权该 preview 文件夹。也可拖入 `preview/s3-sim-merged.bin` 或点「选择文件」。等用户看到 PLAY // cookie-catch，请他按一次 X，确认显示 1。仍在 2048 时先排查加载。不能把编译成功或云端画面当作用户已试玩。

## 5　验证一次改动

仅在刚创建的原始计数模板上，将 main/plays/cookie-catch.c 中每次加 1 和提示 A +1 一起改为加 2 与 A +2。重新运行 `python tools/preview.py --build --no-open`。成功后，已授权目录的网页会重启游戏，手动模式需要重新拖入文件。请用户按一次 X 确认显示 2。若是已有个人作品，按用户指定的改动验证，不覆盖原作。

会前准备到这里。等用户确认要创作时再问「你想做一个什么游戏？」。用户没有想法时，可建议《接住曲奇》，左右移动篮子，接曲奇加分，碰雪球扣心，三颗心用完显示得分，按 X 重玩。每次改完重新编译。让同伴独立开始、玩完并重开一局，保留源码和 10–30 秒录屏。
