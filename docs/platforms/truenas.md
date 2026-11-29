# TrueNAS SCALE 实战

## 1. 适合谁

TrueNAS 适合重视 ZFS、数据完整性、快照、复制和自主管理的用户。它比整合式家用 NAS 更强调存储架构与运维能力。

## 2. 先设计 Pool 和 Dataset

- Pool：由 vdev 组成的存储池。
- vdev：决定数据布局和冗余的设备组。
- Dataset：独立文件系统，可设置权限、配额、压缩等。
- Zvol：块设备，常用于 iSCSI 和虚拟机。

重要原则：
- 每个 vdev 的容错是局部的。
- 一个 vdev 丢失可能导致整个 pool 不可用。
- 不要在不了解 vdev 的情况下随意扩容。
- 不要把 SMB、应用、数据库都放在一个没有权限设计的 Dataset。

## 3. Dataset Preset

官方文档区分 Generic、SMB、Apps、Multiprotocol 等预设。预设会影响 ACL、权限继承和用途。

建议：
- SMB 文件共享使用适合 SMB 的预设。
- 容器应用数据使用 Apps 预设或按官方建议创建独立 Dataset。
- NFS / 多协议共享按实际客户端选择。
- 数据库和容器不要随意放进用户共享目录。

## 4. SMB / NFS

- 为每个共享创建独立 Dataset。
- 配置用户和组。
- 测试 Windows / macOS / Linux 客户端。
- 检查 ACL 和权限继承。
- 远程访问通过 VPN，不直接开放 SMB / NFS 公网。

## 5. 快照与复制

推荐流程：
1. 创建 Periodic Snapshot Task。
2. 配置本地或远程 Replication Task。
3. 目标端使用独立账号和权限。
4. 启用加密复制（需要时）。
5. 检查任务日志。
6. 做实际恢复演练。

TrueNAS 复制依赖可用快照；快照任务未运行时，复制任务可能失败。

## 6. Apps / Containers / VM

- 应用部署前选择存储池。
- 容器数据和数据库使用独立 Dataset。
- 限制 CPU / 内存，防止挤占 ZFS ARC。
- VM 需要 CPU 虚拟化支持和足够内存。
- 容器与 VM 的资源占用要纳入容量和性能规划。

## 7. 官方资料

- [TrueNAS Docs](https://www.truenas.com/docs/)
- [Apps](https://www.truenas.com/docs/scale/26/apps/apps/)
- [Storage / Datasets](https://www.truenas.com/docs/scale/26/gettingstarted/configure/setupstoragescale/)
- [Replication Tasks](https://www.truenas.com/docs/scale/26/dataprotection/replication/)
- [Backup TrueNAS](https://www.truenas.com/docs/scale/gettingstarted/configure/setupbackupscale/)
