# 固件组件复用清单

这里的组件供根目录 ESP-IDF 工程使用。用 AI 创作独立单文件时，优先使用 [play.h](../tools/m1_play/open/play.h) 提供的时间、按键、绘图和短音。单文件预览器只编译指定的作者源码与[本机驱动](../tools/m1_play/host/driver.c)，不会自动链接这里的组件。

| 需求 | 复用入口 | 接入要点 |
| --- | --- | --- |
| 消抖、长按、连发、双击 | [输入 API](input_abstraction/include/input_abstraction.h) 与 [事件类型](input_abstraction/include/input_types.h) | `input_set_listener` 仅保留一个监听者。回调只投递事件，界面任务负责绘制 |
| 按键选择菜单、切换工具卡片 | [LVGL 焦点组](input_abstraction/include/input_lvgl.h) | 给当前页面绑定组并加入控件。焦点控件已处理确认时，避免再用原始按键提交一次 |
| BLE 传输与 Wi-Fi 配网 | [协议](ble_provision/include/aic_ble_protocol.h)、[GATT](ble_provision/include/aic_ble_gatt.h)、[联网执行](ble_provision/include/aic_wifi_prov.h) | 供系统集成。普通玩法不自行配网、清除凭据或重复初始化系统服务 |
| 输入排队、只读数据重试、PCM 缓冲、RGB565 打包 | [玩法运行模块](../main/play_runtime/README.md) | 模块按需引用。队列需要调用方提供存储，音频播放、资源读取和设备驱动另行接入 |

## 从本地玩法扩展到工具

做任务看板时，先用本地样例数据验证「方向键切换任务、A 确认、B 返回、无任务时显示空状态」。用 `pressed & KEY_A` 处理单次操作。根目录组件用枚举和事件表达按键，不能把 `INPUT_KEY_A` 的数值直接当作单文件按键掩码。

若要显示真实智能体进度或开展语音交互，另行确认目标 SDK 的联网、鉴权、录音和播放接口。为等待、超时、取消和重连设计可见反馈。慢操作交给固件工作任务，退出时先停止回调再释放界面。演示数据与在线结果分开标明，凭据不要写入作品。

输入行为可对照 [主机按键测试](../tests/test_input_fsm.c)，队列与数据处理可对照 [运行模块测试](../tests/test_play_runtime.c)。硬件表现另按[硬件验收说明](../docs/hardware-design/README.md)确认。
