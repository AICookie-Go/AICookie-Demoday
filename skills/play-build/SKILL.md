---
name: play-build
description: 按项目类型区分 AICookie 源码试玩、根目录 LVGL 练习构建与正式 M1 固件，核对产物及验证证据。
---

# 构建与验证

先核对[工程规则](../../AGENTS.md)、当前源码和目标。仅需要试玩时，走 [m1-create](../m1-create/SKILL.md)。`workbuddy.py` 生成临时主机程序，不生成掌机 BIN。

## M1 独立应用

先按[环境技能](../play-setup/SKILL.md)检查本次目标，复用已有结果。核对源码与已试玩的版本一致，保留个人修改。按 [M1 工程指南](../../tools/m1_play/README.md)选择下表的一条命令，替换实际文件名。Windows 用 `py -3`。

| 需求 | 命令 |
| --- | --- |
| 只要应用 BIN | `python3 tools/m1_play/flow.py build --source ideas/light-box.c` |
| 出包并预览 | `python3 tools/m1_play/flow.py build --source ideas/light-box.c --preview --open` |
| 已有可信 M1 应用 | `python3 tools/m1_play/flow.py preview --bin "实际应用.bin" --open` |

仅缺预览件时继续独立构建。组合命令若在预览阶段失败，先核对并保留已生成的 BIN 和 build-report.json。补齐面板后直接用同一 BIN 预览。不要重复构建、覆盖原工程或停止源码试玩。

报告源码与 BIN 的 SHA-256、目标、路径、大小、实际加载与输入反馈。未进编译要说明阻塞，未观察到页面要写明。禁止使用根目录练习镜像代替 M1，禁止按 IDF 的通用烧录提示写整机。设备安装与发布另需授权。

## 根目录 LVGL 练习目标

仅用于练习工程和组件验证。匹配的 ESP-IDF 版本为 6.0.1，目标为 ESP32-S3。先根据 [play-setup](../play-setup/SKILL.md) 核对环境，再按任务选择命令。

```sh
bash tools/validate.sh --static
bash tools/build_all.sh
```

前者运行仓库检查及主机测试，后者构建根目录工程并核对架构。保留匹配版本的 ELF、MAP 与日志以便排错。**该工程的独立应用和合并镜像均为练习产物，不可上传创作者中心或安装到正式 M1。**

## 交接

使用 [AI 开发指南](../../docs/development/ai-guide.md) 的验证记录格式。构建任务在交付本机结果后结束，设备测试和发布均须另有明确请求。
