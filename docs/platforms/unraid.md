# Unraid 实战

## 1. 核心概念

- Array：Unraid 的数据盘和校验盘体系。
- Parity：用于在特定磁盘故障条件下重建数据。
- Pool：独立存储池，可用于 SSD、NVMe 或 ZFS。
- Docker：应用容器。
- appdata：常用于保存容器配置和应用数据。
- VM：虚拟机。
- ZFS：可用于独立 Pool，也有特定混合配置方式。

不要把 Array 和 ZFS Pool 当成同一种结构。

## 2. 磁盘与冗余

- Array 允许按 Unraid 规则组合不同容量的磁盘。
- Parity 保护不等于备份。
- ZFS vdev 的容错发生在各自 vdev 内。
- 混合使用 ZFS disk 与 Array parity 时，必须理解两者边界。
- 不要在没有备份的情况下调整 Pool、vdev 或 parity 结构。

## 3. Docker

- 使用独立 appdata 目录。
- Compose / 模板配置要备份。
- 数据库与上传目录要单独纳入备份。
- 限制容器资源。
- 更新前阅读应用和 Unraid Release Notes。
- 不要把 Docker Socket 交给不可信容器。

## 4. ZFS

ZFS 提供快照、复制和压缩等能力，但需要理解：
- Pool 与 vdev 的关系。
- Mirror / RAIDZ 布局。
- 扩容限制。
- Scrub 与校验。
- Snapshot 与 Replication。
- 内存需求和 ARC 影响。

## 5. 近期版本注意

Unraid 7.4.0（2026-11-10）官方 Release Notes 提到 Docker 自定义网络、容器内存限制、Mover 进度显示、文件操作改进和安全修复。升级前应阅读当前版本完整说明，避免把新功能当作旧版本已有能力。

## 6. 官方资料

- [Unraid Docs](https://docs.unraid.net/)
- [Docker Overview](https://docs.unraid.net/unraid-os/using-unraid-to/run-docker-containers/overview/)
- [File Systems](https://docs.unraid.net/zh/unraid-os/using-unraid-to/manage-storage/file-systems/)
- [ZFS Storage](https://docs.unraid.net/unraid-os/advanced-configurations/optimize-storage/zfs-storage/)
- [7.4.0 Release Notes](https://docs.unraid.net/unraid-os/release-notes/7.4.0/)
