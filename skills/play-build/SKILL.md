---
name: play-build
description: 从指定作品源码生成 M1 独立应用 BIN，或按明确请求验证根目录练习固件。仅试玩、续改、诊断环境或预览现有 BIN 时跳过。
---

# 构建与交付

## 先判断有没有必要构建

- **源码依赖 `play_services.h`**　[联网和存档](../../docs/development/services.md)只支持电脑，说明限制即可。无需安装工具链，不自动改写作品。
- **已有 BIN，只想预览**　直接按[固件预览](../../docs/development/engineering/simulator-testing.md#预览已有-bin)核对已有镜像，无需作品源码。
- **已有作品，只想在电脑上看效果**　用 `python3 workbuddy.py "实际作品.c"` 打开可信的原文件，不创建新作品。
- **只要求准备或检查**　按[环境技能](../play-setup/SKILL.md)中匹配的一行执行后结束。

## 从源码生成 M1 应用

1. 确认创作者选定的源码与预期版本，保留当前修改。按[选包表](../../sdk/m1/README.md#选包表)核对主板、屏和布局。明确 1.2.1 IPS 用 `--hardware m1-121-ips`。旧作沿用[升级提示词](../../IPS.md)的原作保护与检查，无法判断目标时先核实。普通单文件使用仓内 [M1 V1.1 联调 Game SDK](../../sdk/m1/README.md) 和 `--source`。有可用环境时直接读[构建与测试](../../docs/development/engineering/build-and-test.md#生成独立应用)。首次准备、换机或报缺项时才转[环境准备](../../docs/development/engineering/environment-setup.md#先检查现有环境)，解决后从本步继续。
2. 根据请求选择只构建或构建并预览。缺预览工具不影响构建。只出包时不启动面板。
3. [核对本次结果](../../docs/development/engineering/build-and-test.md#核对本次结果)。核对报告的 `hardware`、`panel`、`lcd_verified` 和分区扇区摘要。交付本次工程、源码摘要、应用 BIN 路径、目标、模块版本、大小和摘要。若预览失败，保留已成功的产物，使用原 BIN 恢复。不把旧包当作本次结果。
4. 只有备份需求才导出源码 ZIP。没有产生 BIN 时明确记录未完成的固件任务和恢复步骤。联调套件仅用于构建，不执行设备写入。练习包不得代替 M1，构建和预览均不包含安装、推送或发布授权。

## 仅在明确维护 LVGL 根工程时

依照[根目录练习与仓库检查](../../docs/development/engineering/build-and-test.md#根目录练习与仓库检查)执行匹配目标的命令，保留报告与同版 ELF、MAP。练习镜像不用于 M1。
