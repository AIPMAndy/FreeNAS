# FreeNAS · 项目路线图

更新时间：2026-11-29

## 项目目标

建设一个可持续维护的 NAS 知识库和实战实验室，覆盖：

- 家庭用户：备份、照片、影音、共享、远程访问。
- 开发者：Docker、GitHub、代码归档、数据集和自托管服务。
- AI 从业者：Agent、MCP、Skill、RAG、个人数字大脑和自动化。
- 小团队：权限、协作、审计、备份和业务连续性。

## 内容状态

| 模块 | 当前状态 | 下一步 |
| --- | --- | --- |
| NAS 基础与选购 | 初版 | 增加硬盘型号、容量计算和功耗实测 |
| 存储与文件系统 | 初版 | 增加厂商 UI 逐步配置截图 |
| 网络与远程访问 | 初版 | 增加 WireGuard / Tailscale / Tunnel 实测 |
| 备份与恢复 | 初版 | 增加真实恢复演练记录和 RPO / RTO |
| 安全基线 | 初版 | 增加 Agent 权限越权测试 |
| Docker / Compose | 初版 | 增加经过架构验证的服务模板 |
| AI Agent 接入 | 初版 | 分别记录 ZSpace / fnOS / MCP 的安装步骤 |
| GitHub + Mac + NAS | 初版 | 增加归档脚本和校验清单 |
| 自托管应用 | 初版 | 增加资源分级和 ARM64 兼容表 |
| 极空间 Z2 Pro | 真实案例初版 | 补充温度、吞吐、容器资源和故障实测 |
| RAG / AI 知识库 | 架构初版 | 做端到端小规模检索实验 |
| 多品牌比较 | 初版 | 增加系统版本和机型边界 |
| 自动化 | 初版 | 增加备份巡检和项目归档工作流 |

## 对抗式审核与验证

[查看问题台账与发布验收](28-adversarial-review.md)。文档已补齐不意味着所有设备已实测，后续以 CI、实机记录与来源更新作为状态依据。

## P0：必须做扎实

- [ ] 极空间官方 Skill 的安装、授权、权限范围与撤销流程。
- [ ] WorkBuddy NAS Connector 的工具清单、凭证存储和安全审查。
- [ ] Z2 Pro ARM64 容器兼容性测试。
- [ ] Mac → NAS 的项目归档、SHA256 校验和恢复流程。
- [ ] Vaultwarden 在 NAS 上的备份和恢复演练。
- [ ] NAS 备份的 3-2-1-1-0 实战模板。
- [ ] Agent 只读、写入暂存区、高危操作确认机制。

## P1：应用与家庭场景

- [ ] Immich 在 4GB ARM 设备上的资源实测和限制说明。
- [ ] Paperless-ngx OCR 的资源规划和恢复演练。
- [ ] Jellyfin 直放 / 转码兼容矩阵。
- [ ] 家庭相册、共享目录和访客权限模板。
- [ ] 监控、UPS 和磁盘健康巡检。

## P2：跨品牌与高级玩法

- [ ] Synology DSM 逐步教程。
- [ ] QNAP QTS / QuTS hero 逐步教程。
- [ ] TrueNAS ZFS Dataset / Snapshot / Replication 实战。
- [ ] Unraid Array / Pools / Docker / ZFS 实战。
- [ ] 飞牛 fnOS Agent 授权与权限测试。
- [ ] UGREEN UGOS Pro 兼容性和应用生态核对。
- [ ] Linux 自组 NAS 与 SMB / NFS / ZFS 教程。

## 内容验收标准

每个标记为「已验证」的教程必须具备：
- 设备 / 系统 / 软件版本。
- 可重复的操作步骤。
- 实际成功证据。
- 失败场景与边界。
- 备份和恢复演练。
- 变更日期和来源链接。

只有方案、没有实测的内容必须标注「设计建议」或「待验证」，不能包装成已部署。

<!-- andy-contact:start -->
---
**作者：AI 酋长 Andy** · [个人官网 metaver.vip](https://metaver.vip/) · 微信：`AIPMAndy`（备注 FreeNAS） · [更多开源项目](https://github.com/AIPMAndy)
<!-- andy-contact:end -->
