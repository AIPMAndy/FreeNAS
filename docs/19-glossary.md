# 19 · NAS 术语表

| 术语 | 含义 |
| --- | --- |
| NAS | Network Attached Storage，网络附加存储 |
| DAS | Direct Attached Storage，直接附加存储 |
| SAN | Storage Area Network，存储区域网络 |
| RAID | 多磁盘组织和冗余技术 |
| ZFS | 支持校验、快照、复制等能力的文件系统与卷管理体系 |
| Btrfs | 支持 CoW、子卷和快照等能力的 Linux 文件系统 |
| Dataset | ZFS 中的文件系统数据集 |
| Zvol | ZFS 中的块设备 |
| Snapshot | 某一时刻的文件系统状态记录 |
| Replication | 将快照或数据复制到另一位置 |
| Backup | 可独立恢复的数据副本 |
| 3-2-1 | 三份数据、两种介质、一份异地副本 |
| 3-2-1-1-0 | 增加离线 / 不可变副本和零未验证错误 |
| SMB | 常用于 Windows / macOS 文件共享的网络协议 |
| NFS | 常用于 Linux / Unix 的网络文件系统协议 |
| WebDAV | 基于 HTTP 的文件访问与管理协议 |
| SFTP | 基于 SSH 的安全文件传输协议 |
| rsync | 增量文件同步工具 |
| iSCSI | 通过 IP 网络传输 SCSI 块存储协议 |
| Docker | 容器化应用运行平台 |
| Compose | 用 YAML 描述和管理多容器应用 |
| Bind Mount | 将宿主机路径挂载到容器 |
| Volume | Docker 管理的持久化卷 |
| MCP | Model Context Protocol，模型上下文协议 |
| Skill | 给 Agent 提供任务方法、工具说明和执行边界的能力包 |
| Agent | 能使用工具、执行任务并根据反馈调整步骤的 AI 系统 |
| RAG | Retrieval-Augmented Generation，检索增强生成 |
| Embedding | 将文本或其他数据编码为向量 |
| Vector Database | 用于向量存储和相似度检索的数据库 |
| OCR | Optical Character Recognition，光学字符识别 |
| ASR | Automatic Speech Recognition，自动语音识别 |
| ACL | Access Control List，访问控制列表 |
| MFA | Multi-Factor Authentication，多因素认证 |
| UPS | Uninterruptible Power Supply，不间断电源 |
| SMART | 硬盘自监测、分析和报告技术 |
| CMR | Conventional Magnetic Recording，传统磁记录 |
| SMR | Shingled Magnetic Recording，叠瓦式磁记录 |
| 2.5GbE | 2.5 Gigabit Ethernet，以太网接口 |
| Reverse Proxy | 反向代理，将外部请求转发到内部服务 |
| VPN | Virtual Private Network，虚拟专用网络 |
| Tunnel | 隧道，将内网服务通过受控连接提供给远端 |
| Idempotency | 幂等性，重复执行不会产生额外错误副作用 |
| Staging | 暂存区，正式写入前的审核位置 |
| Hash | 哈希摘要，用于文件完整性核验 |
| RPO | Recovery Point Objective，恢复点目标 |
| RTO | Recovery Time Objective，恢复时间目标 |
