# 在本机复现检查

在仓库根目录执行。前两条使用本机 Python、Bash 和 C 编译器。原工作台回归会短时启动本机测试服务，设备故障用例使用模拟夹具。

```sh
python3 tools/aicookie.py test
python3 -m unittest discover -s tools/m1_play
```

如果仅本机回环用例报 HTTP 502，先确认代理是否拦截了 127.0.0.1。在 macOS 或 Linux 可以只对这一次测试执行以下命令，无需修改全局网络设置。

```sh
NO_PROXY=127.0.0.1,localhost no_proxy=127.0.0.1,localhost python3 -m unittest discover -s tools/m1_play
```

## M1 独立应用

在[离线包](../../offline.md)解压后的新目录运行，使用 ESP-IDF 6.0.1。无需固件预览工具和设备。

```sh
python3 tools/m1_play/flow.py doctor --target build --hardware m1-121-ips
python3 tools/m1_play/flow.py build --hardware m1-121-ips --source examples/original/stopwatch.c
```

按[构建结果](../engineering/build-and-test.md#核对本次结果)核对源码与镜像摘要、分区、大小和模块版本。联调示例不能证明作者的个人作品通过验收。

## 根目录练习工程

练习固件需先[准备 ESP-IDF](../engineering/environment-setup.md#单独检查-esp-idf)，在临时干净副本运行，以免切换个人工程入口。

```sh
python3 tools/aicookie.py build
python3 tools/aicookie.py verify
python3 tools/aicookie.py init ci-counter
python3 tools/aicookie.py build
python3 tools/aicookie.py verify
```

核对两次报告的 `entry` 和 `entry_sha256` 是否与对应源码一致。练习检查不验证正式 M1、字体覆盖、浏览器画面或操作体验。
