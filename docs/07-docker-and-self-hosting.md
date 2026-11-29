# 07 · Docker、Compose 与自托管服务

## 1. Docker 解决什么问题

Docker 把应用及其运行依赖封装成容器，便于部署、升级、隔离和迁移。NAS 上常见用途：

- 密码库、文档库、相册管理。
- 下载器、媒体服务器和字幕管理。
- 自动化工作流。
- 私人 Git、监控、DNS 和网络工具。
- 数据库、缓存、搜索服务。
- AI 工具的 Web UI、MCP Server 和索引服务。

容器不是虚拟机。容器共享宿主机内核；它不能替代 NAS 自身的权限、网络和备份设计。

## 2. 部署前检查

- CPU 架构：amd64 / arm64。
- 内存：系统保留后，容器是否有足够余量。
- 存储：配置、数据库、上传文件和缓存分别放在哪里。
- 网络：端口是否冲突，是否只绑定内网或 loopback。
- 权限：容器 UID/GID 是否能读写目标目录。
- 镜像：来源可信、版本固定、架构支持。
- 备份：是否知道要备份哪些目录和数据库。
- 更新：是否有升级说明、迁移步骤和回滚方案。

## 3. Compose 项目目录

推荐每个服务独立一个目录：

~~~text
Containers/
├── vaultwarden/
│   ├── compose.yaml
│   ├── .env.example
│   ├── data/
│   └── README.md
├── paperless/
│   ├── compose.yaml
│   ├── .env.example
│   ├── data/
│   └── README.md
└── immich/
    ├── compose.yaml
    ├── .env.example
    └── README.md
~~~

实际部署时，数据库、上传原件和应用配置要按官方文档分别挂载。不要为了目录整齐而改变应用要求的数据路径。

## 4. Compose 安全模板

下面是结构模板，不是可直接部署的完整应用。把镜像、端口和挂载替换成具体应用文档要求后再运行。

~~~yaml
services:
  app:
    image: vendor/image:PINNED_VERSION
    container_name: app-name
    restart: unless-stopped
    ports:
      - "127.0.0.1:18080:8080"
    environment:
      TZ: Asia/Shanghai
    volumes:
      - ./config:/config
      - ./data:/data
    # 应用支持时再启用以下加固项
    # read_only: true
    # cap_drop:
    #   - ALL
    # security_opt:
    #   - no-new-privileges:true
    # pids_limit: 256
~~~

重要提醒：
- 不要把管理服务端口默认绑定到 0.0.0.0。
- 不要使用未经审查的镜像。
- 不要盲目启用 read_only；部分应用需要写临时目录。
- 不要将所有容器都设为 privileged。
- 生产服务固定版本，不要依赖 latest 自动漂移。
- 密钥通过 Secret / 安全环境变量管理，不写进公开仓库。
- 端口绑定 loopback 只是网络限制之一，仍需配置反向代理 / VPN 的身份认证。

## 5. 容器持久化数据

必须区分：
- 配置：应用设置、账号、插件配置。
- 数据库：结构化数据和索引。
- 用户文件：照片、视频、文档、附件。
- 缓存：缩略图、临时文件、可重建索引。
- 日志：需要轮转和保留策略。

升级前阅读应用 Release Notes，确认数据库迁移和数据格式变化。不要只备份 Compose 文件而漏掉数据库与用户上传文件。

## 6. 更新流程

1. 阅读镜像发布说明和 Breaking Changes。
2. 检查备份最新且可恢复。
3. 记录当前镜像版本、配置和数据路径。
4. 拉取固定目标版本。
5. 更新前先在低风险环境验证。
6. 执行升级并观察日志、健康检查和业务功能。
7. 保留旧版本回滚路径，直到验收通过。
8. 记录升级时间、版本、异常和处理结果。

## 7. 资源限制

- 为重型服务设置 CPU / 内存限制。
- 数据库优先使用 SSD / NVMe，且遵循应用文件系统要求。
- 日志设置轮转，防止日志撑满磁盘。
- 不在低配 NAS 上同时运行 OCR、向量库、媒体转码和大模型推理。
- 监控容器重启次数、内存峰值、IO 等待和磁盘空间。

## 8. 常见容器故障

| 现象 | 检查 |
| --- | --- |
| 容器不断重启 | logs、healthcheck、环境变量、权限、端口 |
| Permission denied | 宿主目录 UID/GID、ACL、容器用户 |
| 数据丢失 | 是否写入容器临时层、卷挂载是否正确 |
| 更新后打不开 | 迁移日志、数据库版本、端口、依赖服务 |
| ARM 上启动失败 | 镜像是否提供 arm64 manifest |
| 磁盘占满 | 镜像层、日志、缓存、数据库、下载目录 |
| 容器可访问但外网打不开 | loopback 绑定、反向代理、VPN、DNS、认证策略 |

## 9. 参考资料

- [QNAP Container Station](https://www.qnap.com/en/software/container-station)
- [TrueNAS Apps](https://www.truenas.com/docs/scale/26/apps/apps/)
- [Unraid Docker 文档](https://docs.unraid.net/unraid-os/using-unraid-to/run-docker-containers/overview/)
- [Docker Compose 文档](https://docs.docker.com/compose/)
