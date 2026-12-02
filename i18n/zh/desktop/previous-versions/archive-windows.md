---
title: 旧版本发布说明
description: Docker Desktop for Windows 旧版本的发布说明
outline:
  - 2
  - 2
---

# 旧版本发布说明

本页面包含 Docker Desktop for Windows 旧版本的发布说明。

## 2018 年稳定版本

### Docker Community Edition 18.06.1-ce-win73 2018-08-29

* 升级
  - [Docker 18.06.1-ce](https://github.com/docker/docker-ce/releases/tag/v18.06.1-ce)

* 错误修复和小改进
  - 修复虚拟机活动检测中的错误，该错误导致 Docker Desktop 无法启动。修复 [docker/for-win#2404](https://github.com/docker/for-win/issues/2404)
  - 修复 Windows 服务未运行时的检测错误，并建议重启服务。
  - 修复容器内部本地 DNS 解析失败的问题。修复 [docker/for-win#2301](https://github.com/docker/for-win/issues/2301)、[docker/for-win#2304](https://github.com/docker/for-win/issues/2304)
  - 修复恢复出厂默认设置后 Kubernetes 状态显示问题
  - 修复某些情况下 `host.docker.internal` 无法解析的错误。修复 [docker/for-win#2402](https://github.com/docker/for-win/issues/2402)
  - 使用 1MB vhdx 块大小代替默认的 32MB。参见 [docker/for-win#244](https://github.com/docker/for-win/issues/244)。另见 [Microsoft 在 Hyper-V 上运行 Linux 的最佳实践](https://docs.microsoft.com/en-us/windows-server/virtualization/hyper-v/best-practices-for-running-linux-on-hyper-v)
  - 修复 Windows 服务未启动的特定情况下的诊断问题。
  - 更改 samba 默认文件权限以避免权限过于开放的问题。修复 [docker/for-win#2170](https://github.com/docker/for-win/issues/2170)
  - 在 RS5 insider 上，修复了缺少"容器"功能的错误检测，该检测要求您安装该功能然后重启。

### Docker Community Edition 18.06.0-ce-win72 2018-07-26

* 新特性
  - 更新签名证书。安装程序可能会显示 Windows Defender 弹窗，直到更新的证书被加入白名单。点击"更多信息"查看应用程序由"Docker Inc"发布并运行它。

* 错误修复和小改进
  - 修复启动 Docker Desktop 时如果"Hyper-V"和"容器"Windows 功能尚未启用时自动启用功能的错误。

### Docker Community Edition 18.06.0-ce-win70 2018-07-25

* 升级
  - [Docker 18.06.0-ce](https://github.com/docker/docker-ce/releases/tag/v18.06.0-ce)
  - [Docker Machine 0.15.0](https://github.com/docker/machine/releases/tag/v0.15.0)
  - [Docker compose 1.22.0](https://github.com/docker/compose/releases/tag/1.22.0)
  - [LinuxKit v0.4](https://github.com/linuxkit/linuxkit/releases/tag/v0.4)
  - Linux 内核 4.9.93，启用 CEPH、DRBD、RBD、MPLS_ROUTING 和 MPLS_IPTUNNEL

* 新特性
  - Kubernetes 支持。您现在可以从 Docker for Windows 设置中的"Kubernetes"面板运行单节点 Kubernetes 集群，并使用 kubectl 命令以及 Docker 命令。参见 [Kubernetes 部分](/desktop/use-desktop/kubernetes)

* 错误修复和小改进
  - Docker Desktop 中的 AUFS 存储驱动已弃用，AUFS 支持将在下一个主要版本中删除。您可以在 Docker Desktop 18.06.x 中继续使用 AUFS，但在更新到下一个主要版本之前需要重置磁盘映像（在设置 > 重置菜单中）。您可以查看文档以[保存镜像](/reference/cli/docker/image/save#examples)和[备份卷](/engine/storage/volumes#back-up-restore-or-migrate-data-volumes)
  - 修复在某些情况下会导致虚拟机日志写入 RAM 而不是磁盘，以及虚拟机挂起的错误。
  - 修复与 docker 服务的命名管道连接的安全问题。
  - 修复 VPNKit 内存泄漏。修复 [docker/for-win#2087](https://github.com/docker/for-win/issues/2087)、[moby/vpnkit#371](https://github.com/moby/vpnkit/issues/371)
  - 修复在最新 1709 Windows 更新上使用 Windows 快速启动时的重启问题。修复 [docker/for-win#1741](https://github.com/docker/for-win/issues/1741)、[docker/for-win#1741](https://github.com/docker/for-win/issues/1741)
  - DNS 名称 `host.docker.internal` 可用于从 Windows 容器进行主机解析。修复 [docker/for-win#1976](https://github.com/docker/for-win/issues/1976)
  - 修复诊断窗口中的断开链接。
  - 为虚拟机内的 docker-ce 日志添加日志轮换。
  - 更改 smb 权限以避免在容器中使用不同用户操作文件时的问题。修复 [docker/for-win#2170](https://github.com/docker/for-win/issues/2170)

### Docker Community Edition 18.03.1-ce-win65 2018-04-30

* 升级
  - [Docker 18.03.1-ce](https://github.com/docker/docker-ce/releases/tag/v18.03.1-ce)
  - [Docker compose 1.21.1](https://github.com/docker/compose/releases/tag/1.21.1)
  - [Notary 0.6.1](https://github.com/docker/notary/releases/tag/v0.6.1)

* 错误修复和小改进
  - 修复当 HOME 环境变量已定义时的启动失败（通常从命令行启动）。修复 [docker/for-win#1880](https://github.com/docker/for-win/issues/1880)
  - 修复由于与其他程序不兼容（如 Razer Synapse 3）导致的启动失败。修复 [docker/for-win#1723](https://github.com/docker/for-win/issues/1723)

### Docker Community Edition 18.03.1-ce-win64 2018-04-26

* 升级
  - [Docker 18.03.1-ce](https://github.com/docker/docker-ce/releases/tag/v18.03.1-ce)
  - [Docker compose 1.21.0](https://github.com/docker/compose/releases/tag/1.21.0)
  - [Notary 0.6.1](https://github.com/docker/notary/releases/tag/v0.6.1)

* 错误修复和小改进
  - 修复当 HOME 环境变量已定义时的启动失败（通常从命令行启动）。修复 [docker/for-win#1880](https://github.com/docker/for-win/issues/1880)
  - 修复由于与其他程序不兼容（如 Razer Synapse 3）导致的启动失败。修复 [docker/for-win#1723](https://github.com/docker/for-win/issues/1723)

### Docker Community Edition 18.03.0-ce-win59 2018-03-26

* 升级
  - [Docker 18.03.0-ce](https://github.com/docker/docker-ce/releases/tag/v18.03.0-ce)
  - [Docker Machine 0.14.0](https://github.com/docker/machine/releases/tag/v0.14.0)
  - [Docker compose 1.20.1](https://github.com/docker/compose/releases/tag/1.20.1)
  - [Notary 0.6.0](https://github.com/docker/notary/releases/tag/v0.6.0)
  - Linux 内核 4.9.87
  - AUFS 20180312

* 新特性
  - 可以在设置中更改虚拟机磁盘大小。修复 [docker/for-win#105](https://github.com/docker/for-win/issues/105)
  - 可以在设置中更改虚拟机交换空间大小。
  - 新菜单项用于重启 Docker。
  - 支持 NFS 卷共享。参见 [docker/for-win#1700](https://github.com/docker/for-win/issues/1700)
  - 允许在安装期间激活 Windows 容器（避免在仅使用 Windows 容器时创建虚拟机磁盘和虚拟机启动）。参见 [docker/for-win#217](https://github.com/docker/for-win/issues/217)。
  - 实验性功能：LCOW 容器现在可以与 Windows 容器一起运行（在 Windows RS3 build 16299 及更高版本上）。在 Windows 容器模式下使用 `--platform=linux` 在 Windows 上运行 Linux 容器。请注意，LCOW 是实验性的；它需要守护进程 `experimental` 选项。

* 错误修复和小改进
  - 修复 Windows 10 build 16299 安装 KB4074588 后 Windows 容器端口转发问题。修复 [docker/for-win#1707](https://github.com/docker/for-win/issues/1707)、[docker/for-win#1737](https://github.com/docker/for-win/issues/1737)
  - 修复设置 TLS 相关选项时守护进程无法正常启动的问题。
  - 应使用 DNS 名称 `host.docker.internal` 从容器进行主机解析。旧别名（仍然有效）已弃用，推荐使用此名称。（参见 https://tools.ietf.org/html/draft-west-let-localhost-be-localhost-06）。
  - 修复使用"localhost"名称（例如 `host.docker.internal`）时的 HTTP/S 透明代理问题。修复 [docker/for-win#1130](https://github.com/docker/for-win/issues/1130)
  - 修复 Windows RS4 Insider 上的 Linuxkit 启动问题。修复 [docker/for-win#1458](https://github.com/docker/for-win/issues/1458)、[docker/for-win#1514](https://github.com/docker/for-win/issues/1514)、[docker/for-win#1640](https://github.com/docker/for-win/issues/1640)
  - 修复权限提升风险。(https://www.tenable.com/sc-report-templates/microsoft-windows-unquoted-service-path-vulnerability)
  - docker-users 组中的所有用户现在都可以使用 Docker。修复 [docker/for-win#1732](https://github.com/docker/for-win/issues/1732)
  - Docker For Windows 安装程序中不再建议迁移 Docker Toolbox 镜像（仍然可以手动迁移 Toolbox 镜像）。
  - 重置/卸载时更好地清理 Windows 容器和镜像。修复 [docker/for-win#1580](https://github.com/docker/for-win/issues/1580)、[docker/for-win#1544](https://github.com/docker/for-win/issues/1544)、[docker/for-win#191](https://github.com/docker/for-win/issues/191)
  - 安装程序中桌面图标创建是可选的；升级时不重新创建桌面图标（在下次升级时生效）。修复 [docker/for-win#246](https://github.com/docker/for-win/issues/246)、[docker/for-win#925](https://github.com/docker/for-win/issues/925)、[docker/for-win#1551](https://github.com/docker/for-win/issues/1551)

### Docker Community Edition 17.12.0-ce-win47 2018-01-12

* 错误修复和小改进
  - 修复 linuxkit 端口转发器有时无法启动的问题。修复 [docker/for-win#1506](https://github.com/docker/for-win/issues/1506)
  - 修复连接到私有仓库时的证书管理问题。修复 [docker/for-win#1512](https://github.com/docker/for-win/issues/1512)
  - 修复使用 `-v //c/...` 挂载驱动器时的挂载兼容性，现在在 linuxkit 虚拟机中挂载到 /host_mnt/c。修复 [docker/for-win#1509](https://github.com/docker/for-win/issues/1509)、[docker/for-win#1516](https://github.com/docker/for-win/issues/1516)、[docker/for-win#1497](https://github.com/docker/for-win/issues/1497)
  - 修复显示 edge 的图标问题。修复 [docker/for-win#1508](https://github.com/docker/for-win/issues/1508)

### Docker Community Edition 17.12.0-ce-win46 2018-01-09

* 升级
  - [Docker 17.12.0-ce](https://github.com/docker/docker-ce/releases/tag/v17.12.0-ce)
  - [Docker compose 1.18.0](https://github.com/docker/compose/releases/tag/1.18.0)
  - [Docker Machine 0.13.0](https://github.com/docker/machine/releases/tag/v0.13.0)
  - Linux 内核 4.9.60

* 新特性
  - 虚拟机完全使用 linuxkit 构建
  - 为 Windows 添加 localhost 端口转发器（感谢 @simonferquel）。在可用时使用 Microsoft localhost 端口转发器（insider build RS4）。

* 错误修复和小改进
  - 在关于框中显示各种组件版本。
  - 修复用户名包含空格时的 vpnkit 问题。参见 [docker/for-win#1429](https://github.com/docker/for-win/issues/1429)
  - 改进诊断以在虚拟机关闭前获取虚拟机日志。
  - 修复安装程序对不支持的 Windows `CoreCountrySpecific` 版本的检查。
  - 修复数据库无法启动时的一类启动失败。参见 [docker/for-win#498](https://github.com/docker/for-win/issues/498)
  - 更新变更日志中的链接现在在默认浏览器中打开，而不是 IE。（修复 [docker/for-win#1311](https://github.com/docker/for-win/issues/1311)）

## 2017 年稳定版本

### Docker Community Edition 17.09.1-ce-win42 2017-12-11

* 升级
  - [Docker 17.09.1-ce](https://github.com/docker/docker-ce/releases/tag/v17.09.1-ce)
  - [Docker compose 1.17.1](https://github.com/docker/compose/releases/tag/1.17.1)
  - [Docker Machine 0.13.0](https://github.com/docker/machine/releases/tag/v0.13.0)

* 错误修复和小改进
  - 修复 Windows 快速启动过程中的错误。修复 [for-win/#953](https://github.com/docker/for-win/issues/953)
  - 修复卸载程序问题（在某些特定情况下 dockerd 进程未正确终止）
  - 修复净推荐值 GUI 错误。修复 [for-win/#1277](https://github.com/docker/for-win/issues/1277)
  - 修复 `docker.for.win.localhost` 在代理设置中不工作的问题。修复 [for-win/#1130](https://github.com/docker/for-win/issues/1130)
  - 将虚拟机启动超时时间增加到 2 分钟。


### Docker Community Edition 17.09.0-ce-win33 2017-10-06

* 错误修复
  - 修复某些情况下 Docker For Windows 无法启动的问题：删除了 libgmp 的使用，该库有时会导致 vpnkit 进程死亡。

### Docker Community Edition 17.09.0-ce-win32 2017-10-02

* 升级
  - [Docker 17.09.0-ce](https://github.com/docker/docker-ce/releases/tag/v17.09.0-ce)
  - [Docker Compose 1.16.1](https://github.com/docker/compose/releases/tag/1.16.1)
  - [Docker Machine 0.12.2](https://github.com/docker/machine/releases/tag/v0.12.2)
  - [Docker Credential Helpers 0.6.0](https://github.com/docker/docker-credential-helpers/releases/tag/v0.6.0)
  - Linux 内核 4.9.49
  - AUFS 20170911

* 新特性
  - Windows Docker 守护进程现在作为服务启动，以更好地进行生命周期管理
  - 将 Linux 守护进程配置存储在 ~\.docker\daemon.json 而不是设置文件中
  - 将 Windows 守护进程配置存储在 C:\ProgramData\Docker\config\daemon.json 而不是设置文件中
  - VPNKit：添加对 ping 的支持！
  - VPNKit：添加 slirp/port-max-idle-timeout 以允许调整甚至禁用超时
  - VPNKit：桥接模式现在默认用于所有地方
  - 在更新窗口中添加 `跳过此版本` 按钮

* 安全修复
  - VPNKit：安全修复，降低 DNS 缓存投毒攻击的风险（由 Hannes Mehnert https://hannes.nqsb.io/ 报告）

* 错误修复和小改进
  - 内核：启用 TASK_XACCT 和 TASK_IO_ACCOUNTING
  - 更频繁地在虚拟机中轮换日志 (docker/for-win#244)
  - 重置为默认值会停止所有引擎并删除包括所有 daemon.json 文件在内的设置
  - 更好的后端服务检查（相关 https://github.com/docker/for-win/issues/953）
  - 修复自动更新复选框，无需重启应用程序
  - 修复禁用自动更新时的检查更新菜单
  - VPNKit：当 ICMP 权限被拒绝时不阻止启动。（修复 docker/for-win#1036、docker/for-win#1035、docker/for-win#1040）
  - VPNKit：更改协议以支持从服务器报告的错误消息
  - VPNKit：修复一个错误，如果相应的 TCP 连接空闲超过 5 分钟，会导致套接字泄漏（相关 [docker/for-mac#1374](https://github.com/docker/for-mac/issues/1374)）
  - VPNKit：改进有关 UNIX 域套接字连接的日志记录
  - VPNKit：自动修剪 int 或 bool 数据库键的空白
  - 启动时不要将凭据移动到凭据存储中

### Docker Community Edition 17.06.2-ce-win27 2017-09-06

* 升级
  - [Docker 17.06.2-ce](https://github.com/docker/docker-ce/releases/tag/v17.06.2-ce)
  - [Docker Machine 0.12.2](https://github.com/docker/machine/releases/tag/v0.12.2)

### Docker Community Edition 17.06.1-ce-rc1-win24 2017-08-24

**升级**

- [Docker 17.06.1-ce-rc1](https://github.com/docker/docker-ce/releases/tag/v17.06.1-ce-rc1)
- Linux 内核 4.9.36
- AUFS 20170703

**错误修复和小改进**

- 修复锁定的容器 id 文件（修复 [docker/for-win#818](https://github.com/docker/for-win/issues/818)）
- 避免在 PATH 环境变量中展开变量（修复 [docker/for-win#859](https://github.com/docker/for-win/issues/859)）

### Docker Community Edition 17.06.0-ce-win18 2017-06-28

**升级**

- [Docker 17.06.0-ce](https://github.com/docker/docker-ce/releases/tag/v17.06.0-ce)
- [Docker Credential Helpers 0.5.2](https://github.com/docker/docker-credential-helpers/releases/tag/v0.5.2)
- [Docker Machine 0.12.0](https://github.com/docker/machine/releases/tag/v0.12.0)
- [Docker compose 1.14.0](https://github.com/docker/compose/releases/tag/1.14.0)
- Linux 内核 4.9.31

**新特性**

- Windows Server 2016 支持
- Windows 10586 被标记为已弃用；稳定版本将不再支持它
- 与 Docker Cloud 集成，能够从本地命令行界面 (CLI) 控制远程 Swarm 并查看您的仓库
- Docker CLI 和 Docker Hub、Docker Cloud 之间的统一登录。
- 可以按需共享驱动器，第一次请求挂载时进行
- 为主机添加实验性 DNS 名称：docker.for.win.localhost
- 支持客户端（即"登录"）证书以验证仓库访问（修复 [docker/for-win#569](https://github.com/docker/for-win/issues/569)）
- 新的安装程序体验

**错误修复和小改进**

- 修复使用 Active Directory 登录的用户的组访问检查（修复 [docker/for-win#785](https://github.com/docker/for-win/issues/785)）
- 检查环境变量并在日志中添加一些警告，如果它们可能导致 docker 失败
- 许多以前在管理员模式下运行的进程现在在用户身份下运行
- Cloud federation 命令行现在在用户主目录中打开
- 现在使用更受限的安全描述符创建命名管道以提高安全性
- 安全修复：用户必须是特定组"docker-users"的成员才能运行 Docker for Windows
- 重置为默认值/卸载也会重置 Docker cli 设置并从 Docker Cloud 和仓库注销用户
- 检测到 bitlocker 策略阻止 Windows 容器工作
- 修复在 vmswitch 接口上明确禁用文件共享时的问题
- 修复虚拟机名称非常长时虚拟机无法启动的问题
- 修复未写入 Windows daemon.json 文件的错误（修复 [docker/for-win#670](https://github.com/docker/for-win/issues/670)）
- 向内核添加补丁以修复 VMBus 崩溃
- 命名管道客户端连接不应再在 `docker run` 时触发死锁，当 stdin 中有数据时
- 当 docker 客户端请求升级到原始流时，应正确处理缓冲数据

### Docker Community Edition 17.03.1-ce-win12  2017-05-12

**升级**

- CVE-2017-7308 的安全修复

### Docker Community Edition 17.03.0, 2017-03-02

**新特性**

- 重命名为 Docker Community Edition 社区版
- 与 Docker Cloud 集成：从本地 CLI 控制远程 Swarm 并查看您的仓库。此功能将逐步向所有用户推出

**升级**

- [Docker 17.03.0-ce](https://github.com/docker/docker/releases/tag/v17.03.0-ce)
- [Docker Compose 1.11.2](https://github.com/docker/compose/releases/tag/1.11.2)
- [Docker Machine 0.10.0](https://github.com/docker/machine/releases/tag/v0.10.0)
- Linux 内核 4.9.12

**错误修复和小改进**

- 按 ID 而不是名称匹配 Hyper-V 集成服务
- 服务停止时不消耗 100% CPU
- 上传时记录诊断 id
- 改进防火墙处理：停止列出规则，因为这可能需要很长时间
- 当所需引擎无法启动时不回滚到以前的引擎
- 不要在 Linux 虚拟机内使用端口 4222
- 修复 Set-VMFirmware 中的 ObjectNotFound 启动错误
- 配置防火墙时添加详细日志
- 添加指向实验性功能文档的链接
- 修复关于对话框中的版权信息
- VPNKit：修复包含指向标签指针的指针的 DNS 数据包的反序列化
- VPNKit：在来自缓存的 DNS 响应上设置递归可用位
- VPNKit：避免诊断捕获太多数据
- VPNKit：修复虚拟以太网链路上偶尔数据包丢失（截断）的来源
- 修复 TimeSync 协议版本的协商（通过内核更新）

### Docker for Windows 1.13.1, 2017-02-09

- [Docker 1.13.1](https://github.com/docker/docker/releases/tag/v1.13.1)
- [Docker Compose 1.11.1](https://github.com/docker/compose/releases/tag/1.11.1)
- Linux 内核 4.9.8

**错误修复和小改进**

- 添加指向实验性功能的链接
- 新的 1.13 可取消操作现在应该由 Docker for desktop 正确处理
- 各种拼写错误修复
- 修复 Hyper-V 虚拟机设置中的问题（应该修复 `ObjectNotFound` 错误）

### Docker for Windows 1.13.0, 2017-01-19
- [Docker 1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)
- [Docker Compose 1.10](https://github.com/docker/compose/releases/tag/1.10.0)
- [Docker Machine 0.9.0](https://github.com/docker/machine/releases/tag/v0.9.0)
- [Notary 0.4.3](https://github.com/docker/notary/releases/tag/v0.4.3)
- Linux 内核 4.9.4

**新特性**

- Windows 容器
- 改进的 Daemon.json 编辑 UI
- 包含镜像和非主机挂载卷的 VHDX 文件可以移动（使用 UI 中的"高级"选项卡）
- 使用 qemu 支持 arm、aarch64、ppc64le 架构
- 对磁盘的 TRIM 支持（缩小虚拟磁盘）
- 主机从睡眠模式唤醒后强制虚拟机时间同步
- 可以切换 Docker 实验模式

**错误修复和小改进**

- 改进的代理 UI
- 改进日志记录和诊断
- 关于框现在可以复制/粘贴
- 改进驱动器共享代码
- 优化启动过程
- Trend Micro Office Scan 使 API 代理认为没有共享驱动器
- 显示指向虚拟化文档的链接
- 始终在恢复出厂设置时删除磁盘
- VPNKit：改进的诊断
- VPNKit：转发的 UDP 数据报具有正确的源端口号
- VPNKit：如果一个请求失败，允许其他并发请求成功。例如，这允许即使 IPv6 损坏，IPv4 服务器也能工作。
- VPNKit：修复可能导致连接跟踪低估活动连接数的错误
- VPNKit：添加 DNS 响应的本地缓存

## 2016 年稳定版本

### Docker for Windows 1.12.5, 2016-12-20
- Docker 1.12.5
- Docker Compose 1.9.0

### 跳过 Docker for Windows 1.12.4

我们没有发布 1.12.4 稳定版本

### Docker for Windows 1.12.3, 2016-11-09

**新特性**

- 用户更改后恢复虚拟机配置

- 检测可能阻止文件共享的防火墙配置

- 发送更多 GUI 使用统计信息以帮助我们改进产品

- HyperV 磁盘的路径不再硬编码，使 Toolbox 导入可以使用非标准路径

- 验证是否启用了所有 HyperV 功能

- 将 Moby 控制台添加到日志中

- 保存当前引擎与其他设置

- 安装了 Notary 版本 0.4.2

- 重新设计了文件共享对话框和底层机制
  - 预填充用户名
  - 当用户/密码无效时更快更可靠的反馈
  - 更好地支持域用户
  - 文件共享因其他原因失败时在日志中显示错误消息

**升级**

- Docker 1.12.3
- Linux 内核 4.4.27
- Docker Machine 0.8.2
- Docker Compose 1.8.1
- aufs 20160912

**错误修复和小改进**

**常规**

- 将设置添加到诊断中

- 确保我们没有使用 GAC 中的旧版 Nlog 库

- 修复密码转义回归

- 支持向数据库写入大值，特别是受信任的 CA

- 保留 Powershell 堆栈跟踪

- 在每个日志文件顶部写入操作系统和应用程序版本

- 仅设置 DNS 服务器时不重新创建虚拟机

- 卸载程序现在会在无法正常停止服务时终止服务

- 改进的调试信息

**网络**

- VpnKit 现在会在停止时重启

- VpnKit：施加连接限制以避免耗尽文件描述符

- VpnKit：处理大于 2035 字节的 UDP 数据报

- VpnKit：减少 DNS 消耗的文件描述符数量

**文件共享**


- 更快地挂载/卸载共享驱动器

- 为挂载/卸载共享驱动器添加超时

**Hyper-V**

- 确保不使用无效的"DockerNat"交换机

**Moby**

- 增加 memlock 的默认 ulimit（修复 [https://github.com/docker/for-mac/issues/801](https://github.com/docker/for-mac/issues/801)）

### Docker for Windows 1.12.1, 2016-09-16

**新特性**

* 为了透明地支持受信任的仓库，Windows 主机上的所有受信任 CA（根或中间）都会自动复制到 Moby

* `重置凭据` 还会取消共享驱动器

* 日志现在每天轮换

* 支持多个 DNS 服务器

* 添加 `mfsymlinks` SMB 选项以支持绑定挂载文件夹上的符号链接

* 添加 `nobrl` SMB 选项以支持绑定挂载文件夹上的 `sqlite`

* 检测过时的 Kitematic 版本

**升级**

* Docker 1.12.1
* Docker machine 0.8.1
* Linux 内核 4.4.20
* aufs 20160905

**错误修复和小改进**

**常规**

* 上传诊断现在在设置中显示正确的状态消息

* 升级后 Docker 停止要求从 Toolbox 导入

* HyperV 激活后 Docker 现在可以立即从 Toolbox 导入

* 向诊断添加更多调试信息

* 当 Mixpanel 不可用时发送匿名统计信息不再挂起

* 支持发布说明中的换行符

* 改进 Docker 守护进程未响应时的错误消息

* 配置数据库现在存储在内存中

* 保留 PowerShell 错误的堆栈跟踪

* 在错误窗口中显示服务堆栈跟踪

**网络**

* 改进名称服务器发现
* VpnKit 支持搜索域
* VpnKit 现在使用 OCaml 4.03 而不是 4.02.3 编译

**文件共享**

* 将 `cifs` 版本设置为 3.02

* VnpKit：减少 UDP NAT 使用的套接字数量，降低 NAT 规则提前超时的概率

* `slirp`：减少 UDP NAT 使用的套接字数量，降低 NAT 规则提前超时的概率

* 修复主机文件系统共享的密码处理

**Hyper-V**

* 自动禁用阻止 Docker 启动或使用网络的遗留网络适配器

* 在 `恢复出厂默认设置` 时自动删除重复的 MobyLinuxVM

* 改进的 HyperV 检测和激活机制

**Moby**

* 修复 Moby 诊断和更新内核

* 使用默认 `sysfs` 设置，禁用透明大页面

* `Cgroup` 挂载以支持容器中的 `systemd`

**已知问题**

* Docker 自动禁用遗留的网络适配器。删除它们的唯一方法是使用 `devmgmt.msc` 手动删除。

### Docker for Windows 1.12.0, 2016-07-28
 
- 首个稳定版本

**组件**

* Docker 1.12.0
* Docker Machine 0.8.0
* Docker Compose 1.8.0
