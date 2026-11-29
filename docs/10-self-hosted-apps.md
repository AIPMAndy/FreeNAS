# 10 · 自托管应用地图：NAS 上值得部署什么

> 选应用的顺序：先解决真实问题，再考虑部署。每多一个服务，就多一份升级、权限、备份和安全责任。

## 1. 文件、同步与个人云

| 项目 | 用途 | 资源与注意点 |
| --- | --- | --- |
| Nextcloud | 私人云盘、协作、日历和插件 | 组件较多，数据库与文件需一起备份 |
| Syncthing | 设备间文件同步 | 同步不是备份，删除和加密可能同步传播 |
| Seafile | 文件同步与共享 | 关注客户端兼容、数据库和数据目录备份 |
| File Browser | 轻量 Web 文件管理 | 必须配置身份认证和目录边界 |
| SFTPGo | SFTP / WebDAV / 文件传输 | 适合团队上传入口，需限制用户目录 |

## 2. 照片与视频

### Immich
个人照片和视频管理，提供移动端备份、时间线、搜索和机器学习相关能力。

- 官方要求：Linux / Unix 类环境优先；Docker Compose 部署。
- 官方文档当前列出最低 6GB RAM、推荐 8GB；4GB 设备可以考虑关闭机器学习功能，但仍需谨慎评估实际负载。
- 数据库应放在本地 SSD 等符合要求的文件系统，不要把 PostgreSQL 数据目录放在普通网络共享。
- 备份时同时考虑原始照片 / 视频和数据库。
- 官方资料：[Requirements](https://docs.immich.app/install/requirements/) · [Backup and Restore](https://docs.immich.app/administration/backup-and-restore/)

### Jellyfin / Plex / Emby
家庭影音管理与串流。

- 优先确认电视、手机和播放器是否支持原文件直放。
- 只有需要实时转码时，才重点考察 CPU / GPU 硬件转码。
- 字幕烧录、HDR tone mapping 和音轨转换可能显著增加算力需求。
- 电影元数据和海报可以重建，但用户自制字幕、家庭视频和独有素材必须备份。
- 不要默认所有 ARM NAS 都支持容器内硬件转码。

## 3. 文档与知识管理

### Paperless-ngx
把扫描件、PDF、合同、票据和纸质文档整理成可搜索档案。

- 通过消费目录导入，进行 OCR、文本提取、标签和元数据管理。
- 原始文件与数据库都要备份。
- 消费目录是临时入口：被系统处理后，文件会进入 Paperless 自己的存储结构。
- OCR 会消耗 CPU；批量导入建议在空闲时段进行。
- 官方资料：[Usage](https://docs.paperless-ngx.com/usage/)

### 其他选择
- Obsidian：Markdown 知识库，文件可放 NAS，但多人同时编辑和同步冲突需要设计。
- Wiki.js / BookStack：团队知识库，需备份数据库和附件。
- Calibre-Web：电子书库前端，注意数据库和书籍文件的一致性。

## 4. 密码与身份

### Vaultwarden
兼容 Bitwarden 客户端的社区服务器实现。

- 适合个人自托管密码库。
- 不是 Bitwarden 官方服务器；使用前理解兼容边界。
- 密码库主密码、恢复码和备份密钥必须独立保存。
- 数据库、附件、RSA 密钥等需要一起备份。
- 关闭开放注册，开启 MFA，限制公网访问。
- 参考 Andy 的配套项目：[FreePassword](https://github.com/AIPMAndy/FreePassword)

## 5. 自动化与集成

| 项目 | 用途 | 注意点 |
| --- | --- | --- |
| n8n | 可视化工作流、API 集成 | 凭证加密密钥必须备份；Webhook 要加认证 |
| Node-RED | 事件驱动自动化 | 限制编辑器和管理接口访问 |
| Home Assistant | 智能家居中枢 | USB / 蓝牙 / Zigbee 直通依设备而异 |
| Uptime Kuma | 服务可用性监控 | 监控面板本身也要保护 |
| Grafana + Prometheus | 指标采集与可视化 | 需要容量、保留和权限规划 |
| ntfy | 自托管通知 | Token 和订阅权限需管理 |

## 6. 开发与数据服务

| 项目 | 用途 | 注意点 |
| --- | --- | --- |
| Forgejo / Gitea | 私人 Git 服务 | 代码真源和备份策略要明确 |
| MinIO | S3 兼容对象存储 | 关注版本、许可和部署模式 |
| PostgreSQL | 结构化数据 | 数据目录、WAL 和备份要按官方方法 |
| Redis / Valkey | 缓存、队列 | 不要无认证暴露公网 |
| Meilisearch | 全文检索 | 中文分词和查询质量需真实数据验证 |
| Qdrant | 向量检索 | 资源需求随向量规模和索引参数变化 |

## 7. AI 应用

| 组件 | 角色 | 推荐放置位置 |
| --- | --- | --- |
| Ollama | 本地模型运行 | 有足够内存 / CPU / GPU 的计算机 |
| Open WebUI | 模型交互界面 | NAS 或独立主机，连接外部模型服务 |
| AnythingLLM | 文档问答 / RAG 工作流 | 有足够资源的主机，原文仍放 NAS |
| Qdrant | 向量索引 | 独立计算节点或高配 NAS |
| Docling | 文档结构解析 | Mac / 工作站 / 云端批处理 |
| faster-whisper / whisper.cpp | 音视频转写 | 有足够算力的计算节点 |
| MCP Server | 受控工具接口 | 单独用户、最小权限、可审计 |

不要把所有 AI 组件装在 NAS 上。NAS 更适合作为原始资料和持久化数据层；重型解析、Embedding 和模型推理放到有算力的机器。

## 8. 安装前打分

每个候选应用先按 1–5 分评估：

- 解决的问题是否真实存在？
- 是否支持当前 CPU 架构？
- RAM / CPU / 存储是否满足要求？
- 是否有活跃维护和安全更新？
- 是否有清晰的备份与恢复文档？
- 是否有成熟客户端？
- 是否能通过 VPN / 内网安全访问？
- 是否能被其他服务替代？

低分应用先不要部署。不要为了截图好看而把 NAS 变成一堆无人维护的容器。
