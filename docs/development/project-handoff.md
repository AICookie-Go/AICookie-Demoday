# 备份、续改和换电脑

适用于 `ideas/` 下的单文件作品。下面用 `ideas/my-star.c` 举例，在仓库根目录运行命令，换成实际文件名。Windows 可用 `py -3` 代替 `python3`。

## 继续修改原作

打开包含 `AGENTS.md` 和 `workbuddy.py` 的原工程。记不清文件名时运行 `python3 tools/creator.py list`。先留一份可恢复的副本，再告诉助手要改哪一处。

> 继续改 ideas/my-star.c。保留按键和计分规则，只把篮子加宽。先备份，改后验证移动和接星计分，再打开原作试玩。

同一台电脑换助手时，在原工程运行下面的命令，把输出交给新助手并补充需求。

```sh
python3 tools/creator.py handoff ideas/my-star.c
```

它会打印交接指令、[工具链版本](../../iterations/README.md)、相对路径、源码与 `play.h` 的 SHA-256。源码、用例和素材仍在本机，需要另外备份。

## 备份作品

[`ideas/` 默认被 Git 忽略](../../.gitignore)。重新克隆或下载仓库无法找回自己的作品。用文件管理器在工程外新建带日期的备份文件夹，保留以下内容。

- **源文件与用例**　复制 `ideas/my-star.c`，有 `ideas/my-star.test.json` 时一起复制。保留目录和文件名。
- **配套资料**　另存用到的原始素材、转换记录、授权说明、操作方法与最近一次验证结果。
- **版本**　保存上面交接命令的输出。用 Git 时另记 `git rev-parse HEAD`，离线使用时保留对应的原始 ZIP。自行改过工具或接口时，另存改动并记录位置。

检查备份能打开，再修改原作。多文件原生工程还需要工程配置、组件和其他源码，单文件流程无法完整迁移它们。

## 换电脑后恢复

1. 准备同版本工程，缺 Python 或编译器时按[电脑试玩环境](engineering/host-setup.md)补齐。把备份放回工程内的 `ideas/`，目录不存在就创建。遇到同名作品，先在独立工程恢复，保留两份。
2. 再运行一次 `handoff`，逐项比对源码和接口的摘要。若不同，先核对文件与工程版本。用例和素材需单独核对。
3. 审查来源和源码后，有同名用例就执行 `python3 tools/creator.py test ideas/my-star.c`。没有用例则执行 `python3 tools/creator.py check ideas/my-star.c`，此时只验证编译和链接。
4. 执行 `python3 workbuddy.py ideas/my-star.c`，在浏览器按一次关键按键，核对画面、规则和结果。把[行为回放](behavior-tests.md)与实际试玩结果分别记下。

恢复到这里即可接着改。源码试玩无需登录、绑定设备或安装 ESP-IDF。
