# FreeNAS · AI 时代的 NAS 私有数据中心实战手册

**AI-Era NAS Playbook — Store your data. Run your services. Connect your agents. Own your digital infrastructure.**

把 NAS 从「网络硬盘」升级为个人私有数据中心：系统覆盖 **选购硬件、存储架构、3-2-1 备份容灾、安全基线、Docker 自托管、AI Agent / MCP / Skill 接入、GitHub + Mac + NAS 代码协作、极空间 Z2 Pro 真实设备实测与 100 种实用玩法**。

> **免责声明**：FreeNAS 是本仓库的项目名称，指 AIPMAndy 维护的独立开源 NAS 实战知识库；本项目**不是**旧版 FreeNAS 操作系统，也不隶属于 iXsystems、TrueNAS、Synology、QNAP、极空间、飞牛、绿联或其他硬件厂商。

<!-- andy-contact:start -->
**[在线文档站（支持全文搜索）](https://aipmandy.github.io/FreeNAS/)** · [7 天落地路线](docs/27-seven-day-playbook.md) · [100 种 NAS 玩法](docs/25-100-nas-plays.md) · [AI Agent 接入](docs/08-ai-agent-nas.md) · [极空间 Z2 Pro 实战](docs/12-zspace-z2-pro.md) · [安全基线](docs/06-security.md) · [English](README.en.md)

**作者：AI 酋长 Andy · 星觉科技** — [个人官网](https://metaver.vip/) · [公司官网](https://www.a6no1.cn/) · [AI 醒觉知识库](https://kb.metaver.vip/) · 微信 `AIPMAndy`（备注 FreeNAS）

---
<!-- andy-contact:end -->

## 核心亮点一览

| 维度 | 内容规模与特点 | 直达入口 |
| --- | --- | --- |
| **在线文档站** | 40+ 静态页面、本地全文检索、章节目录、深浅色模式、零外部 CDN 依赖 | [在线阅读](https://aipmandy.github.io/FreeNAS/) |
| **系统化手册** | 29 篇结构化中文专题，覆盖从选机、存储、网络、安全到 AI 知识库全链路 | [完整知识地图](#完整知识地图) |
| **7 天落地路线** | 按天拆解可执行清单：目录规范 → 权限 → 备份 → 挂载 → AI 只读接入 | [7 天实战路线](docs/27-seven-day-playbook.md) |
| **100 种实用玩法** | 覆盖家庭影音、照片管理、开发者归档、AI Agent 知识库、自动化与 Homelab | [100 种玩法](docs/25-100-nas-plays.md) |
| **8 大主流平台** | 极空间 / 群晖 DSM / 威联通 / TrueNAS SCALE / Unraid / 飞牛 fnOS / 绿联 / 自组 Linux | [多品牌平台指南](docs/platforms/README.md) |
| **真实设备与脚本** | 极空间 Z2 Pro 实测 + 官方 Agent Skill 验收 + 带校验防覆盖的 Git 归档脚本 | [Z2 Pro 实战](docs/12-zspace-z2-pro.md) · [归档脚本](scripts/archive_git_to_nas.py) |

## 这不是一本普通 NAS 说明书

传统 NAS 教程通常停留在：创建存储池、开 SMB、备份手机、看电影。

AI 时代，NAS 的价值正在发生根本变化：

1. **数据主权**：个人文件、照片、代码、项目资料、家庭档案保存在自己掌控的基础设施里。
2. **持续服务**：Docker、自动化、密码库、文档管理、媒体服务和家庭服务可以长期稳定运行。
3. **AI 可安全调用**：Agent 通过受控 API、MCP、官方 Skill 或只读索引访问数据，不再局限于单次聊天窗口的上下文。
4. **跨设备清晰分工**：Mac、Windows、手机、云电脑、GitHub 与 NAS 各司其职，避免数据孤岛与冲突。
5. **可验证可恢复**：权限隔离、版本控制、快照、异地备份和真实恢复演练共同构成可靠性，而不是盲目堆硬盘。

本项目不把「装了多少 Docker」当成能力。每个方案都回答七个硬问题：**解决什么问题、需要多少资源、如何部署、如何验证、如何备份、失败如何恢复、有哪些安全代价**。

## 从这里开始

| 你想做什么 | 推荐入口 |
| --- | --- |
| 7 天快速把 NAS 建成生产力基础设施 | [7 天实战路线](docs/27-seven-day-playbook.md) |
| 第一次买 NAS / 评估硬件与盘位 | [01 · 选购与硬件规划](docs/01-nas-fundamentals.md) |
| 设计硬盘、目录、共享与最小权限 | [02 · 存储与文件系统](docs/02-storage-design.md) |
| 理解 AI 时代 NAS 的四层整体架构 | [03 · AI 时代架构](docs/03-ai-era-architecture.md) |
| 让 Codex、Claude Code、WorkBuddy 安全使用 NAS | [08 · AI Agent 接入](docs/08-ai-agent-nas.md) |
| 极空间官方 Skill 安装、OAuth 授权与验收 | [26 · 极空间官方 Skill 教程](docs/26-zspace-agent-skill.md) |
| 把 GitHub 代码与项目归档安全放进 NAS | [09 · GitHub、Mac 与 NAS 协作](docs/09-github-mac-nas-workflow.md) |
| 部署 Docker / Compose 与常用自托管服务 | [07 · Docker 与自托管](docs/07-docker-and-self-hosting.md) · [10 · 自托管应用地图](docs/10-self-hosted-apps.md) |
| 设计 3-2-1 备份、快照与异地容灾 | [05 · 备份与灾难恢复](docs/05-backup-and-disaster-recovery.md) · [23 · 灾难恢复实验室](docs/23-disaster-recovery-lab.md) |
| 远程访问、内网穿透、组网与安全加固 | [04 · 网络与远程访问](docs/04-networking-and-remote-access.md) · [06 · 安全基线](docs/06-security.md) |
| 使用极空间 Z2 Pro 真实设备实测参考 | [12 · Z2 Pro 实战](docs/12-zspace-z2-pro.md) |
| 寻找灵感与排查常见故障 | [25 · 100 种 NAS 玩法](docs/25-100-nas-plays.md) · [15 · 故障排查手册](docs/15-troubleshooting.md) |

## AI 时代的 NAS 四层架构

推荐把系统清晰拆成四层，而不是把所有重计算任务都硬塞进 NAS：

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

**核心原则：NAS 负责保存和提供数据；算力充沛的 Mac、工作站或云端负责重计算；AI Agent 仅获得完成当前任务所需的最小权限。**

## 推荐的数据分工

以个人开发者 / AI 创业团队为例：

| 位置 | 主要职责 | 不建议做什么 |
| --- | --- | --- |
| **GitHub** | 代码版本真源、Issue、PR、发布记录 | 不存放密钥、客户隐私和未经脱敏的数据集 |
| **Mac / 开发电脑** | 当前活跃工作分支、编译、测试、AI Coding | 不把唯一副本留在本机硬盘 |
| **NAS** | 大文件、项目归档、共享素材、备份、容器持久化数据 | 不把 NAS 单机当成唯一备份 |
| **AI / Agent** | 检索、理解、生成、自动化和受控操作 | 不授予默认全盘读写、删库或系统管理权限 |
| **异地备份** | 防盗窃、火灾、勒索软件和设备整体故障 | 不与 NAS 共用唯一账号和唯一密钥 |

**代码工作流特别提醒：** 活跃 Git 工作树优先放在本机 SSD，不要让多个 Agent 同时在 SMB 网络共享上的同一个 Git 工作树里改文件。NAS 更适合存项目归档、镜像、数据集、构建产物和备份；可直接使用本仓库提供的 [安全归档脚本](scripts/archive_git_to_nas.py)（含远程挂载校验、敏感文件拦截、SHA-256 回读验证与防覆盖机制）。

## 完整知识地图

### A. NAS 基础与硬件
- [00 · 学习路线与文档地图](docs/00-roadmap.md)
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
- [21 · 自托管应用部署配方](docs/21-application-recipes.md)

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
- [25 · NAS 的 100 种玩法](docs/25-100-nas-plays.md)
- [26 · 极空间官方 Agent Skill：安装、授权与验收](docs/26-zspace-agent-skill.md)
- [27 · 7 天把 NAS 变成生产力基础设施](docs/27-seven-day-playbook.md)
- [28 · 对抗式审核台账](docs/28-adversarial-review.md)
- [22 · 40 个 NAS Homelab 实验](docs/22-homelab-projects.md)
- [23 · 灾难恢复实验室](docs/23-disaster-recovery-lab.md)
- [24 · 性能测试与基准记录](docs/24-performance-benchmark.md)
- [多品牌平台实战指南](docs/platforms/README.md)（[极空间](docs/platforms/zspace.md) · [Synology](docs/platforms/synology.md) · [QNAP](docs/platforms/qnap.md) · [TrueNAS](docs/platforms/truenas.md) · [Unraid](docs/platforms/unraid.md) · [飞牛 fnOS](docs/platforms/fnos.md) · [UGREEN](docs/platforms/ugreen.md) · [Linux NAS](docs/platforms/linux-nas.md)）
- [配置示例与脚本](examples/README.md) · [Git 归档脚本（Shell）](scripts/archive-git-to-nas.sh) · [Git 归档脚本（Python）](scripts/archive_git_to_nas.py)
- [English Overview](README.en.md)

## 覆盖的 8 大平台

本项目采用「通用原理 + 厂商差异 + 真实设备验证」的组织方式，避免把单一品牌按钮路径误套到其他系统：

| 平台 | 重点覆盖 | 专项指南 |
| --- | --- | --- |
| **极空间 ZSpace** | 官方应用、Skill / Agent、Docker、文件共享、备份、媒体库、Z2 Pro 实测 | [查看指南](docs/platforms/zspace.md) |
| **Synology DSM** | Storage Manager、Btrfs、Snapshot Replication、Hyper Backup、Container Manager | [查看指南](docs/platforms/synology.md) |
| **QNAP QTS / QuTS hero** | Storage & Snapshots、HBS、Container Station、QuTS hero / ZFS | [查看指南](docs/platforms/qnap.md) |
| **TrueNAS SCALE** | ZFS、Dataset、SMB/NFS、Snapshots、Replication、Apps | [查看指南](docs/platforms/truenas.md) |
| **Unraid** | Array、Pools、Docker、VM、ZFS、社区应用 | [查看指南](docs/platforms/unraid.md) |
| **飞牛 fnOS** | AI Agent 授权、Skill、Docker、文件与应用管理 | [查看指南](docs/platforms/fnos.md) |
| **UGREEN NAS** | UGOS Pro、Docker、备份、远程访问（按机型与系统版本核对） | [查看指南](docs/platforms/ugreen.md) |
| **自组 Linux NAS** | Debian / Ubuntu、Samba、NFS、ZFS / Btrfs、Docker Compose | [查看指南](docs/platforms/linux-nas.md) |

## 真实设备实验室：极空间 Z2 Pro

本项目以真实使用中的极空间 Z2 Pro 作为长期案例，并严格区分「官方规格」「实际测量」「推断」与「待验证」：

- 官方产品页核心规格：Rockchip RK3568 四核 Cortex-A55 2GHz、4GB DDR4、2.5GbE 网口、双 SATA 硬盘位与一个 M.2 NVMe 2280 插槽（具体能力以设备固件、应用版本、硬盘和网络环境为准）。
- 这类 4GB ARM64 设备适合做**文件服务、轻量 Docker、备份、下载和轻量自动化**；不应默认承担大型本地 LLM、重型向量数据库或多路实时转码。AI 推理优先放在 Mac / 工作站 / 云端，NAS 通过受控接口提供数据。

## 安全红线

- **RAID / ZDR / 双盘冗余不是备份**。
- **NAS 管理后台、SMB、SSH、Docker API 不要直接暴露公网**。
- **不要把管理员密码、OAuth Token、Cloudflare 凭证写进 Git 仓库**。
- **不要给 AI Agent 默认授予全盘删除、回收站清空、用户管理和系统管理权限**。
- **不要把数据库的数据目录直接放在普通 SMB 网络共享上**。
- **更新前备份配置和数据**；恢复演练必须真实执行，不能只看「任务显示成功」。
- **不要盲目执行复制粘贴来的 root 命令**；先确认目标路径、权限、影响范围和回滚方式。

完整说明见 [06 · NAS 安全基线](docs/06-security.md) 与 [05 · 备份与灾难恢复](docs/05-backup-and-disaster-recovery.md)。

## 本地构建静态站与运行测试

本仓库文档站完全静态构建、零外部 CDN 运行时依赖，本地即可构建与回归验收：

```bash
python3 -m pip install -r requirements.txt
python3 scripts/build_site.py
python3 -m unittest discover -s tests -v
node --check site/app.js

# 本地预览静态站
python3 -m http.server 8000 --directory dist
```

- 静态站构建与链接校验：`scripts/build_site.py`（检查全站内部 Markdown 链接与标题锚点）
- 站点与归档回归测试：`tests/test_site.py`、`tests/test_archive.py`
- 在线文档发布：通过 `.github/workflows/pages.yml` 自动构建并部署至 [https://aipmandy.github.io/FreeNAS/](https://aipmandy.github.io/FreeNAS/)

## 项目质量标准与维护规则

**验证标记：** 官方文档已核对 ≠ 目标机型实测；示例配置 ≠ 已部署服务；归档成功 ≠ 可恢复备份。每个实测案例均尽量注明版本、结果及限制。

1. **适用范围与边界**：标明品牌、机型、系统版本、CPU 架构与资源要求。
2. **可执行与可验证**：给出菜单路径、命令、配置与验证方法，而不是只贴截图或口号。
3. **安全与可回滚**：明确数据暴露风险、权限边界、备份项与故障排查步骤。
4. **来源可追溯**：优先引用官方文档、Release Notes 与原始开源仓库；社区项目明确标注「第三方 / 非厂商官方」。
5. **持续更新**：更新基准 `2026-11-29`，重要镜像固定版本，不把未验证的 `latest` 标签当生产建议。

欢迎按 [贡献指南](CONTRIBUTING.md) 与 [安全说明](SECURITY.md) 提交纠错、实测数据和新平台经验（请勿在 Issue/PR 中提交个人凭证、公网 IP、序列号或隐私日志）。

## 作者与项目

**AI 酋长 Andy · 星觉科技** — 面向企业提供 AI + IP 获客服务，面向个人提供高管 AI 陪跑与开源实战手册。文档全部免费阅读，不加微信也可获取全部源码与教程。

- 在线文档站：[https://aipmandy.github.io/FreeNAS/](https://aipmandy.github.io/FreeNAS/)
- 个人官网：[https://metaver.vip/](https://metaver.vip/)
- 公司官网：[https://www.a6no1.cn/](https://www.a6no1.cn/)
- AI + IP / 陪跑服务：[https://metaver.vip/services](https://metaver.vip/services)
- AI 醒觉知识库：[https://kb.metaver.vip/](https://kb.metaver.vip/)
- GitHub：[https://github.com/AIPMAndy](https://github.com/AIPMAndy) · X：[@AIPMAndy](https://x.com/AIPMAndy)
- 微信：`AIPMAndy`（交流 NAS、AI 工作流与企业落地，添加时可备注 FreeNAS）

FreeNAS 采用 [MIT License](LICENSE)。各第三方厂商商标、软件和服务归各自权利人所有。本项目为独立社区知识库，不构成任何厂商的官方支持承诺。

---

**如果你只记住一句话：NAS 不只是用来存文件，而是让自己的数据长期可控、可检索、可备份、可被 AI 安全调用。**
