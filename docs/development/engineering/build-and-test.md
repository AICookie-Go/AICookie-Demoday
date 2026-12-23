# 构建与验证

在根目录执行。日常单文件创作按[创作指南](../../../WORKBUDDY.md)操作。下面的构建命令供工程开发者使用。

| 命令 | 实际覆盖 |
| --- | --- |
| `python3 tools/creator.py check examples/original/glow.c` | 主机编译和链接该文件，返回源码摘要，不启动作品 |
| `python3 tools/aicookie.py test` | 根目录配置、主机测试、引脚和文档等静态检查 |
| `python3 -m unittest discover -s tools/m1_play` | 原有 WorkBuddy 工作流回归，含本机回环测试和模拟串口夹具。完整用例需要类 Unix 环境 |
| `python3 tools/aicookie.py list` | 核对根 LVGL 工程选中的入口 |
| `python3 tools/aicookie.py build` | 激活 ESP-IDF 6.0.1 后构建当前练习，核对 Xtensa ELF，生成练习镜像与报告 |
| `python3 tools/aicookie.py verify` | 对比镜像及已有报告，排查源码入口切换后误用旧包 |

兼容 `bash tools/validate.sh --static` 与 `bash tools/build_all.sh`。脚本会复用匹配配置的构建目录。版本或配置变更时按诊断保留旧产物后再重配。构建报告位于 `build/practice-report.json`。报告不证明真机通过，练习产物均不可安装至 M1。

构建、主机、交互、设备结果分列。静态检查没有验证中文字形覆盖、全部禁用接口、平台审核或设备行为。正式作品交付见[M1 指南](../../../tools/m1_play/README.md)。
