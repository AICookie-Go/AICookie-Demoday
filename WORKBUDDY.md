# 用 WorkBuddy 做第一个玩法

在 WorkBuddy 中打开包含 AGENTS.md 和 workbuddy.py 的整个文件夹。第一次请确认本机有 Python 3.9+、系统 C 编译器和现代浏览器。Mac 可用 Xcode 命令行工具，Linux 可用 GCC，Windows 可用 Python 和 MinGW-w64 GCC（命令中将 python3 改为 py -3）。这一步不用安装 ESP-IDF 或连接掌机。

直接说一句话，例如「做一个九宫格点灯游戏，方向键移动，A 翻转当前灯和相邻灯，全部亮起就赢，B 重开」。Agent 应当写出新规则、启动模拟器，并告诉你如何操作。如果没有响应，检查 WorkBuddy 模型连接和当前文件夹；如果只返回文字，要求它读取根目录 AGENTS.md 并执行源码试玩。不要把私有 SDK 或设备备份发给模型。

看到掌机和「本地源码试玩」后，用方向键和 A、B 玩。也可以点机身。继续说想改的地方，Agent 更新源码、重启原预览并刷新页面。关闭预览进程用 Ctrl+C。端口占用时先确认旧进程属于自己的作品。不要关闭其他人的服务。

## GitHub 打不开时

1. 已有本地目录就直接打开，启动脚本不会拉仓库。首次获取可以向活动组织者索取完整离线 ZIP 和独立提供的 SHA-256。组织者在有网电脑上用 git archive --format=zip --prefix=aicookie-starter/ -o ../starter.zip HEAD 打包已提交的版本。不要压缩个人工作目录。
2. Mac 用 shasum -a 256 starter.zip，Windows 用 Get-FileHash starter.zip，对照可信来源的摘要，一致再解压。中文文件名乱码或解压报错时，用 python3 -m zipfile -e starter.zip 新目录 解压到空目录。保留原包备份。完全离线的机器需提前准备 Python 和编译器。
3. 模型服务不可用时仍能试玩已有作品。在解压后的根目录运行以下任一命令，看到浏览器自动打开，按方向键操作。一次只开一个。用同一端口重新启动源码预览时，原源码页会自动重载。若从旧固件面板切换，请先手动刷新一次。

       python3 workbuddy.py examples/original/ink.c
       python3 workbuddy.py examples/original/glow.c
       python3 workbuddy.py examples/original/falling_star.c

接星星用左右方向键移动，漏三颗结束，A 重开。画板用 A 换色、B 清空。点灯用 A 翻转、B 重开。脚本会在本机执行 C 代码，没有沙箱，只运行已审查的可信源码。无需另装同名 npm 包。

## 想装到掌机时

源码试玩模拟绘制、按键和短音，字体、时序、音色与真机会有差异。不会生成设备固件。点击「推送到设备」查看下一步。请让 Agent 按 [M1 固件指南](tools/m1_play/README.md) 检查正式 SDK 和 IDF 6.0.1，构建同一份源码并预览固件。仅在你确认该固件版本和目标设备后执行临时安装，结束后校验恢复。未配齐时停在源码试玩，不要写入其他板型固件。
