# WorkBuddy 原创玩法

在已配置的工作区直接描述要做的事情，例如「做一个九宫格点灯谜题，方向键移动，A 翻转当前灯和上下左右四盏灯，全部点亮获胜，B 重开」。用户只需描述想法。Agent 按 [m1-create](../../skills/m1-create/SKILL.md) 编写独立的 C 文件，负责状态、规则、布局、按键和反馈。工程提供显示、短音、输入、时间和构建入口。

当前接口见 [play.h](open/play.h)。支持单个 C 文件，320×240 画布、矩形、ASCII 文本、短音、方向键、A/B/MENU/HOME 和毫秒计时。涉及联网、麦克风、存档、自定义字体等能力需另接驱动。运行前审查来源和内容，源码是原生代码，没有安全沙箱。预览不需要 USB。静态画面只在变化时刷新，不能拿飞行玩法的帧率判它失败。

先按 [WorkBuddy 新手指南](../../WORKBUDDY.md) 直接试玩，下面仅供持有匹配套件的工程人员生成和验证 M1 候选。

## 上机前核对

- `flow.py` 对候选文件检查的槽位上限是 `0x260000`（2,490,368 字节）。[平台说明](../../docs/platform/内容包格式与上架.md)中的四槽方案预算为 2,400,000 字节。槽位能容纳文件不代表符合发布预算。交付前要核对实际 SDK、分区表、Launcher 和平台的全部约束。
- 逐项验证按键映射、首启确认、正常退出并返回 Launcher、异常恢复。当前 [M1 适配器](open/game0_main.c)及第四槽临时测试都不能证明这些条件已满足。未核验前只保留候选。

## 固件环境配置

默认使用 skills/m1-create。复用现有 ESP-IDF 6.0.1 环境和 Python 3。需要以下本机环境变量，使用绝对路径。

|变量|指向|
|---|---|
|M1_KIT|团队提供的四槽 M1 工程，含 game0 配置、game_sdk、partitions.csv，要求提供局部刷新 game_display_flush_rect 和已验证的 staging 实现|
|M1_PANEL|aicookie 主仓库 870d3a6 或兼容版本的 firmware/emulator/s3_simulator.py|
|M1_RUNTIME|配套 aicookie-web 的 proto/assets/emu 目录|
|M1_OUTPUT|可选，默认在用户主目录下的 .aicookie/plays 保存独立工程，须在仓库外|
|M1_PREVIEW_PORT|可选，默认 56997。已打开原页签时设置 M1_REUSE_TAB=1，启动后刷新该页签|

```sh
bash tools/m1_play/create.sh --source "$PWD/ideas/my_play.c"
```

只有调整旧关卡时才运行 `bash tools/m1_play/create.sh "COOKIE DODGE" "0011011010100101"`。

预览先生成 app-only BIN，启动原模拟器服务并核对下载字节。输出目录、URL 和 SHA-256。默认请求打开系统浏览器。若端口已有旧服务，请仅停止确认属于自己工程的服务。构建失败可查输出目录，首次下载组件可能耗时。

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
