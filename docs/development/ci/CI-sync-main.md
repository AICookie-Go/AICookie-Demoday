# 手动同步公开基线

本仓库没有定时合并任务。升级时先保留所有修改和个人作品，在自己的 Fork 中核对 `git remote -v`，确认 upstream 指向 [AICookie-Demoday](https://github.com/AICookie-Go/AICookie-Demoday)。工作区干净后，可在本地比较和快进自己的 main。

```sh
git status --short --branch
git fetch upstream main
git log --oneline --left-right main...upstream/main
git switch main
git merge --ff-only upstream/main
```

如果无法快进，先在独立分支保留自己的版本，检查差异并人工合并。不要强制重置已有作品。维护者引入其他仓库的改进时，单独检查来源、授权、依赖和测试，再发起 PR。
