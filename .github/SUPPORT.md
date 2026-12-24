# 遇到问题

用 `python3 tools/creator.py version` 或 [VERSION](../iterations/VERSION) 查看工具链版本。需要重现旧问题时，从[版本记录](../iterations/README.md)下载对应代码。

首次准备电脑请看[分系统环境配置](../docs/development/engineering/host-setup.md)，缺 Python 也可以开始。已有环境时在工程根目录按目标诊断。

| 现象 | 处理方法 |
| --- | --- |
| 无法访问 GitHub | 拿到[离线包](../docs/offline.md)并解压到新文件夹 |
| 没有编译器、页面没启动、看到旧作品 | 按[新手指南](../WORKBUDDY.md)核对命令、文件路径和当前进程 |
| 代码编译出错 | 查看[可用接口](../docs/sdk.md)，对照[示例](../examples/README.md)检查函数签名 |
| 想拿到掌机安装包 | 先确认[固件环境](../docs/development/engineering/environment-setup.md)，就绪后再[构建](../docs/development/engineering/build-and-test.md)。练习工程的 BIN 不能安装到正式 M1 |

仍然遇到问题时可以[提交问题或建议](https://github.com/AICookie-Go/AICookie-Demoday/issues/new/choose)。提供操作系统、仓库提交号或 ZIP 摘要、最小复现步骤和第一条有效错误。公开前删去用户名、完整本机路径、设备信息与账号凭据。涉及安全问题请按[安全策略](SECURITY.md)私下反馈。
