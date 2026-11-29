# 12 · 极空间 Z2 Pro 实战：从家庭 NAS 到 AI 数据节点

> 本章以 Andy 的真实设备作为实验案例。官方规格、历史实测和待验证事项分开写，避免把单台设备的表现当成所有型号的结论。

## 1. 官方硬件规格

极空间 Z2 Pro 官方产品页列出的规格：

| 项目 | 官方参数 |
| --- | --- |
| CPU | Rockchip RK3568，4 核 Cortex-A55，2GHz |
| GPU | ARM Mali-G52 |
| NPU | 标称 1 TOPS |
| 内存 | 4GB DDR4 |
| eMMC | 32GB |
| 网络 | 2.5GbE × 1 |
| SATA | SATA 3 6Gbps × 2 |
| M.2 | 1 个 M.2 NVMe 2280 插槽 |

来源：[极空间 Z2 Pro 官方产品页](https://www.zspace.cn/z2pro/)

**注意：** NPU 标称算力不代表任意 LLM、Embedding 或 Docker AI 镜像都能自动调用它。必须确认驱动、运行时、模型格式和应用支持。

## 2. 官方存储与扩展能力

Z2 Pro 官方页面还列出：
- 双 3.5 英寸硬盘位，单盘最高支持容量以当前兼容清单为准；产品页标注最高 30TB × 2。
- 自研 ZDR 动态备份模式。
- 2.5GbE、NVMe、USB 3.0 和 HDMI 2.0。
- 官方描述支持多种手机、电脑和浏览器终端。
- 官方列出手机、网盘、微信附件和 Mac 时光机器等备份方式。

ZDR 是极空间自己的存储方案名称，不应直接等同于 RAID 1、RAID 5 或 ZFS RAIDZ。扩容、换盘和重建前要阅读设备当前版本的官方说明，并确保有独立备份。

官方规格核对日期：2026-11-29。官方规格和功能说明：[Z2 Pro 产品页](https://www.zspace.cn/z2pro/)

## 3. 适合承担的工作

- 家庭照片、视频和文档归档。
- Mac / PC 文件共享。
- 备份目标和冷数据存储。
- 下载任务和轻量媒体服务。
- 少量轻量 Docker 容器。
- Vaultwarden 等资源占用较低的服务（需按应用要求配置安全和备份）。
- 作为 AI Agent 的受控文件访问端。
- 作为 AndyDATA 原始资料和归档数据层。

## 4. 不建议直接承担的工作

- 大型本地 LLM 推理。
- 高并发向量数据库和大规模 Embedding。
- 多路高码率实时转码。
- 大量 OCR 与视频转写同时运行。
- 多个大型数据库和重型应用同时运行。
- 未经验证的 x86-only 容器镜像。

4GB RAM 是重要边界。若要做 AI 文档处理，建议 NAS 保存原文，由 Mac 或工作站执行解析、OCR、Embedding 和推理。

## 5. Z2 Pro 上的服务分级

| 服务 | 适配建议 | 理由 |
| --- | --- | --- |
| SMB 文件共享 | 推荐 | NAS 核心用途 |
| 手机照片备份 | 推荐 | 由官方应用承担 |
| 下载任务 | 可用 | 控制并发和磁盘写入 |
| Vaultwarden | 可评估 | 轻量，但安全和恢复要求高 |
| Paperless-ngx | 谨慎 | OCR / 数据库会消耗 CPU 和 RAM |
| Immich | 谨慎 | 官方推荐 8GB、常规最低 6GB；允许 4GB 关闭机器学习，但本机完整部署仍待验证 |
| Jellyfin | 按格式实测 | 是否转码取决于解码器、硬件和容器设备映射 |
| Qdrant / 向量库 | 不建议默认部署 | 索引和内存需求随数据量增长 |
| Ollama / 大模型 | 不建议作为主力 | 内存和算力不足以支撑通用生产体验 |

Immich 官方要求：[Hardware Requirements](https://docs.immich.app/install/requirements/)

## 6. 推荐的数据目录

在 NAS 上建立独立目录，不要把所有项目混在一个共享目录：

~~~text
个人空间/
├── 00_Inbox/
├── 01_Personal/
├── 02_Family/
├── 03_Photos/
├── 04_Media/
├── 05_Projects/
│   ├── GitHub-Archives/
│   ├── Datasets/
│   ├── Build-Artifacts/
│   └── Releases/
├── 06_Knowledge/
├── 07_Backups/
├── 08_Containers/
└── 99_Cold-Archive/
~~~

具体目录权限按个人空间、团队空间和应用账号分开设置。

## 7. AI Coding 文件流

Andy 的实践建议：

~~~text
GitHub
  │ clone / fetch / push
  ▼
Mac 本地 SSD 工作区
  │ commit / test / review
  ├──────────────► GitHub 代码真源
  │
  └── 已验收归档 / 数据集 / 构建产物
                   ▼
                Z2 Pro NAS
                   │
              只读索引 / 备份
                   ▼
             AI Agent / AndyDATA
~~~

- 活跃工作树放 Mac 本地 SSD。
- GitHub 保存提交历史和协作记录。
- NAS 保存项目归档、数据集、构建产物和备份。
- AI Agent 从明确授权的项目目录读取资料。
- Agent 写入先进入 staging，验收后再移动到正式目录。
- 不让多个 Agent 直接共享一个 SMB Git 工作树。

## 8. 已记录的设备实践

### 极空间官方 Skill

[官方下载安装与只读验收](26-zspace-agent-skill.md)。


历史记录显示，2026-11-16 已安装极空间官方 Skill v0.3.11，并完成 OAuth 连接和只读状态检查。凭证保存在 macOS Keychain。此为历史验收记录；当前状态、版本和授权必须在实际使用前重新检查。

### Vaultwarden 迁移

2026-11-26 曾将 Vaultwarden 从 Mac 迁移到极空间，完成加密回滚备份、隔离恢复检查、数据库完整性检查和外部 HTTPS / API 验证。后续客户端同步也通过实际 API 请求验证。该案例可作为「NAS 托管关键服务」的实战样本，但任何部署都必须重新核对当前版本、路径和备份。

### 视频工作区

Andy 的视频项目曾指定 NAS 为素材与工作成果的长期归档位置。实际 SMB 挂载可能中断，因此采用「本机固定入口 + NAS 真源 + 开工前检查」的方式更稳妥。不要把网络共享挂载是否在线当成永久事实。

## 9. 设备验收基准

首次部署和重大更新后记录：

- 系统版本和固件版本。
- CPU / 内存 / 温度 / 负载。
- 硬盘型号、SMART、温度和健康状态。
- 存储池状态和可用容量。
- 网络协商速率和实际吞吐。
- Docker 容器列表、镜像架构、内存峰值。
- 备份任务最近成功时间。
- 最近一次恢复演练结果。
- Agent 授权工具清单与权限范围。

不要在公开 Issue、截图或日志里暴露序列号、设备 SN、家庭公网 IP、账号和 Token。

## 10. 参考资料

- [Z2 Pro 官方规格](https://www.zspace.cn/z2pro/)
- [极空间官方帮助中心](https://www.zspace.cn/help/index-video.html?cid=10000)
- [极空间官方常见问题](https://m.zspace.cn/software/qa.html)
- [极空间 WorkBuddy 连接器](https://www.npmjs.com/package/@zenithspace/nas-connector)
- [zspace-cli（第三方社区项目）](https://pypi.org/project/zspace-cli/)

<!-- andy-contact:start -->
---
**作者：AI 酋长 Andy** · [个人官网 metaver.vip](https://metaver.vip/) · 微信：`AIPMAndy`（备注 FreeNAS） · [更多开源项目](https://github.com/AIPMAndy)
<!-- andy-contact:end -->
