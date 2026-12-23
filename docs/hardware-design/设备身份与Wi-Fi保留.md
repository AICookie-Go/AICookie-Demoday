# 设备身份与 Wi-Fi 不随刷机擦除

> 规则来源：上游《硬件与底层驱动》——「SN、Wi-Fi 配置和绑定信息放在主板**外置小存储**，
> 刷机与刷回工具应保留这些数据；写入范围以板型配置为准」。
>
> 一句话结论：**刷机只写 app 区（`factory`，0x20000 起 2.5 MB），NVS 分区（0x9000–0xEFFF）一个字都不碰。**
> 任何会擦到 NVS 的操作（整片擦除、merged 单段写 0x0）都必须显式告知用户，并在流程里补回 SN。

本文是给**刷机工具实现方**（网页烧录页、刷回工具、产线工具）和**固件维护方**的共同约定，
不是建议。`docs/hardware-design/specifications.md` 第 33 行的规则以本文为实现口径。

---

## 一、要保留的到底是什么

| 数据 | 存在哪 | 谁写 | 丢了会怎样 |
|---|---|---|---|
| **SN**（设备唯一号，二维码/广播名/云端鉴权同源） | NVS `aic_cfg` / 键 `sn` | 产线或串口 `SN <sn>` | 设备变成"另一台"，云端绑定关系全部失效，扫码配网也连不上 |
| **一机一密 secret** | NVS `aic_cfg` / 键 `secret` | 产线或串口 `SECRET <key>` | 设备无法通过 `X-Device-Secret` 鉴权，拉不到任务 |
| API 域名 | NVS `aic_cfg` / 键 `api_base` | 串口 `API <url>`，缺省内置 | 只影响联调环境，可恢复 |
| **Wi-Fi 凭据** | NVS `nvs.net80211`（ESP-IDF Wi-Fi 驱动自管） | 配网流程 | 用户要重新配网，体验倒退 |
| 已装玩法槽位元数据 | NVS `aic_slots` | Launcher 安装/删除时写 | 槽位记录与真实分区对不上，可能重复安装 |
| 绑定关系（SN ↔ 账号） | **云端，不在设备** | 小程序绑定接口 | 设备侧只有 SN；SN 丢了等于身份丢了 |

> 关键点：设备侧只存 **SN**，绑定关系在云端。所以「保留绑定信息」在设备侧的实际含义就是
> **保留 SN**——SN 一丢，云端那条绑定就成了孤儿。

### 当前代码的命名空间（⚠️ 两套不一致，见第七节）

| 固件 | NVS 命名空间 | 键 |
|---|---|---|
| `launcher-s3`（量产基线） | `aic_cfg` / `aic_slots` | `sn`、`secret`、`api_base` |
| `aicookie-starter`（创作者基线） | `aicfg` | `wifi`（blob） |

---

## 二、哪些操作会丢、哪些不会

按 16 MB 分区表（`launcher-s3/partitions.csv`）推算的擦除区间：

| 操作 | 实际写入/擦除区间 | NVS（0x9000–0xEFFF） | 结果 |
|---|---|---|---|
| OTA 升级 Launcher | 写 `ota_x` + `otadata` | 不碰 | **保留** |
| 安装/删除玩法 | 写 `ota_x` + `aic_slots` | 不碰 | **保留** |
| 只刷 app：`write-flash 0x20000 aicookie_launcher_s3.bin` | 0x20000–0x20EFFF 之后 | 不碰 | **保留** |
| 三段烧录：bootloader@0x0 + 分区表@0x8000 + app@0x20000 | 0x0–0x523F、0x8000–0x8BFF、0x20000 起 | 不碰 | **保留** |
| **merged 单段写 0x0**（2 MB 一体包） | 0x0–0x1F8E0F **连续擦写** | **被覆盖** | **丢失** |
| `esptool erase-flash` / 产线整片擦 | 整片 | 清空 | **丢失（预期）** |

**为什么三段可以、merged 不行**：merged 单段是一个 2 MB 的连续写，擦除范围覆盖 0x9000 的 NVS；
三段之间在 0x9000 处是空洞，烧录工具跳过空洞，NVS 因此完好。

> ⚠️ 上表是按擦除区间**推算**的，第 6 节给了实机验收方法。
> 网页烧录工具的真实擦除行为以实测为准；若实测发现它仍整片擦除，则走第三节的兜底流程。

---

## 三、烧录工具的三条硬规则

### 规则 1：网页烧录用三段 manifest，禁止 merged 单段

`manifest.json` 的 `parts` 必须拆成三段，不要图省事写一个 2 MB 的 merged 包到 `0x0`：

```json
{
  "name": "AICookie Launcher",
  "version": "0.5.0",
  "builds": [
    {
      "chipFamily": "ESP32-S3",
      "parts": [
        { "path": "firmware/bootloader.bin",     "offset": 0 },
        { "path": "firmware/partition-table.bin", "offset": 32768 },
        { "path": "firmware/aicookie_launcher_s3.bin", "offset": 131072 }
      ]
    }
  ]
}
```

### 规则 2：不许提供「一键整片擦除」按钮

