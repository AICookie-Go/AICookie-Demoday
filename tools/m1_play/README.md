# M1 独立应用构建与固件预览

在已配置的工作区直接描述要做的事情，例如「做一个九宫格点灯谜题，方向键移动，A 翻转当前灯和上下左右四盏灯，全部点亮获胜，B 重开」。用户只需描述想法。Agent 按 [m1-create](../../skills/m1-create/SKILL.md) 编写独立的 C 文件，负责状态、规则、布局、按键和反馈。工程提供显示、短音、输入、时间和构建入口。

当前接口见 [play.h](open/play.h)。支持单个 C 文件，320×240 画布、矩形、ASCII 文本、短音、方向键、A/B/MENU/HOME 和毫秒计时。涉及联网、麦克风、存档、自定义字体等能力需另接驱动。运行前审查来源和内容，源码是原生代码，没有安全沙箱。预览不需要 USB。静态画面只在变化时刷新，不能拿飞行玩法的帧率判它失败。

先按 [WorkBuddy 新手指南](../../WORKBUDDY.md) 直接试玩，下面仅供持有匹配套件的工程人员生成和验证 M1 候选。

## 上机前核对

- `flow.py` 对候选文件检查的槽位上限是 `0x260000`（2,490,368 字节）。[平台说明](../../docs/platform/内容包格式与上架.md)中的四槽方案预算为 2,400,000 字节。槽位能容纳文件不代表符合发布预算。交付前要核对实际 SDK、分区表、Launcher 和平台的全部约束。
- 逐项验证按键映射、首启确认、正常退出并返回 Launcher、异常恢复。当前 [M1 适配器](open/game0_main.c)及第四槽临时测试都不能证明这些条件已满足。未核验前只保留候选。

## 按目标准备环境

从仓库根目录运行，Windows 可用 `py -3` 代替 `python3`，新入口无需 Bash。首次使用或缺工具时查[环境指南](../../docs/development/engineering/environment-setup.md)。本版已提供检查和入口，[正式套件](../../sdk/README.md)待补齐。预检缺项返回 2，先看各项的 `status`、`detail` 和 `next`。无需手填三个路径。

| 目标 | 检查命令 | 只依赖 |
| --- | --- | --- |
| 构建候选 | `python3 tools/m1_play/flow.py doctor --target build` | Python、匹配的 ESP-IDF 6.0.1 与 S3 工具、[四槽 SDK](../../sdk/m1/README.md)和组件 |
| 预览候选 | `python3 tools/m1_play/flow.py doctor --target preview` | Python、[面板与运行时](../../sdk/preview/README.md)。只预览不用检查 IDF |
| 同时诊断 | `python3 tools/m1_play/flow.py doctor` | 检查两组，仅用于完整诊断。缺预览工具不影响上面的独立构建 |

`FOUND` 表示结构预检或工具检查通过，不代表源码已经编译或板型已经适配。正式 SDK 待提供时保留本机试玩。若只有旧 SDK，先报缺少的能力，勿自动修改其源码。面板及 SDK 会执行本地代码，只使用可信版本。

## 三种用法

文件名换成作者实际确认的源码或应用。三种方式按需选一种，避免反复出包。

### 只生成 BIN

对照已试玩的源码摘要。只检查构建环境，不要求预览面板。若构建工具缺失，按[环境技能](../../skills/play-setup/SKILL.md)补齐后从这里继续。

```sh
python3 tools/m1_play/flow.py build --source ideas/light-box.c
```

### 预览已有 BIN

确认是来源可信的 M1 独立应用。只检查面板和运行时，不需要源码、编译器或设备。缺少配套工具时保留原 BIN，见[预览套件](../../sdk/preview/README.md)。

```sh
python3 tools/m1_play/flow.py preview --bin "/path/to/authored_play.bin" --open
```

### 构建并预览

```sh
python3 tools/m1_play/flow.py build --source ideas/light-box.c --preview --open
```

