# 三个单文件玩法

想看一段 C 能做什么，先选一个例子。每个文件都独立实现 [play.h](../tools/m1_play/open/play.h) 的 `play_init` 和 `play_tick`。在仓库根目录运行一条命令即可。本机需要 Python 3.9+、C 编译器和浏览器，无需 ESP-IDF 或设备。程序直接在本机执行，只运行已审查的可信源码。

| 作品 | 从根目录运行 | 试一试 | 可以学到什么 |
| --- | --- | --- | --- |
| [画板](original/ink.c) | `python3 workbuddy.py examples/original/ink.c` | 点按方向键留下轨迹，A 切换颜色，B 清空 | 保存位置和当前颜色，只提交变动的小区域 |
| [九宫格点灯](original/glow.c) | `python3 workbuddy.py examples/original/glow.c` | 方向键移动，A 翻转当前格和相邻格，B 重来 | 用 9 个二进制位表示灯的状态，按一次只计一步 |
| [接星星](original/falling_star.c) | `python3 workbuddy.py examples/original/falling_star.c` | 按住左右键移动篮子，漏三颗结束，A 重开 | 用毫秒差累积位移，更新新旧位置，处理得分、难度和结算 |

**可复现的小测试**　点灯初始选中正中。依次按 A、上、左、A、下、下、右、右、A。按规则，这三次翻转应使九盏灯全亮，出现 `YOU WIN!` 且步数为 03。按 B 应回到 00。这里给出的是源码推导的预期，实际验收请记录所测版本和画面。

## 把想法交给 AI

> 在 ideas/ 下新建一个独立的专注计时器。A 开始或暂停，B 归零。每完成一分钟，画一片新叶子并响一声。暂停时不计时。先把每分钟缩短为五秒做测试，验证后恢复原时长。

让 AI 按 [原创玩法说明](../skills/m1-create/SKILL.md) 写新文件，保留示例原件。每次修改都要重新运行对应源码。用 Ctrl+C 结束自己的预览，再在同一端口加 `--no-open` 启动，可沿用原页。端口被其他程序占用时用 `--port 0` 并打开新地址。Windows 把 `python3` 换成 `py -3`。更多操作见 [WorkBuddy 指南](../WORKBUDDY.md)。
