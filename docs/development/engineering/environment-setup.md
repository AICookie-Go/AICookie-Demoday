# 12.20 AICookie 共创活动 · 环境准备

**只想先玩一局，直接打开[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)。** 手机点屏幕上的机身按键，电脑点一下游戏画面再按 X。试玩公开 Starter 示例无需安装 ESP-IDF、连接掌机或登录社区。

## 用自己的电脑编译

用任意能打开本地文件夹、执行本机命令的 AI 编程工具。在项目根目录应能看到 `main/`、`tools/` 和 `CMakeLists.txt`。如果当前窗口只在云端执行，请把项目下载到电脑，在本机终端运行下面的命令。

1. 准备 **ESP-IDF 6.0.1** 和配套的 ESP32-S3 工具链。先检查已有环境，缺少依赖时说明下载内容并征得确认。保留其他已装版本。首次构建可能联网获取 LVGL 8.4.0，建议会前完成。
2. 在执行构建的同一终端激活环境。macOS / Linux 运行 `source "$IDF_PATH/export.sh"`，若未设置 `IDF_PATH`，改用实际安装目录里的 `export.sh`。Windows 打开官方 ESP-IDF 6.0.1 命令提示符或 PowerShell，切到项目目录，使用已激活环境里的 Python。Windows 原生构建尚未在 Windows 电脑实测。
3. 检查下面的输出。确认 Python 来自 IDF 环境、IDF 版本正确、编译器能执行。

```sh
python -c "import sys; print(sys.executable)"
idf.py --version
xtensa-esp32s3-elf-gcc --version
```

## 交给 AI 的第一条指令

> 请在我的电脑上检查并激活 ESP-IDF 6.0.1 和 ESP32-S3 工具链，保留已有项目和环境。缺依赖先告诉我。进入仓库根目录运行 `python tools/preview.py --build`，让我在本机浏览器试玩。给我实际生成的文件路径和启动结果。不要烧录、上传或注册社区。

如果命令找不到，先在已激活的终端重试。遇到下载错误，记录第一个失败的组件名和报错。编译成功后按[网页版试玩步骤](simulator-testing.md)加载自己的固件。