- 默认工程放在用户目录 `.aicookie/plays/` 下。每次生成独立目录，保持原 SDK 和作品不变。首次编译可能下载组件。输出 `build-report.json`，包含作品源码摘要（独立 C 作品）、分区表摘要、目标、镜像路径、大小和 SHA-256。构建日志留在工程内。不要照原始日志中的通用整机写入提示烧录。
- 验证 ESP32-S3 应用结构、校验和及摘要，拒绝已知练习工程。结构通过仍须核对来源、板型和 Launcher。组合任务在构建成功后才检查面板。预览失败时保留原文件和报告，修复后运行第二条即可。
- 默认尝试 56997，忙时选择其他可用端口，不关闭原源码试玩。可用 `--port 0` 自动选端口。仅需服务地址时省略 `--open`。回读 `/device/app` 和本地 BIN 摘要一致后输出地址。网页首屏和按键仍需观察。独立预览的日志和摘要另存，不给原工程写入设备验收许可。
- 旧命令 `bash tools/m1_play/create.sh --source "$PWD/ideas/light-box.c"` 仍为组合任务。可在 `--source` 前加 `--build-only`。只有指定原双轨飞行示例时才用 `bash tools/m1_play/create.sh "COOKIE DODGE" "0011011010100101"`，另需原工程的 profile、启动、电池、配置、存储、IMU 和日志接口。

<details>
<summary>维护者调试时如何覆盖位置</summary>

优先级为显式参数、当前进程的环境变量、仓库内默认路径。仅对已知可信的兼容安装使用覆盖。环境变量需绝对路径，错误覆盖不会自动退回其他版本。

| 参数 | 可选环境变量 | 默认位置 |
| --- | --- | --- |
| `--kit` | `M1_KIT` | `sdk/m1/` |
| `--panel` | `M1_PANEL` | `sdk/preview/panel/s3_simulator.py` |
| `--runtime` | `M1_RUNTIME` | `sdk/preview/emu/` |

`M1_OUTPUT` 可选仓库外输出父目录，`M1_PREVIEW_PORT` 可选预览端口。脚本兼容 `M1_REUSE_TAB=1`，此时不自动开页。端口变更后以实际输出地址为准。

</details>

## 颜色约定

画布使用 RGB565 数值，JD9853 SPI 发送高字节在前。整屏和局部共用 play_pack_rgb565_be，模拟器选择 --lcd-endian be。红、绿、蓝的线上字节分别为 F8 00、07 E0、00 1F。顶部三条应从左到右为红绿蓝。Starter 的 LVGL 已启用 LV_COLOR_16_SWAP，不重复转换。旧版低字节先发项目保留 --lcd-endian le。

## 确认后临时验收

仅适用于配备本地夹具的 M1 工程机。请保持供电和数据线连接。普通 Starter 合并镜像不可用于此流程。M1_PORT 指定串口，M1_FIXTURE 指向该设备预先核验的私有参考目录，含 partition-table.bin、otadata.bin、game_3-backup.bin 和已验证的第四槽临时启动记录 temporary-otadata.bin。缺少或不匹配就停止。不要从其他机器复制这些文件。

用户明确同意当前镜像后，使用预览返回的工程目录和完整哈希。哈希用于确认版本一致，用户授权由交互层负责。

```sh
python3 tools/m1_play/flow.py "$PROJECT" confirm --approved-sha256 "$APPROVED_SHA"
```

再次构建后哈希必须相同。先回读与比对，再临时写入第四槽和启动记录。飞行示例使用 USB 传输关卡。独立源码不读取飞行关卡，音频由平台初始化。独立玩法按各自规则检查输入、反馈和重开，当前只报告恢复状态，不自动给出性能合格结论。飞行示例观察工程内 private/play.log，至少连续 30 个完整窗口、A 和 B 各按 5 次。最长采集 160 秒，可在采样完成后创建 private/stop 文件提前结束。正常退出和串口程序报错均会尝试恢复并逐字节核对。断电、强杀进程或拔线可能中断恢复。保留 private 下的原始备份，交由设备维护人员核对，未见 RESTORED_VERIFIED 不得视为成功。每个输出目录只用于一次硬件测试。

## 飞行示例性能回归

```sh
bash tools/validate.sh --static
python3 tools/m1_play/performance.py "$PROJECT/private/play.log"
```

静态测试使用构造样本与模拟串口故障，不访问掌机。真机检查平均动画刷新 58–62 FPS、最大帧间隔和所有有效按键响应均不超过 20 ms，PCM 每秒 490–510 个 48 样本块，无写入错误或超过 8 ms 的写间隔。异常、重启、样本不足或缺失配对窗口均不通过。按键终点是局部 SPI 传输返回，未测光学或声学延迟。音色、响度、画面仍需人工确认。

参考基线为 Pulse Drop 修正版，107 个窗口，6456 次刷新，约 60.01 FPS，最大间隔 18.790 ms，25 次实体按键最大 4.063 ms，53796 个 PCM 块。仅用于历史对照。Cookie Dodge 已验证模拟器编译、按键和计分，尚无独立真机结果。
