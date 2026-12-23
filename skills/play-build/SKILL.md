---
name: play-build
description: 按项目类型区分 AICookie 源码试玩、根目录 LVGL 练习构建与正式 M1 固件，核对产物及验证证据。
---

# 构建与验证

先核对[工程规则](../../AGENTS.md)、当前源码和目标。仅需要试玩时，走 [m1-create](../m1-create/SKILL.md)。`workbuddy.py` 生成临时主机程序，不生成掌机 BIN。

## 正式 M1 目标

仅在作者明确需要固件且本地具备匹配的 SDK 与配套工具时，按 [M1 工程指南](../../tools/m1_play/README.md) 构建。核对指向的源码就是已试玩的文件。下面的示例需替换为实际路径。

```sh
bash tools/m1_play/create.sh --source "$PWD/ideas/light-box.c"
```

记录实际工程目录、目标、版本、独立应用镜像的文件大小与 SHA-256。配套条件不足时保留源码并列出缺项。不要从其他工程复制引脚、分区、设备备份或系统数据。不要把构建、文件校验或网页加载成功写成正式设备验收。

## 根目录 LVGL 练习目标

仅用于练习工程和组件验证。匹配的 ESP-IDF 版本为 6.0.1，目标为 ESP32-S3。先根据 [play-setup](../play-setup/SKILL.md) 核对环境，再按任务选择命令。

```sh
bash tools/validate.sh --static
bash tools/build_all.sh
```

前者运行仓库检查及主机测试，后者构建根目录工程并核对架构。保留匹配版本的 ELF、MAP 与日志以便排错。**该工程的独立应用和合并镜像均为练习产物，不可上传创作者中心或安装到正式 M1。**

## 交接

使用 [AI 开发指南](../../docs/development/ai-guide.md) 的验证记录格式。构建任务在交付本机结果后结束，设备测试和发布均须另有明确请求。
