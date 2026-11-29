# FreeNAS

**AI-Era NAS Playbook · AI 时代的 NAS 私有数据中心实战手册**

把 NAS 从「网络硬盘」升级为个人数据中心：存储、备份、代码、Docker、自动化、AI Agent、知识库、家庭影音与数字资产管理。

> FreeNAS 是本仓库的项目名称，指 AIPMAndy 维护的 NAS 实战知识库；本项目不是旧版 FreeNAS 操作系统，也不隶属于 iXsystems、TrueNAS、Synology、QNAP、极空间或其他硬件厂商。

**Store your data. Run your services. Connect your agents. Own your digital infrastructure.**

[中文文档](#从这里开始) · [在线文档（启用 Pages 后）](https://aipmandy.github.io/FreeNAS/) · [AI 时代架构](docs/03-ai-era-architecture.md) · [AI Agent 接入](docs/08-ai-agent-nas.md) · [极空间 Z2 Pro 实战](docs/12-zspace-z2-pro.md) · [安全基线](docs/06-security.md) · [完整目录](#完整知识地图)

---

**作者：AI 酋长 Andy** · [个人官网](https://metaver.vip/) · 微信 **AIPMAndy**（备注 FreeNAS） · [AI 醒觉知识库](https://kb.metaver.vip/)

[7 天实战路线](docs/27-seven-day-playbook.md) · [极空间官方 Skill 接入教程](docs/26-zspace-agent-skill.md) · [100 种玩法](docs/25-100-nas-plays.md) · [对抗式审核台账](docs/28-adversarial-review.md)

## 这不是一本普通 NAS 说明书

传统 NAS 教程通常停留在：创建存储池、开 SMB、备份手机、看电影。

AI 时代，NAS 的价值正在变化：

1. **数据主权**：个人文件、照片、代码、项目资料、家庭档案保存在自己控制的基础设施里。
2. **持续服务**：Docker、自动化、密码库、文档管理、媒体服务和家庭服务可以长期运行。
3. **AI 可调用**：Agent 通过受控 API、MCP、官方 Skill 或只读索引访问数据，而不是只能在聊天窗口里记住少量内容。
4. **跨设备协作**：Mac、Windows、手机、云电脑、GitHub 和 NAS 形成清晰的数据分工。
5. **可恢复**：权限、版本、快照、异地备份和恢复演练共同构成可靠性，而不是单纯堆硬盘。

本项目不把「装了多少 Docker」当成能力。每个方案都要回答：解决什么问题、需要多少资源、如何部署、如何验证、如何备份、失败如何恢复、有哪些安全代价。

## 从这里开始

| 你想做什么 | 从这里开始 |
| --- | --- |
| 第一次买 NAS / 组 NAS | [选购与硬件规划](docs/01-nas-fundamentals.md) |
| 设计硬盘、目录、权限和共享 | [存储与文件系统](docs/02-storage-design.md) |
| 了解 AI 时代 NAS 的整体架构 | [AI 时代架构](docs/03-ai-era-architecture.md) |
| 让 Codex、Claude、WorkBuddy 等 AI 使用 NAS | [AI Agent 接入](docs/08-ai-agent-nas.md) |
| 把 GitHub 代码与项目资料放进 NAS | [GitHub、Mac 与 NAS 协作](docs/09-github-mac-nas-workflow.md) |
| 部署 Docker / Compose | [Docker 与自托管服务](docs/07-docker-and-self-hosting.md) |
| 做备份、快照、异地容灾 | [备份与恢复](docs/05-backup-and-disaster-recovery.md) |
| 远程访问、内网穿透、组网 | [网络与远程访问](docs/04-networking-and-remote-access.md) |
| 加固账号、权限和公网入口 | [安全基线](docs/06-security.md) |
| 使用极空间 Z2 Pro | [Z2 Pro 实战](docs/12-zspace-z2-pro.md) |
| 选软件：照片、影音、知识库、自动化 | [自托管应用地图](docs/10-self-hosted-apps.md) |
| 排查故障 | [故障排查手册](docs/15-troubleshooting.md) |

## AI 时代的 NAS 架构

推荐把系统拆成四层，而不是把所有东西塞进 NAS：

~~~text
┌──────────────────────────────────────────────────────┐
│                 人与 AI Agent                         │
│ ChatGPT / Codex / Claude Code / WorkBuddy / OpenClaw │
└──────────────────────────┬───────────────────────────┘
                           │ Skill / MCP / API / SMB / SFTP
┌──────────────────────────▼───────────────────────────┐
│                 数据访问与智能层                      │
│ 权限代理 · 文档解析 · OCR · 搜索索引 · RAG · 工作流   │
└──────────────────────────┬───────────────────────────┘
                           │ 受控读写 / 元数据 / 原文引用
┌──────────────────────────▼───────────────────────────┐
│                 NAS 数据与服务层                      │
│ 文件 · 代码归档 · 照片 · 视频 · Docker · 数据库备份   │
└──────────────────────────┬───────────────────────────┘
                           │ 快照 / 校验 / 异地复制
┌──────────────────────────▼───────────────────────────┐
│                 保护与恢复层                          │
│ 版本备份 · 离线副本 · 异地副本 · 恢复演练 · 审计      │
└──────────────────────────────────────────────────────┘
                           │
              Mac / PC / 手机 / 第二台 NAS / 云存储
~~~

**关键原则：NAS 负责保存和提供数据；有算力的 Mac、工作站或云端负责重计算；AI Agent 只获得完成任务所需的最小权限。**

## 推荐的数据分工

以个人开发者 / AI 创业团队为例：

| 位置 | 主要职责 | 不建议做什么 |
| --- | --- | --- |
| GitHub | 代码版本真源、Issue、PR、发布记录 | 不存放密钥、客户隐私和未经脱敏的数据集 |
| Mac / 开发电脑 | 当前工作分支、编译、测试、AI Coding | 不把唯一副本留在本机 |
| NAS | 大文件、项目归档、共享素材、备份、容器持久化数据 | 不把 NAS 单机当成唯一备份 |
| AI / Agent | 检索、理解、生成、自动化和受控操作 | 不授予默认全盘读写或删除权限 |
| 异地备份 | 防盗窃、火灾、勒索软件和设备整体故障 | 不与 NAS 共用唯一账号和唯一密钥 |

**代码工作流特别提醒：** 活跃 Git 工作树优先放本机 SSD。不要让多个 Agent 同时在 SMB 网络共享上的同一个 Git 工作树里改文件。NAS 更适合存项目归档、镜像、数据集、构建产物和备份；GitHub 负责版本协作。

## 完整知识地图

### A. NAS 基础与硬件
- [01 · NAS 基础、硬件与选购](docs/01-nas-fundamentals.md)
- [02 · 存储设计、文件系统与权限](docs/02-storage-design.md)
- [11 · 品牌与系统横向比较](docs/11-platform-comparison.md)

### B. 网络、安全与可靠性
- [04 · 网络、协议与远程访问](docs/04-networking-and-remote-access.md)
- [05 · 备份、快照与灾难恢复](docs/05-backup-and-disaster-recovery.md)
- [06 · NAS 安全基线](docs/06-security.md)
- [14 · 性能优化与容量规划](docs/14-performance-and-capacity.md)

### C. 服务与自动化
- [07 · Docker、Compose 与自托管服务](docs/07-docker-and-self-hosting.md)
- [10 · 自托管应用地图](docs/10-self-hosted-apps.md)
- [13 · 家庭、影音、照片与团队场景](docs/13-home-media-and-team.md)

### D. AI 与开发者工作流
- [03 · AI 时代 NAS 架构](docs/03-ai-era-architecture.md)
- [08 · AI Agent、MCP、Skill 与 NAS](docs/08-ai-agent-nas.md)
- [09 · GitHub、Mac 与 NAS 代码协作](docs/09-github-mac-nas-workflow.md)
- [16 · AI 知识库、索引与 RAG](docs/16-ai-knowledge-and-rag.md)
- [17 · 自动化工作流与任务编排](docs/17-automation-workflows.md)

### E. 实战、运维与持续维护
- [12 · 极空间 Z2 Pro 实战](docs/12-zspace-z2-pro.md)
- [15 · 故障排查手册](docs/15-troubleshooting.md)
- [18 · 部署模板与检查清单](docs/18-templates-and-checklists.md)
- [19 · 术语表与概念解释](docs/19-glossary.md)
- [20 · 官方资料、项目与参考来源](docs/20-sources-and-references.md)

### F. 平台专项与进阶实战
- [极空间官方 Agent Skill：安装、授权、验收](docs/26-zspace-agent-skill.md)
- [7 天把 NAS 变成生产力基础设施](docs/27-seven-day-playbook.md)
- [对抗式审核台账](docs/28-adversarial-review.md)
- [English overview](README.en.md)
- [多品牌平台实战指南](docs/platforms/README.md)
- [自托管应用部署配方](docs/21-application-recipes.md)
- [40 个 NAS Homelab 实验](docs/22-homelab-projects.md)
- [灾难恢复实验室](docs/23-disaster-recovery-lab.md)
- [性能测试与基准记录](docs/24-performance-benchmark.md)
- [NAS 的 100 种玩法](docs/25-100-nas-plays.md)
- [配置示例与脚本](examples/README.md)
- [GitHub 项目归档到 NAS 脚本](scripts/archive-git-to-nas.sh)

## 覆盖的平台

本项目采用「通用原理 + 厂商差异 + 真实设备验证」的组织方式。

| 平台 | 重点覆盖 |
| --- | --- |
| 极空间 ZSpace | 官方应用、Skill / Agent、Docker、文件共享、备份、媒体库、Z2 Pro 实测 |
| Synology DSM | Storage Manager、Btrfs、Snapshot Replication、Hyper Backup、Container Manager |
| QNAP QTS / QuTS hero | Storage & Snapshots、HBS、Container Station、QuTS hero / ZFS |
| TrueNAS SCALE | ZFS、Dataset、SMB/NFS、Snapshots、Replication、Apps |
| Unraid | Array、Pools、Docker、VM、ZFS、社区应用 |
| 飞牛 fnOS | AI Agent 授权、Skill、Docker、文件与应用管理 |
| UGREEN NAS | UGOS Pro、Docker、备份、远程访问（按机型和系统版本核对） |
| 自组 Linux NAS | Debian / Ubuntu、Samba、NFS、ZFS / Btrfs、Docker Compose |

任何品牌功能都必须注明系统版本、机型限制和验证日期。不要把某个品牌的按钮名称、功能或许可条件直接套用到另一品牌。

## 真实设备实验室：极空间 Z2 Pro

本项目会以真实使用中的极空间 Z2 Pro 作为长期案例，并把「官方规格」「实际测量」「推断」「待验证」分开记录。

官方产品页列出的核心规格包括：Rockchip RK3568 四核 Cortex-A55 2GHz、4GB DDR4、2.5GbE 网口、双 SATA 硬盘位和一个 M.2 NVMe 2280 插槽。具体功能和性能仍以设备固件、应用版本、硬盘和网络环境为准。

这类 4GB ARM64 设备适合做文件服务、轻量 Docker、备份、下载和轻量自动化；不应默认承担大型本地 LLM、重型向量数据库或多路实时转码。AI 推理可以放在 Mac / 工作站 / 云端，NAS 通过受控接口提供数据。

## 安全红线

- RAID / ZDR / 双盘冗余不是备份。
- NAS 管理后台、SMB、SSH、Docker API 不要直接暴露公网。
- 不要把 NAS 管理员密码、OAuth Token、Cloudflare 凭证写进 Git 仓库。
- 不要给 AI Agent 默认授予全盘删除、回收站清空、用户管理和系统管理权限。
- 不要把数据库的数据目录直接放在普通 SMB 网络共享上。
- 更新前备份配置和数据；恢复演练必须真的执行，不能只看「备份成功」。
- 不要盲目执行复制粘贴来的 root 命令；先看目标路径、权限、影响范围和回滚方式。

完整说明见 [安全基线](docs/06-security.md) 与 [备份恢复](docs/05-backup-and-disaster-recovery.md)。

## 项目质量标准

**验证标记：** 官方文档已核对 ≠ 目标机型实测；示例配置 ≠ 已部署服务；归档成功 ≠ 可恢复备份。每个实测案例应记录版本、结果及限制。

每个教程尽量包含：

1. **适用范围**：品牌、机型、系统版本、CPU 架构和资源要求。
2. **目标与边界**：解决什么问题，不解决什么问题。
3. **前置条件**：网络、存储、权限、软件版本和成本。
4. **可执行步骤**：菜单路径、命令、配置文件和示例。
5. **验证方法**：如何确认真的生效，而不是只看任务显示成功。
6. **安全风险**：数据暴露、权限、端口、密钥和破坏性操作。
7. **备份与恢复**：备份什么、恢复什么、如何验证恢复结果。
8. **故障排查**：症状、原因、检查命令和回滚。
9. **来源与日期**：优先官方文档、版本说明和项目原始仓库。

## 维护规则

- 更新日期：2026-11-29。
- 版本变化快的内容以官方文档和 Release Notes 为准。
- 重要配置要固定版本或注明适用版本，禁止把未经验证的 latest 标签当成生产建议。
- 社区项目必须标注「第三方 / 非厂商官方」。
- 发现安全问题先提交修复或 Issue，不公开用户凭证、IP、序列号、家庭目录和日志中的个人信息。
- 每次升级至少更新对应文档、来源日期和验证状态。

## 作者与项目

**AI 酋长 Andy** · AI 产品化实战与开源项目

- GitHub：<https://github.com/AIPMAndy>
- 官网：<https://metaver.vip/>
- 知识库：<https://kb.metaver.vip/>
- X：<https://x.com/AIPMAndy>
- 微信：AIPMAndy

FreeNAS 采用 MIT License。厂商商标、软件和服务归各自权利人所有。本项目为独立社区知识库，不构成任何厂商的官方支持承诺。

---

**如果你只记住一句话：NAS 不只是用来存文件，而是让自己的数据长期可控、可检索、可备份、可被 AI 安全调用。**
