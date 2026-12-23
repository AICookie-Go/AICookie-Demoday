# 环境准备

普通创作从[新手指南](../../../WORKBUDDY.md)开始。缺少乐鑫工具不影响本地单文件开发。下载或变更环境前说明用途和影响，已有安装可以共存。

| 目标 | 自检与准备 |
| --- | --- |
| 电脑创作 | Python 3.9+ 和系统 C11 编译器，在仓库根运行 `python3 tools/creator.py doctor`，再用 `check` 检查单个作品。Windows 使用 `py -3` |
| 根目录练习 | 按[乐鑫指南](https://docs.espressif.com/projects/esp-idf/en/v6.0.1/esp32s3/get-started/index.html)准备 ESP-IDF 6.0.1、ESP32-S3 和 Xtensa 工具链。打开已激活的 IDF 终端，运行 `python tools/aicookie.py doctor`。若工具提示路径不兼容，另取一份无空格、纯英文路径的练习工程。项目配置见 [project.json](../../../project.json) |
| M1 独立应用 | 除对应版本 IDF，还需匹配的 M1_KIT、M1_PANEL 和 M1_RUNTIME，见[工程清单](../../../tools/m1_play/README.md)。工程脚本需要 Bash |

没有 Git 时可用[离线包](../../offline.md)。首次编译根固件可能需要组件管理器获取 LVGL。网络不稳定时优先使用已有的可信缓存，避免修改全局代理和 Git 配置。
