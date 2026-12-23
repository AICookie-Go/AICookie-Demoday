# 做自己的作品或改进仓库

仅创作作品时可直接下载 [ZIP](https://github.com/AICookie-Go/AICookie-Demoday/archive/refs/heads/main.zip)，不必注册 GitHub。保留 `ideas/` 的独立备份，默认 Git 不跟踪它。

希望贡献改动时，先 Fork [AICookie-Demoday](https://github.com/AICookie-Go/AICookie-Demoday)，再从自己的 Fork 克隆，检查 `git remote -v`。仅在确实还没有 upstream 时添加公开源。

```sh
git remote add upstream https://github.com/AICookie-Go/AICookie-Demoday.git
git fetch upstream main
git switch -c feature/my-change upstream/main
```

只提交实际要分享的文件。按[贡献指南](../.github/CONTRIBUTING.md)完成检查，确认内容可公开后从自己的分支发起 PR。后续升级请看[同步说明](development/ci/CI-sync-main.md)。
