# 09 · GitHub、Mac 与 NAS：AI Coding 数据协作

## 1. 三者职责必须清楚

| 系统 | 角色 | 真源 |
| --- | --- | --- |
| GitHub | 代码版本、Issue、PR、Release、协作 | 已提交的代码版本 |
| Mac / 开发机 | 当前工作区、分支、构建、测试、Agent 编码 | 当前正在开发的工作副本 |
| NAS | 项目归档、大文件、数据集、备份、容器数据 | 归档和存储副本，不自动成为代码版本真源 |

一个项目可以有多个副本，但必须明确哪一个是当前工作区、哪一个是远端版本、哪一个是备份。

## 2. 推荐目录结构

~~~text
NAS/Projects/
├── Active-Archive/
│   ├── FreeNAS/
│   │   ├── source-snapshots/
│   │   ├── releases/
│   │   ├── datasets/
│   │   ├── docs/
│   │   └── manifests/
│   └── AndyDATA/
├── Build-Artifacts/
├── Research-Datasets/
└── Cold-Archive/
~~~

活跃 Git 工作树放 Mac 本地 SSD。NAS 存归档、镜像、数据集、构建产物和备份。

## 3. 为什么不建议多个 Agent 直接在 SMB 上共用 Git 工作树

Git 工作区包含索引、锁文件、临时文件和大量小文件。多个 Agent 同时修改同一工作树可能出现：
- index.lock 冲突。
- 分支和 HEAD 被其他任务改变。
- 构建产物相互覆盖。
- 大量小文件在网络共享上变慢。
- SMB 断连造成写入失败。
- 不同 Agent 误把对方未提交修改一起提交。

更好的方式：
- 每个 Agent 独立工作树 / worktree。
- 每个任务独立分支。
- 用 PR 或明确的合并流程集成。
- NAS 只保存已提交快照和归档。
- 不要在一个共享目录里让多个 Agent 竞争同一份 .git 状态。

## 4. 一次项目归档流程

~~~bash
# 在 Mac 本地项目中
git status --short
git rev-parse HEAD
git log -1 --oneline

# 仅归档已提交树；先人工审查所有被跟踪的文件与密钥
git archive --format=tar.gz --output=project-source.tar.gz HEAD

# 计算校验和
shasum -a 256 project-source.tar.gz
~~~

Git archive 不会自动排除已提交的密钥或缓存；export-ignore 也可能省略已跟踪文件。Git LFS 对象、子模块、未提交文件和 Git 历史需另行备份。归档私有代码只能写到已授权、非公开共享，并按数据分级加密。

将归档、README、提交 SHA、版本号和校验和一起放到 NAS。若需要完整 Git 历史，另做 Git bundle 或镜像仓库归档。

## 5. NAS 作为 Git 备份的方式

### 方式 A：GitHub 远端 + NAS 定期镜像
适合个人和团队。将公开或私有仓库镜像到 NAS，私有仓库凭证需使用最小权限 Token 或 SSH Deploy Key。

### 方式 B：Git bundle
适合离线归档和跨设备迁移。Git bundle 可以保存分支和提交对象，但需要按文档管理 refs 和增量包。

### 方式 C：NAS 上的 bare repository
适合局域网内自托管 Git。需要 SSH 用户、权限、备份和访问审计。不要直接让多个用户共用一个普通工作目录。

### 方式 D：代码 + 数据集分离
代码走 Git；大文件、模型权重、原始数据集走 NAS 或对象存储；用 manifest 记录文件名、版本、哈希和获取方式。

## 6. AI Agent 代码任务的推荐验收

每次 Agent 完成任务后：
1. 说明修改文件清单。
2. 执行测试、构建和静态检查。
3. 检查 Git diff，不接受不明修改。
4. 确认没有密钥、Token、个人数据进入仓库。
5. 形成 commit / PR。
6. 将已验收的归档同步到 NAS。
7. 读回关键文件并核对哈希。
8. 更新项目清单和备份状态。

## 7. 使用项目归档脚本（安全加固版）

适用 macOS / Linux，Python 3.10+、Git、真实挂载的 SMB/NFS 私有共享。Windows 用户可采用独立的受控备份流程；不建议用 WSL 伪装普通本地目录为 NAS。先确认目标账号、共享权限与数据敏感度。

~~~bash
# 在 FreeNAS 仓库根目录运行；先审查已提交内容与目标权限
bash scripts/archive-git-to-nas.sh /path/to/repository /Volumes/YourNAS Projects/GitHub-Archives --reviewed
~~~

- 必须人工审查提交内容并明确传入 --reviewed；常见敏感文件名会触发拒绝，但文件名检测不能代替完整的秘密扫描。
- 只接受真实 SMB/NFS 挂载根目录，拒绝普通本地目录、路径逃逸、符号链接子目录和嵌套挂载。
- 本机临时目录生成压缩包，远程写入独立随机命名的归档目录；使用排他创建，不覆盖旧文件。
- 从 NAS 读回 SHA256 并与本机归档对比，成功后写入 complete.json；缺少或损坏完成清单的目录不应当作可用备份。
- 拒绝未提交工作区和归档中的符号链接；不删除源文件或旧归档。
- Python 本机临时归档会包含已提交内容，使用可信加密系统盘，不处理未获授权的客户或敏感数据。

这不是全量秘密扫描，也不是完整 Git 历史备份。网络文件系统的服务端行为、断电持久性、实际断线重连、用户 ACL 仍须实机核验；NAS 同一设备上的快照不能代替异地独立副本。CI 使用真实临时 Git 仓库和普通文件，模拟挂载判定进行负面测试；不是物理 SMB/NFS 测试。

失败时保留可能不完整的专用目录供核对；确认后再手动清理。恢复时先检查 complete.json、SHA256、提交 ID，在隔离目录解包测试，不覆盖当前工作区。

## 8. 不要备份什么

归档前检查并主动排除（Git 不会自动替你排除已提交内容）：
- .env 和密钥文件。
- SSH 私钥、云凭证、OAuth Token。
- 浏览器 Cookie 和会话数据。
- node_modules、缓存、临时构建目录（可重建时）。
- 用户数据和客户数据（除非有合法授权并加密存储）。
- 体积巨大但可从可信来源重下的缓存。

但排除前必须确认这些内容可重建。数据库、用户上传内容和独有素材不能因为看起来像缓存就删掉。

## 9. 参考资料

- [Git 官方文档](https://git-scm.com/doc)
- [GitHub Docs](https://docs.github.com/)
- [Git worktree 文档](https://git-scm.com/docs/git-worktree)

<!-- andy-contact:start -->
---
**作者：AI 酋长 Andy** · [个人官网 metaver.vip](https://metaver.vip/) · 微信：`AIPMAndy`（备注 FreeNAS） · [更多开源项目](https://github.com/AIPMAndy)
<!-- andy-contact:end -->
