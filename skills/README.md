# 给 AI 的任务索引

在 [AICookie 创作入口](../create/index.md)接收需求，先读当前工程的 [AGENTS.md](../AGENTS.md)。直接打开下表对应的 `SKILL.md` 即可，无需安装全局技能、登录平台或连接设备。所有命令从仓库根目录运行。

## 创作者

| 作者想做什么 | 读取哪个技能 | 本轮交付 |
|---|---|---|
| “做个点灯谜题”“把我的画板改成双人接力” | [m1-create](m1-create/SKILL.md) | 保存在 `ideas/` 的独立 C 源码、操作说明、实际试玩结果 |
| “只调整原来的双轨飞行关卡” | [m1-flight](m1-flight/SKILL.md) | 符合原规则的标题和关卡，具备配套环境时再验证 |
| “本机编译器找不到”“要准备哪套环境” | [play-setup](play-setup/SKILL.md) | 分开说明本机试玩、练习固件、正式 M1 的可用条件 |
| “画面黑屏”“按一次怎么走了两格” | [play-debug](play-debug/SKILL.md) | 复现操作、证据、结论与最小修复建议 |

先看[本机使用指南](../WORKBUDDY.md)。普通创作默认走 `m1-create`，无需安装 ESP-IDF。新想法里出现“飞行”也可以自己写规则，只有明确修改原双轨关卡时才走专用技能。

## 工程与验证

| 任务 | 读取哪个技能 | 边界 |
|---|---|---|
| 修改已有工程、组件或根目录的 LVGL 练习 | [play-develop](play-develop/SKILL.md) | 区分作品逻辑和驱动，保留作者改动 |
| 确认构建目标、打包及校验 | [play-build](play-build/SKILL.md) | 根目录练习产物不能用于 M1 安装 |
| 作者明确要求评估真机效果 | [play-device-test](play-device-test/SKILL.md) | 准备验收用例、核对同版证据，分开记录安装与实际运行 |

## 经验与作品贡献

| 任务 | 读取哪个技能 |
|---|---|
| 整理已发布作品的按键、版本、素材和使用说明 | [plays-archive](plays-archive/SKILL.md) |
| 整理能被其他开发者复现的通用经验 | [experience-pr](experience-pr/SKILL.md) |

贡献任务默认先在本地整理。提交、推送及创建 PR 按作者的明确授权执行。新增技能时，以同名目录保存 `SKILL.md`，在文件开头写明 `name` 与 `description`，并在这里登记适用场景。
