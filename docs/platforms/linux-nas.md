# Debian / Ubuntu 自组 NAS

## 1. 适合谁

适合熟悉 Linux、愿意自己负责内核更新、磁盘管理、网络、权限、备份和安全的人。

优势是可控、生态广、硬件选择自由；代价是系统整合和维护责任都由自己承担。

## 2. 常见组件

| 需求 | 方案 |
| --- | --- |
| 文件共享 | Samba / NFS |
| 磁盘冗余 | mdadm / ZFS / Btrfs |
| 文件系统 | ext4 / XFS / Btrfs / ZFS |
| 容器 | Docker Engine + Compose |
| Web 管理 | Cockpit（按需求） |
| 磁盘监控 | smartmontools |
| 阵列监控 | mdadm / ZFS 状态 |
| 自动挂载 | systemd mount / fstab |
| 备份 | restic / borg / rsync |
| UPS | NUT |
| VPN | WireGuard |
| 监控 | Prometheus / Grafana / Uptime Kuma |

## 3. 安装顺序

1. 安装 Debian / Ubuntu Server。
2. 配置静态 DHCP 或固定 IP。
3. 更新系统并启用安全更新。
4. 检查磁盘、SMART 和温度。
5. 创建存储池和文件系统。
6. 创建用户、组和目录。
7. 配置 Samba / NFS。
8. 配置快照和备份。
9. 安装 Docker。
10. 逐个部署服务并监控。

## 4. Samba 最小化配置示例

下面是结构示例，路径、用户和权限必须替换为自己的环境。先在测试目录验证，再用于生产数据。

~~~ini
[projects]
   path = /srv/nas/projects
   browseable = yes
   read only = no
   guest ok = no
   valid users = @nas-projects
   create mask = 0660
   directory mask = 0770
~~~

创建 Linux 用户和组、设置目录属主、配置 Samba 密码后，再测试连接。不要用 Guest 或全盘写权限来绕过权限问题。

## 5. 安全要求

- SSH 使用密钥认证，限制来源地址。
- 禁止 root 远程登录（按管理策略）。
- 防火墙只开放必要端口。
- 不开放 SMB / NFS 到公网。
- 监控安全更新。
- 备份 /etc、Compose 文件、数据库和用户数据。
- 测试系统配置恢复。

## 6. 参考资料

- [Debian Documentation](https://www.debian.org/doc/)
- [Ubuntu Server Guide](https://ubuntu.com/server/docs)
- [Samba Documentation](https://www.samba.org/samba/docs/)
- [OpenZFS Documentation](https://openzfs.github.io/openzfs-docs/)
- [BorgBackup](https://borgbackup.readthedocs.io/)
- [restic](https://restic.net/)
