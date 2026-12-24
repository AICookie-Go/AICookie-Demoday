# 活动离线创作包

活动复测请从[版本目录](../iterations/README.md)选固定标签。解压后读 `iterations/VERSION` 或运行 `python3 tools/creator.py version` 核对工具版本。另存 ZIP 摘要，[个人作品单独备份](development/project-handoff.md)。

## 收到 ZIP 后

1. 优先使用组织者提供的版本 ZIP 和同名 `.sha256` 文件。macOS 在下载目录使用 `shasum -a 256 -c 文件名.zip.sha256`，Linux 使用 `sha256sum -c 文件名.zip.sha256`，Windows 使用 `Get-FileHash 文件名.zip -Algorithm SHA256` 对照摘要。若收到的是 Actions 外层压缩包，先解压一层。
2. 解压到新目录。已有创作时先备份 `ideas/`，不要把新版本覆盖到旧目录里。打开包含 `workbuddy.py` 的文件夹。
3. 直接描述需求，让助手按本地 [README](../README.md) 和 [AGENTS](../AGENTS.md) 接手。已有工程跳过下载和首次教程。断网也可以用本机终端运行以下两条命令。Windows 用 `py -3` 代替 `python3`。

```sh
python3 tools/creator.py doctor
python3 workbuddy.py examples/original/falling_star.c
```

包内有源码、示例、说明、原工作台和 [M1 V1.1 联调 Game SDK](../sdk/m1/README.md)。活动前按[环境指南](development/engineering/host-setup.md)准备 Python 3.9+、可编译 C11 的工具和浏览器。包内没有编译器、AI 模型、ESP-IDF 或固件预览工具。无法访问 GitHub 时收到完整包即可开始。需要联网的模型服务仍要能连通。

## 组织者怎么取包

[静态检查任务](https://github.com/AICookie-Go/AICookie-Demoday/actions/workflows/static-checks.yml)在 main 上成功后保存 `creator-offline-提交号`，保留 14 天。下载后给参与者分发里面的 ZIP 和校验文件。也可以直接下载[当前主分支源码](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/heads/main.zip)，文件名和摘要可能不同。活动前请用同一包在目标系统上至少走一次完整新建和试玩。

维护者可以在确认干净且已审核的目标提交后，按以下步骤本地复现。只归档已提交的文件，个人作品请另行备份。

```sh
python3 tools/aicookie.py test
python3 -m unittest discover -s tools/m1_play
name="AICookie-Demoday-$(git rev-parse --short=12 HEAD).zip"
git archive --format=zip --prefix=AICookie-Demoday/ -o "$name" HEAD
shasum -a 256 "$name" > "$name.sha256"
```

分发前在新文件夹解压，再运行 `python3 tools/creator.py check examples/original/falling_star.c`。记录版本、系统和结果。上述流程不会发布到 CDN、社区或设备。
