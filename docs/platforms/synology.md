# Synology DSM 实战

## 1. 主要模块

- DSM：系统管理。
- Storage Manager：硬盘、存储池和卷。
- Shared Folder：共享文件夹与权限。
- Synology Drive：文件同步和团队空间。
- Synology Photos：照片管理。
- Hyper Backup：多版本备份。
- Snapshot Replication：快照和复制。
- Active Backup for Business：设备与工作负载备份。
- Container Manager：容器管理。

功能支持情况与授权依型号、DSM 版本和套件而变化。

## 2. 初始化顺序

1. 更新 DSM。
2. 建立管理员与日常账号分离。
3. 配置 MFA。
4. 检查硬盘健康和存储池布局。
5. 创建共享文件夹。
6. 设置用户组和 ACL。
7. 开启必要文件服务。
8. 配置 Hyper Backup / Snapshot Replication。
9. 再安装额外套件和容器。

## 3. SHR、Btrfs 与快照

- SHR 是 Synology 的存储方案，适合需要灵活组合硬盘容量的部分场景。
- Btrfs 支持快照等功能，但具体型号和卷类型要核对。
- Snapshot Replication 需要符合支持条件的 Btrfs 卷和型号。
- 快照不是异地备份；应复制到另一台设备或备份目标。

## 4. 容器

- Container Manager 用于容器管理。
- 持久化目录要映射到明确共享文件夹。
- 容器升级前备份配置、数据库和用户数据。
- 官方文档提到容器配置导出；若容器数据映射到 NAS 目录，还需备份对应目录。
- 不要只导出容器定义而漏掉数据库和附件。

## 5. AI / 开发者玩法

- 用 Drive 管理文档协作。
- 用只读共享目录供 Mac / Agent 索引。
- 用 API、MCP 或受控脚本接入自动化。
- 大模型推理放在有算力的外部设备。
- 项目代码通过 GitHub 管版本，NAS 归档数据集和构建产物。

## 6. 安全

- 不将 DSM 管理端口直接暴露公网。
- 远程访问优先 VPN 或官方安全方案。
- 审计用户、共享链接和第三方应用权限。
- 开启安全更新和告警。
- 备份配置文件和数据，并做恢复演练。

## 7. 官方资料

- [Synology Knowledge Center](https://kb.synology.com/)
- [备份 NAS](https://kb.synology.com/en-af/DSM/tutorial/How_to_back_up_your_Synology_NAS)
- [远程快照复制](https://kb.synology.com/en-af/DSM/tutorial/How_to_replicate_snapshots_to_remote_Synology_NAS)
- [Docker 容器备份](https://kb.synology.com/en-me/DSM/tutorial/How_do_I_back_up_Docker_containers)
