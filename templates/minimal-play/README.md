# LVGL 练习模板

适用于根目录 ESP-IDF 练习工程。做单文件原创作品请看[创作者起步](../../WORKBUDDY.md)。

```bash
python3 tools/aicookie.py init tomato-clock
python3 tools/aicookie.py list
python3 tools/aicookie.py test
python3 tools/aicookie.py build
python3 tools/aicookie.py verify
```

新建时会复制 [play_main.c](play_main.c)，把入口切到 main/plays/tomato-clock.c。已有作品用 `python3 tools/aicookie.py select tomato-clock`。运行 `python3 tools/aicookie.py reset` 切回默认示例，原文件保留。

第一次可改计数规则和界面提示，核对按键按下一次只计一次。输入回调只投递事件，LVGL 主循环更新界面。中文先准备所需字形，参见[编码约定](../../docs/development/engineering/coding-conventions.md)。音频和读写由独立适配器处理，参见[现有运行模块](../../main/play_runtime/README.md)。

[准备环境](../../docs/development/engineering/environment-setup.md#单独检查-esp-idf)后再运行构建命令。输出只用于练习固件验证。
