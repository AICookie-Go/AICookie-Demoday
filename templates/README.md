# 先选创作入口

| 想做的事 | 在哪里改 | 如何验证 |
| --- | --- | --- |
| 让 AI 做一个新玩法、专注钟或互动看板 | 用 [单文件模板](original/play.c) 在 `ideas/` 创建作品，依赖 [play.h](../tools/m1_play/open/play.h) | 从根目录运行 `python3 workbuddy.py ideas/my_play.c`，文件名换成自己的 |
| 开发 ESP-IDF 与 LVGL 界面或组件 | 使用本目录的 [最小固件模板](minimal-play/play_main.c)，生成独立的 `main/plays/<name>.c` | 核对 [CMake 入口](../main/CMakeLists.txt)，在匹配的 ESP-IDF 环境构建和验证 |
| 将单文件玩法适配正式 M1 | 沿用同一份作者源码，先核对[仓库内 M1 套件](../sdk/m1/README.md)交付状态 | 按 [M1 固件指南](../tools/m1_play/README.md) 验证候选固件，另记设备结果 |

## 原创单文件

`play_init()` 设置初始状态、绘制首屏。`play_tick(ms, held, pressed)` 根据时间和按键推进规则，使用 `present` 提交变化区域。先定好第一次操作、结果反馈、失败或完成条件和如何重来。按需要参考[可试玩样例和用例](../examples/README.md)。

从根目录运行 `python3 tools/creator.py new my-clock` 可创建 `ideas/my-clock.c`。已有作品直接[续改原作](../docs/development/project-handoff.md)，无需再次生成。多文件、第三方组件或联网需求先查[接口与工程支持](../docs/sdk.md)。

## LVGL 开发区

在独立工作副本中先看 [生成脚本](../tools/new_play.sh)。从仓库根目录执行 `bash tools/new_play.sh focus-clock` 会复制模板，并改写 `AICOOKIE_PLAY_SRC`。修改生成的文件，原模板留给下一个作品。用 `bash tools/new_play.sh --list` 核对当前入口，用 `--reset` 切回默认演示，已有作品文件保留。

- 将计数器的 `s_count` 换成作品自己的状态，在 `on_key()` 里处理操作，在 `build_ui()` 里重新设计页面。每次确认只消费一次按下事件。
- 保留输入回调投队列、主循环更新 LVGL 的分工。需要更多组件时查 [组件入口](../components/README.md)。
- 改模板只影响之后生成的新副本。根目录固件使用 `app_main()`，不能交给单文件预览器。练习镜像不可当成正式 M1 安装包。