刷回工具、网页烧录页都不要放 `erase-flash`。确需整片擦除（售后返修、救砖）时：
二次确认弹窗必须写明「**会清掉 SN 与 Wi-Fi，需重新写入 SN**」，并给出回写入口。

### 规则 3：恢复出厂分两级，不能一刀切

| 级别 | 清什么 | 保留什么 | 现状 |
|---|---|---|---|
| 清玩法 | 全部 `ota_0..4` + `aic_slots` | SN、secret、Wi-Fi | ✅ 已实现（`aic_cloud_erase_all_slots`） |
| **清身份与联网** | `aic_cfg`、`nvs.net80211` | 玩法可一并清 | ❌ **缺入口，需补** |

「清身份」是售后/转手场景要用的，必须由用户显式触发（组合键长按或串口 `FACTORY`），
不能混在普通刷机流程里。

---

## 四、产线与售后流程

**产线（新机，本来无身份，可以整片擦）**

```text
1. esptool erase-flash                      # 整片擦，清掉来料残留
2. 三段烧录 bootloader / 分区表 / app        # 同第三节规则 1
3. 串口写身份：SN <sn> → SECRET <key>        # 写完自动进 NVS 并 commit
4. 串口 SLOTS 读回，核对 SN/secret 已生效
5. 装壳
```

**售后返修（要保住用户身份）**

```text
1. 只刷 app（0x20000），不擦 NVS
2. 串口 SLOTS 核对 SN、Wi-Fi 是否还在
3. 仍在 → 直接返修完成；不在 → 说明被整片擦过，按 SN 台账回写
```

**开发者/创作者刷机**

```text
1. 只刷自己的 app 分区（或三段烧录 Launcher）
2. 刷完串口 SLOTS 看 SN / Wi-Fi IP / 已装槽位
```

---

## 五、串口命令（已实现，launcher-s3）

| 命令 | 作用 | 是否写 NVS |
|---|---|---|
| `SN <sn>` | 写设备 SN，广播名/二维码/鉴权同步生效 | 是（`aic_cfg/sn`） |
| `SECRET <key>` | 写一机一密（`X-Device-Secret` + MQTT 密码） | 是（`aic_cfg/secret`） |
| `API <url>` | 切换云端域名 | 是（`aic_cfg/api_base`） |
| `WIFI <ssid> <pwd>` | 直接连 Wi-Fi，不走 BLE 也能测云端 | 由 Wi-Fi 驱动写 `nvs.net80211` |
| `SLOTS` | 打印 SN、Wi-Fi IP、MQTT 状态、已装槽位数 | 否（只读） |
| `POLL` | 立即触发一次任务拉取 | 否 |

---

## 六、验收清单（真机到手后逐条跑）

| # | 检查 | 方法 | 期望 |
|---|---|---|---|
| 1 | 刷 app 前 NVS 快照 | `esptool read_flash 0x9000 0x6000 nvs_before.bin` | 得到 24 KB 文件 |
| 2 | 只刷 app | `esptool write-flash 0x20000 aicookie_launcher_s3.bin` | 成功 |
| 3 | 刷后 NVS 对比 | `read_flash 0x9000 0x6000 nvs_after.bin` + `shasum` 两文件 | **哈希一致** |
| 4 | 身份仍在 | 串口 `SLOTS` | SN 与刷机前一致 |
| 5 | 联网仍在 | 串口 `SLOTS` 看 Wi-Fi IP | 有 IP，开机自动重连 |
| 6 | 三段烧录同上 | 按规则 1 写三段，重复 3–5 | 哈希一致 |
| 7 | merged 单段（反例） | 写 2 MB merged 到 0x0，重复 3 | **哈希不一致**（证明规则 1 的必要性） |
| 8 | 恢复出厂清玩法 | 触发清玩法 | 槽位空，SN/Wi-Fi 仍在 |

> 第 7 条是**故意做的反例**，用来证明"不能用 merged"。它会在测试机上清掉身份，
> 跑完记得用 `SN`/`SECRET` 写回。

---

## 七、代码现状与待补（按优先级）

| # | 问题 | 影响 | 处理 |
|---|---|---|---|
| 1 | 两套固件 NVS 命名空间不一致（`aic_cfg` vs `aicfg`） | 同一个 SN 在两套固件间不通用，刷机换固件会"看起来丢了身份" | 统一到 `aic_cfg`；`aicookie-starter` 的 Wi-Fi blob 迁到 `aic_cfg/wifi`，带旧键回退读取 |
| 2 | **恢复出厂缺「清身份」入口** | 售后无法把设备干净转手 | 加串口 `FACTORY` + 组合键长按，二次确认 |
| 3 | `aicookie-starter` 的 SN 只由 MAC 派生、不落 NVS | 换 MAC 或整片擦后 SN 变化 | 与 launcher 对齐：`aic_cfg/sn` 优先，缺省才由 MAC 派生 |
| 4 | 网页烧录页尚未实现 | 1/15 送 100 台依赖它 | 按第三节规则 1 实现（M4） |

---

*本文的擦除区间按 `launcher-s3/partitions.csv` 与 `tools/build_s3.sh` 的产物推算；
第 6 节验收清单通过后，把实测结论回填到第二节表格。*
