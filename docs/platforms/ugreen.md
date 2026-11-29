# UGREEN NAS / UGOS Pro 实战

## 1. 使用前核对

UGREEN NAS 的型号和 UGOS Pro 版本会影响：
- CPU 架构。
- Docker / Compose 支持。
- NVMe 是否可作为存储。
- 虚拟机能力。
- 硬盘兼容性。
- 备份、快照和远程访问能力。

不要把某一款高配 NAS 的功能推广到所有型号。

## 2. 初始化流程

1. 更新系统。
2. 检查硬盘健康。
3. 规划存储池和共享文件夹。
4. 创建管理员与普通账号。
5. 开启 MFA（系统支持时）。
6. 配置 SMB / NFS 等所需协议。
7. 设置手机照片备份。
8. 设置电脑备份和异地备份。
9. 再部署 Docker 和第三方应用。

## 3. Docker 与 AI

- 检查镜像架构和 NAS 资源。
- 重要服务使用独立持久化目录。
- 数据库不要放在普通 SMB 共享目录。
- AI 推理根据 CPU / GPU / RAM 实际能力评估。
- Agent 使用独立用户和最小权限。
- 任何第三方连接器先检查源码和凭证管理。

## 4. 迁移注意

从其他品牌迁移时，不要直接搬硬盘就假设系统可识别。先导出数据、权限清单、Compose 配置和数据库备份，再复制文件并校验。

## 5. 官方入口

- [UGREEN NAS](https://nas.ugreen.com/)
- [UGREEN Support](https://support.ugreen.com/)
