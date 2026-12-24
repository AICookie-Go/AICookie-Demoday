# 固件预览套件接入规范

正式文件待交付。此目录对应原有固件模拟器，独立于源码试玩和 M1 构建工具链。

- `panel/s3_simulator.py` 及其依赖。参考面板导入 launcher_s3_preview.py、runtime_paths.py、browser_app.py，提供 s3_simulator.html 和 browser-transport.js。若版本需要额外模块、静态文件或低延迟补丁，一并提供并说明依赖。
- `emu/` 包含同版 emu-worker.js、pkg/esp_emu.js、pkg/esp_emu_bg.wasm、vendor/esp_cosim_pb.js、boot/bootloader.bin、boot/partition-table.bin。boot 文件只供仿真。提供匹配的 worker、版本和校验清单，避免依赖缺失的补丁。
- 说明桌面系统、Python 版本、启动方式和许可。面板接受 --app、--app-name、--browser-runtime、--port 和 --lcd-endian be，在本机回环地址运行，输出访问地址并可从 /device/app 回读同一份镜像。

先用已知的 M1 应用镜像核对摘要，再检查页面、输入和颜色。无需 ESP-IDF 或实体设备。请勿在这里存放私人作品、固件备份或未授权的资源。
