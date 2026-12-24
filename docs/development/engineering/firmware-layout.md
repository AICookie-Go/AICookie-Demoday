# 固件与分区

根目录 [partitions.csv](../../../partitions.csv) 属于独立的 ESP32-S3 练习工程。包含 NVS、PHY 和 8 MiB 的 factory 应用分区。这个容量不能用来判断 M1 作品能否安装。练习配置见 [project.json](../../../project.json)。

仓内 [M1 V1.1 分区表](../../../sdk/m1/partitions.csv)用于独立应用的构建检查。实际设备沿用 Launcher 的引导程序与分区表。只取本次生成的应用 BIN 和报告，不能上传分区表、系统镜像或整机合并包。创作者只使用授权接口。安装通道使用指定板型的独立应用候选，禁止用根工程的 app、合并镜像或系统恢复包代替。不要直接写固定地址或依赖额外空槽，空间不足由用户在设备上管理。

参考[平台交付规则](../../platform/内容包格式与上架.md)和[硬件约束](../../hardware-design/README.md)。
