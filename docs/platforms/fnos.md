# 飞牛 fnOS 实战

## 1. 主要模块

fnOS 帮助中心覆盖存储、文件共享、相册、影视、远程访问、备份、虚拟机、文件版本管理和 AI Agent 授权等内容。

官方帮助中心：[help.fnnas.com](https://help.fnnas.com/)

## 2. AI Agent 授权

官方文档说明，fnOS 可授权 Codex、Claude Code 等 AI Agent 访问 NAS。授权时可以按能力选择：
- 文件读取 / 写入。
- 相册。
- 下载。
- 网盘。
- 应用中心。
- Docker。
- 日志。
- 系统管理。
- 用户管理。
- 存储管理。

应用中心、Docker、日志和系统管理等高权限能力通常需要管理员。不要为了方便全选；按任务只勾选必要能力。

## 3. 推荐授权方式

1. 为 Agent 任务定义明确范围。
2. 安装对应版本 Skill。
3. 授权只读文件能力。
4. 先测试目标目录。
5. 确认权限隔离有效。
6. 有写入需求时单独授权指定目录。
7. 系统管理和删除操作逐项确认。
8. 任务结束撤销不再需要的授权。

## 4. 其他玩法

- 文件版本管理。
- 加密备份。
- SMB 多通道（需满足客户端和网络条件）。
- NFS / WebDAV。
- 相册 AI 搜索。
- OpenClaw 等 AI 场景（按官方教程和版本验证）。

## 5. 官方资料

- [fnOS 帮助中心](https://help.fnnas.com/)
- [授权 AI Agent 访问 NAS](https://help.fnnas.com/articles/v1/settings/authorize)
