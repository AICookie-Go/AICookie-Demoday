# 给已有玩法换 IPS 屏驱

**给原来开发这个玩法的助手发下面一段即可。** 适用目标为 **M1 的 1.2.1 IPS**。如果用的是 Workshop 活动文件夹，使用[活动版原作升级提示词](https://github.com/AICookie-Go/AICookie-Workshop/blob/v0.6.0/M1-BUILD.md)。其他硬件先查[选包表](sdk/m1/README.md#选包表)。

## Demoday 单文件玩法

```text
请继续当前这个 AICookie 玩法，给它出一份 M1 Launcher 1.2.1 的 IPS 独立应用。
目标 m1-121-ips，WLX-TMDCJ-M1 V1.1 引脚，JD9853 IPS，BOE GV028QVQ-N81。
保留当前源码、素材、存档、用例、旧 BIN 和未提交修改。不要重做玩法、改配色、改按键或覆盖旧工程。
先确认我正在用的实际版本，记录源码 SHA-256。有多个版本无法区分时先问我，不要退回旧备份或用示例顶替。

使用 https://github.com/AICookie-Go/AICookie-Demoday 的 v0.3.0 标签。
旧环境请把该版本完整取到独立目录，只用当前作品副本，不合并覆盖。复用 ESP-IDF 6.0.1。
若依赖 play_services.h，保留完整作品并在电脑试玩阶段停止，不必安装 IDF。自带原生组件的作品请用原生工程流程。
在新版仓库根目录，将下列路径换成我的实际作品路径。Windows 可用 py -3。
先执行 python3 tools/creator.py test "ideas/作品名.c"，无用例时将 test 换成 check。保留失败记录。
python3 tools/m1_play/flow.py doctor --target build --kit sdk/m1 --hardware m1-121-ips
python3 tools/m1_play/flow.py build --kit sdk/m1 --hardware m1-121-ips --source "ideas/作品名.c"

核对 build-report.json 中来源摘要不变、hardware=m1-121-ips、panel=jd9853-ips、
lcd_verified=true、layout=save-100k。
用 python3 tools/m1_play/flow.py identify --bin "新应用路径" 检查仅命中 jd9853-ips。
给我本次 app-only BIN 和报告的实际路径、大小、摘要、回放结果与待测项。旧版保留。
不要生成整机包，不刷机，不上传。缺源码时告诉我缺什么，不要直接改旧 BIN。
```

## 已有原生工程或自带屏驱的玩法

```text
请在原来的 AICookie M1 玩法工程上单独做 1.2.1 IPS 适配，保留原 TN 构建和玩法逻辑。
基准 https://github.com/AICookie-Go/AICookie-Demoday/tree/v0.3.0/sdk/m1
先核对实际编进游戏的 LCD 驱动、引脚、分区和应用入口。只修改副本或独立分支。
保留原工具链和工程依赖。若已含两套初始化表，选择 IPS 并逐条比对。
否则从 game_sdk/jd9853_ips.h 引入完整 26 条序列，保留顺序、重复指令和延时。
按该仓的 game_sdk/launcher_lcd.c 核对软复位、横屏 RGB565、窗口、首帧与背光。
不替换整套 BSP，不动个人数据、身份、启动回退、按键、音频或存档逻辑。
按同版 partitions.csv 校验 14 项布局，保留每槽 100 KiB 存档。只构建独立应用 BIN。
用对应版本 tools/m1_play/flow.py identify --bin 检查最终镜像，记录实际命中。
如原工程使用不同的表存储方式，需给出实际 SPI 指令对照，不能把未命中当作通过。
交付差异、可复现命令、BIN 和校验记录。旧包保留，不上传、不刷机，实机验证单列。
```

## 拿到包怎样复核

1. **看旧包**。在新版 Demoday 运行 `python3 tools/m1_play/flow.py identify --bin "旧应用.bin"`。工具只读本地独立应用，不连接设备。旧包只有 TN 表就需要从源码重编。系统能亮屏不能证明玩法的屏参正确。
2. **看新包**。新 BIN 按同一命令应只命中 `jd9853-ips`。单文件报告还应显示 26 条、[配置清单](sdk/m1/kit.json)中的 IPS 和分区摘要。用本次文件计算的 SHA-256 要与报告一致。查不到、同时命中两表、仅有文件名或画面截图时，先回查工程。
3. **看实机**。获准试装后再检查从菜单进入玩法、首帧亮度、红蓝色序、灰阶、四角、局部刷新、按键和音效。同时按住 X+Y 1.5 秒返回后再进一次。每次实测记录板号、屏型和应用摘要。
