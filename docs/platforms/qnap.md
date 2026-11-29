# QNAP QTS / QuTS hero 实战

## 1. 先理解系统差异

QNAP 设备可能运行 QTS 或 QuTS hero。两者的存储和文件系统能力并不完全相同。购买、迁移、扩容和安装套件前，先核对具体型号和系统版本。

主要模块：
- Storage & Snapshots。
- Shared Folders / Users / Groups。
- HBS（Hybrid Backup Sync）。
- Container Station。
- Virtualization Station（支持型号）。
- Qsirch 和相关 AI 搜索能力（按型号和版本）。

## 2. 初始化与存储

1. 更新固件。
2. 检查硬盘兼容性和 SMART。
3. 根据容量、冗余和性能选择 RAID / 存储池。
4. 创建共享文件夹和用户组。
5. 为重要共享目录设置快照策略（型号 / 文件系统支持时）。
6. 配置 HBS 备份到外部、远端或云存储。
7. 验证恢复。

不要把快照、RAID 和 HBS 同步混为一谈。

## 3. HBS 备份

HBS 支持本地、远程和云端的备份、恢复与同步。配置时明确：
- 任务方向：单向备份还是双向同步。
- 是否保留多版本。
- 删除是否会传播。
- 传输加密与目标端权限。
- 计划时间和带宽。
- 失败告警。
- 恢复测试。

## 4. Container Station

- 先确认 CPU 架构和镜像兼容。
- Compose 文件纳入版本控制。
- 配置、数据库和用户数据持久化。
- 不将容器管理端口暴露公网。
- 限制容器权限、网络和资源。
- 升级前先做可恢复备份。

## 5. AI 与开发者

- Qsirch 等搜索能力适合探索文件发现和内容检索。
- AI Agent 通过 API / MCP 接入时，使用独立身份和最小权限。
- 代码工作树仍建议放本机 SSD。
- NAS 用于大文件、项目归档、构建产物和备份。
- AI 模型推理按实际硬件和兼容性评估。

## 6. 安全

- 关注 QNAP 安全公告。
- 不暴露管理端口、SMB 和数据库端口。
- 启用 MFA、自动更新策略和告警。
- 审查第三方应用和容器镜像。
- 定期备份配置与数据。

## 7. 官方资料

- [QNAP 官方网站](https://www.qnap.com/)
- [Container Station](https://www.qnap.com/en/software/container-station)
- [HBS Quick Start](https://www.qnap.com/en-us/how-to/tutorial/article/hbs-hybrid-backup-sync-quick-start-guide)
