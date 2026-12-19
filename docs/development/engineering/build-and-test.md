# 12.20 AICookie 共创活动 · 构建与测试

## 活动用的两条命令

[激活 ESP-IDF](environment-setup.md) 后，在仓库根目录执行。仅试玩公开示例可直接进入[网页模拟器](https://aicookie-play.ethanc2025.chatgpt.site/)。

| 目标 | 命令 |
|---|---|
| 首次构建并打开预览 | `python tools/preview.py --build` |
| 修改后重新编译，沿用已打开的页面 | `python tools/preview.py --build --no-open` |

**浏览器统一加载 `preview/s3-sim-merged.bin`。** 可以授权 `preview/` 目录监听，或每次手动拖入新文件。第一次构建耗时较长，后续在目标和配置不变时复用构建缓存。编译失败不会覆盖上一份可用镜像。

新建玩法用 `python tools/new_play.py cookie-catch`。确认页面显示项目名，按 A 加分、B 清零、X 换色，修改后再确认变化。见[模板说明](../../../templates/minimal-play/README.md)和[网页试玩步骤](simulator-testing.md)。

## 维护者检查

以下 Bash 脚本供维护者回归测试。活动参与者无需先运行完整检查。

| 命令 | 覆盖范围 |
|---|---|
| `bash tools/validate.sh --static` | 必需文件、主机按键测试、文档链接、引脚规则 |
| `bash tools/build_sim.sh` | Starter 仿真构建，同时保留 `build-sim/s3-sim-merged.bin` 供旧脚本使用 |
| `bash tools/sim_ui_shot.sh build/ui.png` | 已安装命令行 esp-emu 时，抓取仿真画面 |
| `bash tools/sim_key_demo.sh` | 默认首页的按键导航与重复触发检查 |
| `bash tools/sim_press_demo.sh` | 计数模板按 A 后的画面变化 |
| `bash tools/validate.sh --firmware` | 工程构建、产物校验及仿真回归，需另备命令行 esp-emu |
| `bash tools/validate.sh` | 静态与固件检查，核对 P0、P1 各项结果 |

## 交付边界

`build-sim/` 和 `sdkconfig.sim` 供仿真使用。`build/` 是另一套工程构建目录。两种合并镜像均不作为 M1 Launcher 玩法包，活动不烧录、不上传。真机联调需另行确认板型、SDK、按键与分区布局。

记录时分别写清构建、主机测试、网页试玩和真机验证的结果。每项填通过、失败或未执行，并注明操作系统、入口文件、可复现步骤和首条报错。
