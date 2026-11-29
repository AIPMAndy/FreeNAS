# 11 · NAS 品牌与系统横向比较

> 本表是架构选型参考，不是性能排名。具体能力按型号、系统版本、地区和授权核对。

## 1. 平台概览

| 平台 | 主要特点 | 更适合 |
| --- | --- | --- |
| 极空间 ZSpace | 面向家庭和团队的整合式体验，照片、影音、文件、下载和设备管理应用丰富 | 希望开箱即用，同时尝试 Docker 和 AI Agent 的用户 |
| Synology DSM | 软件生态、文件服务、备份与企业功能成熟 | 重视稳定、账号权限、备份和应用体验 |
| QNAP QTS / QuTS hero | 硬件和应用选择丰富，Container Station、HBS 等能力 | 需要较多硬件扩展和专业功能的用户 |
| TrueNAS SCALE | ZFS、Dataset、快照和复制能力强 | 重视存储完整性、可控性和自建服务器的用户 |
| Unraid | Array、Pools、Docker、VM 与混合磁盘管理 | 家庭实验室、媒体服务和容器玩家 |
| 飞牛 fnOS | 面向 NAS 的系统体验，并提供 AI Agent 授权能力 | 想用 Agent 管理文件和应用的用户 |
| UGREEN UGOS Pro | 消费级 NAS 系统，硬件和应用生态持续发展 | 希望硬件配置与易用性平衡的用户 |
| Debian / Ubuntu 自组 | 完全自主、软件生态广 | 熟悉 Linux、愿意自己承担运维责任的用户 |

## 2. 关键能力对比

| 能力 | 极空间 | Synology | QNAP | TrueNAS | Unraid |
| --- | --- | --- | --- | --- | --- |
| 文件共享 | 有 | 有 | 有 | 有 | 有 |
| 手机照片备份 | 有 | 有 | 有 | 需组合应用 | 需组合应用 |
| 容器 / Docker | 按机型与系统核对 | Container Manager | Container Station | Apps / Docker 生态按版本核对 | Docker |
| 虚拟机 | 按机型与系统核对 | 部分型号 | 部分型号 | 支持条件见官方文档 | 支持 |
| 快照 / 复制 | 按存储方案核对 | Btrfs / Snapshot Replication 适用型号 | 按 QTS / QuTS hero 核对 | ZFS Snapshots / Replication | ZFS Pool 等 |
| AI Agent | 官方 Skill / Zeno / WorkBuddy 相关能力需核对版本 | 第三方集成较多 | QuAgent 等新能力需核对版本 | MCP / API / 社区工具 | MCP / API / 社区工具 |
| 管理复杂度 | 低到中 | 低到中 | 中 | 中到高 | 中 |

不要把「支持 Docker」理解为所有镜像都能运行；ARM / x86 架构、内存、内核、驱动和系统版本都会影响兼容性。

## 3. Synology

重点模块：
- DSM 与 Storage Manager。
- Synology Drive、Photos。
- Hyper Backup。
- Snapshot Replication。
- Active Backup for Business。
- Container Manager。

官方备份说明介绍了 Hyper Backup、Snapshot Replication、Active Backup for Business、USB Copy 和 Cloud Sync 等方案。快照复制需要匹配的存储和机型条件。

资料：
- [Synology NAS 备份方法](https://kb.synology.com/en-af/DSM/tutorial/How_to_back_up_your_Synology_NAS)
- [Snapshot Replication 远程复制](https://kb.synology.com/en-af/DSM/tutorial/How_to_replicate_snapshots_to_remote_Synology_NAS)
- [Docker 容器备份](https://kb.synology.com/en-me/DSM/tutorial/How_do_I_back_up_Docker_containers)

## 4. QNAP

重点模块：
- QTS / QuTS hero。
- Storage & Snapshots。
- HBS（Hybrid Backup Sync）。
- Container Station。
- Qsirch / AI 相关功能（按型号和版本）。

资料：
- [Container Station](https://www.qnap.com/en/software/container-station)
- [HBS Quick Start](https://www.qnap.com/en-us/how-to/tutorial/article/hbs-hybrid-backup-sync-quick-start-guide)

## 5. TrueNAS

重点模块：
- ZFS Pool、Dataset、Zvol。
- SMB / NFS。
- Periodic Snapshots。
- Replication Tasks。
- Apps 和虚拟机。

TrueNAS 的 Dataset Preset 会影响 ACL 和文件共享行为。数据库、容器和 SMB 共享不要随意混用同一权限模板。

资料：
- [TrueNAS Apps](https://www.truenas.com/docs/scale/26/apps/apps/)
- [存储与 Dataset](https://www.truenas.com/docs/scale/26/gettingstarted/configure/setupstoragescale/)
- [Replication Tasks](https://www.truenas.com/docs/scale/26/dataprotection/replication/)
- [备份 TrueNAS](https://www.truenas.com/docs/scale/gettingstarted/configure/setupbackupscale/)

## 6. Unraid

重点模块：
- Array 与 parity。
- Pools。
- Docker 和 appdata。
- VM。
- ZFS Pool、Snapshot 和 Replication。

Unraid 的 Array 和 ZFS Pool 是不同概念。ZFS vdev 冗余发生在各自 vdev 内，设计时要理解池结构。

资料：
- [Unraid Docker](https://docs.unraid.net/unraid-os/using-unraid-to/run-docker-containers/overview/)
- [Unraid 文件系统](https://docs.unraid.net/zh/unraid-os/using-unraid-to/manage-storage/file-systems/)
- [Unraid ZFS Storage](https://docs.unraid.net/unraid-os/advanced-configurations/optimize-storage/zfs-storage/)
- [Unraid 7.4.0 Release Notes](https://docs.unraid.net/unraid-os/release-notes/7.4.0/)

## 7. 迁移平台前必须检查

- 源系统文件系统和目标系统是否兼容。
- 用户、组、ACL 和共享权限是否能映射。
- 容器镜像是否支持目标架构。
- 数据库备份和恢复方式是否一致。
- 文件名、大小写、符号链接和扩展属性是否保留。
- 时间戳、硬链接、稀疏文件和权限是否保留。
- 迁移后是否能恢复应用，而不仅是看到文件。
- 是否有独立回滚副本。

## 8. 参考资料

- [极空间官网](https://www.zspace.cn/)
- [Synology Knowledge Center](https://kb.synology.com/)
- [QNAP 官方文档](https://www.qnap.com/)
- [TrueNAS 文档](https://www.truenas.com/docs/)
- [Unraid 文档](https://docs.unraid.net/)
- [飞牛 fnOS 帮助中心](https://help.fnnas.com/)
