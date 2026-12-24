---
name: play-setup
description: 首次准备、换机、明确要求检查或工具报错时，只处理该任务缺少的环境。已有可用环境的日常续改跳过。
---

# 按任务准备环境

从当前请求和已有文件选**一行**。只读对应教程。目标已经明确就不要再问。先确认本机或远程、系统、架构和当前终端，复用本次检查结果。避免扫描整盘或修改全局配置。

| 当前任务 | 读取与检查 | 什么时候结束 |
| --- | --- | --- |
| 电脑试玩、主机回放或续改缺工具 | [电脑试玩环境](../../docs/development/engineering/host-setup.md) · Bash 或 PowerShell 入口可在没有 Python 时启动 | C11 探针通过后回到原文件。试玩现有示例不新建，小改不重走首次流程 |
| 首次 M1 出包、构建环境异常 | [固件环境准备](../../docs/development/engineering/environment-setup.md) · `doctor --target build` | 确认构建 SDK 与 IDF。原请求包含出包才继续[构建与测试](../../docs/development/engineering/build-and-test.md#生成独立应用) |
| 预览现有 BIN 受阻 | [固件预览](../../docs/development/engineering/simulator-testing.md#预览已有-bin) · `doctor --target preview` | 只处理面板和运行时，恢复后使用原 BIN |
| 仅准备 IDF 或维护根目录练习 | [单独检查 IDF](../../docs/development/engineering/environment-setup.md#单独检查-esp-idf) | 只说明该工具链状态，不推断 M1 就绪 |

- **仅诊断**时报告检查结果及可行的修复方式后停止。仅准备环境时复验后停止，不启动作品或生成固件。
- **需要安装**时只补缺项，先说明来源、影响和必要授权。保留其他版本和代理。不得索要凭据、设备备份、私仓路径，或把未发布套件的问题转给创作者。
- **恢复任务**时只回到刚才中断的地方。不要重新进入本技能，不为解决一个步骤重复执行已经通过的步骤。分别报告已完成、受阻和未验证的部分。
