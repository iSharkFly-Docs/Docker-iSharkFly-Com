---
title: 旧版本发布说明
description: Docker Desktop for Mac 旧版本发布说明
outline:
  - 2
  - 2
---

# 旧版本发布说明

本页面包含 Docker Desktop for Mac 旧版本的发布说明。

## 2018 年稳定版本

### Docker Community Edition 18.06.1-ce-mac73 2018-08-29

* 升级
  - [Docker 18.06.1-ce](https://github.com/docker/docker-ce/releases/tag/v18.06.1-ce)

* 错误修复和小改进
  - 修复了容器内本地 DNS 解析失败的问题。

### Docker Community Edition 18.06.0-ce-mac70 2018-07-25

* 升级
  - [Docker 18.06.0-ce](https://github.com/docker/docker-ce/releases/tag/v18.06.0-ce)
  - [Docker Machine 0.15.0](https://github.com/docker/machine/releases/tag/v0.15.0)
  - [Docker compose 1.22.0](https://github.com/docker/compose/releases/tag/1.22.0)
  - [LinuxKit v0.5](https://github.com/linuxkit/linuxkit/releases/tag/v0.5)
  - Linux Kernel 4.9.93，启用了 CEPH、DRBD、RBD、MPLS_ROUTING 和 MPLS_IPTUNNEL

* 新功能
  - Kubernetes 支持。您现在可以从 Docker For Mac 首选项的"Kubernetes"面板运行单节点 Kubernetes 集群，并可以同时使用 kubectl 命令和 docker 命令。请参阅 [Kubernetes 章节](/desktop/use-desktop/kubernetes)
  - 添加了一个实验性的 SOCKS 服务器，以允许访问容器网络，请参阅 [docker/for-mac#2670](https://github.com/docker/for-mac/issues/2670#issuecomment-372365274)。另请参阅 [docker/for-mac#2721](https://github.com/docker/for-mac/issues/2721)
  - 对于运行 macOS 10.13.4 及更高版本的用户，重新启用 raw 作为默认磁盘格式。请注意，此更改仅在"恢复出厂设置"或"删除所有数据"（从 Whale 菜单 -> 首选项 -> 重置）后生效。相关问题 [docker/for-mac#2625](https://github.com/docker/for-mac/issues/2625)

* 错误修复和小改进
  - AUFS 存储驱动程序在 Docker Desktop 中已弃用，AUFS 支持将在下一个主要版本中删除。您可以在 Docker Desktop 18.06.x 中继续使用 AUFS，但在更新到下一个主要版本之前，您需要重置磁盘映像（在首选项 > 重置菜单中）。您可以查看文档以[保存镜像](/reference/cli/docker/image/save#examples)和[备份卷](/engine/storage/volumes#back-up-restore-or-migrate-data-volumes)
  - OS X El Captain 10.11 在 Docker Desktop 中已弃用。在 Docker Desktop 18.06.x 之后，您将无法安装更新。我们建议升级到最新版本的 macOS。
  - 修复了在某些情况下会导致 VM 日志被写入 RAM 而不是磁盘，以及 VM 挂起的错误。请参阅 [docker/for-mac#2984](https://github.com/docker/for-mac/issues/2984)
  - 修复了由 haproxy TCP 健康检查触发的网络连接泄漏 [docker/for-mac#1132](https://github.com/docker/for-mac/issues/1132)
  - 当 vmnetd 被禁用时，提供更好的重置消息。请参阅 [docker/for-mac#3035](https://github.com/docker/for-mac/issues/3035)
  - 修复了 VPNKit 内存泄漏。修复了 [moby/vpnkit#371](https://github.com/moby/vpnkit/issues/371)
  - 虚拟机默认磁盘路径现在相对于 $HOME 存储。修复了 [docker/for-mac#2928](https://github.com/docker/for-mac/issues/2928)、[docker/for-mac#1209](https://github.com/docker/for-mac/issues/1209)
  - 使用 Simple NTP 来最小化 VM 和主机之间的时钟漂移。修复了 [docker/for-mac#2076](https://github.com/docker/for-mac/issues/2076)
  - 修复了在调用文件的 stat 和关闭引用该文件的文件描述符之间的竞争条件，该竞争条件可能导致 stat 失败并返回 EBADF（通常显示为"文件未找到"）。修复了 [docker/for-mac#2870](https://github.com/docker/for-mac/issues/2870)
  - 不允许在 macOS Yosemite 10.10 上安装 Docker for Mac，自 Docker for Mac 17.09.0 起不再支持此版本。
  - 修复了重置对话框窗口中的按钮顺序。修复了 [docker/for-mac#2827](https://github.com/docker/for-mac/issues/2827)
  - 修复了从 17.12 之前的版本直接升级时 Docker for Mac 在升级完成后无法重启的问题。修复了 [docker/for-mac#2739](https://github.com/docker/for-mac/issues/2739)
  - 为虚拟机内的 docker-ce 日志添加了日志轮转。

### Docker Community Edition 18.03.1-ce-mac65 2018-04-30

* 升级
  - [Docker 18.03.1-ce](https://github.com/docker/docker-ce/releases/tag/v18.03.1-ce)
  - [Docker compose 1.21.1](https://github.com/docker/compose/releases/tag/1.21.1)
  - [Notary 0.6.1](https://github.com/docker/notary/releases/tag/v0.6.1)

* 错误修复和小改进
  - 修复了由于套接字文件路径太长（通常是 HOME 文件夹路径太长）导致 Docker for Mac 无法启动的问题。修复了 [docker/for-mac#2727](https://github.com/docker/for-mac/issues/2727)、[docker/for-mac#2731](https://github.com/docker/for-mac/issues/2731)。

### Docker Community Edition 18.03.1-ce-mac64 2018-04-26

* 升级
  - [Docker 18.03.1-ce](https://github.com/docker/docker-ce/releases/tag/v18.03.1-ce)
  - [Docker compose 1.21.0](https://github.com/docker/compose/releases/tag/1.21.0)
  - [Notary 0.6.1](https://github.com/docker/notary/releases/tag/v0.6.1)

* 错误修复和小改进
  - 修复了由于套接字文件路径太长（通常是 HOME 文件夹路径太长）导致 Docker for Mac 无法启动的问题。修复了 [docker/for-mac#2727](https://github.com/docker/for-mac/issues/2727)、[docker/for-mac#2731](https://github.com/docker/for-mac/issues/2731)。

### Docker Community Edition 18.03.0-ce-mac60 2018-03-30

* 错误修复和小改进
  - 修复了从 17.09 版本直接升级时 Docker for Mac 在升级完成后无法重启的问题。修复了 [docker/for-mac#2739](https://github.com/docker/for-mac/issues/2739)

### Docker Community Edition 18.03.0-ce-mac59 2018-03-26

* 升级
  - [Docker 18.03.0-ce](https://github.com/docker/docker-ce/releases/tag/v18.03.0-ce)
  - [Docker Machine 0.14.0](https://github.com/docker/machine/releases/tag/v0.14.0)
  - [Docker compose 1.20.1](https://github.com/docker/compose/releases/tag/1.20.1)
  - [Notary 0.6.0](https://github.com/docker/notary/releases/tag/v0.6.0)
  - Linux Kernel 4.9.87
  - AUFS 20180312

* 新功能
  - 可以在设置中更改 VM 交换空间大小。请参阅 [docker/for-mac#2566](https://github.com/docker/for-mac/issues/2566)、[docker/for-mac#2389](https://github.com/docker/for-mac/issues/2389)
  - 新菜单项用于重启 Docker。
  - 支持 NFS 卷共享。
  - 保存磁盘映像的目录已重命名（从 `~/Library/Containers/com.docker.docker/Data/com.docker.driver.amd64-linux` 重命名为 ~/Library/Containers/com.docker.docker/Data/vms/0`）。

* 错误修复和小改进
  - 修复了设置 TLS 相关选项时守护进程无法正常启动的问题。修复了 [docker/for-mac#2663](https://github.com/docker/for-mac/issues/2663)
  - DNS 名称 `host.docker.internal` 应用于从容器进行主机解析。旧别名（仍然有效）已弃用，建议使用此名称。（请参阅 https://tools.ietf.org/html/draft-west-let-localhost-be-localhost-06）。
  - 修复了使用"localhost"名称（例如 `host.docker.internal`）时 HTTP/S 透明代理的问题。
  - 修复了在某些情况下首选项守护进程面板中错误添加的空注册表。修复了 [docker/for-mac#2537](https://github.com/docker/for-mac/issues/2537)
  - 检测到不兼容的硬件时显示更清晰的错误消息。
  - 修复了某些情况下在出现错误后选择"重置"无法正确重置的问题。
  - 修复了不正确的 NTP 配置。修复了 [docker/for-mac#2529](https://github.com/docker/for-mac/issues/2529)
  - Docker For Mac 安装程序中不再提示迁移 Docker Toolbox 镜像（仍可手动迁移 Toolbox 镜像）。

### Docker Community Edition 17.12.0-ce-mac55 2018-02-27

* 错误修复和小改进
  - 对于运行 macOS 10.13（High Sierra）的用户，将默认磁盘格式恢复为 qcow2。有确认的报告显示，在 APFS 上使用稀疏文件的 raw 格式会导致文件损坏。请注意，此更改仅在恢复出厂设置后生效（从 Whale 菜单 -> 首选项 -> 重置）。相关问题 [docker/for-mac#2625](https://github.com/docker/for-mac/issues/2625)
  - 修复了 docker.for.mac.http.internal 的 VPNKit 代理。

### Docker Community Edition 17.12.0-ce-mac49 2018-01-19

* 错误修复和小改进
  - 修复了在某些情况下调整大小/创建 Docker.raw 磁盘映像时的错误。修复了 [docker/for-mac#2383](https://github.com/docker/for-mac/issues/2383)、[docker/for-mac#2447](https://github.com/docker/for-mac/issues/2447)、[docker/for-mac#2453], (https://github.com/docker/for-mac/issues/2453)、[docker/for-mac#2420](https://github.com/docker/for-mac/issues/2420)
  - 修复了额外分配的磁盘空间在容器中不可用的问题。修复了 [docker/for-mac#2449](https://github.com/docker/for-mac/issues/2449)
  - Vpnkit 端口最大空闲时间默认值恢复为 300 秒。修复了 [docker/for-mac#2442](https://github.com/docker/for-mac/issues/2442)
  - 修复了使用带身份验证的 HTTP 代理的问题。修复了 [docker/for-mac#2386](https://github.com/docker/for-mac/issues/2386)
  - 允许将 HTTP 代理排除项写为 .docker.com 以及 *.docker.com
  - 允许将单个 IP 地址添加到 HTTP 代理排除项。
  - 避免在上游 DNS 服务器缓慢或缺失时查询 docker.for.mac.* 时遇到 DNS 超时。

### Docker Community Edition 17.12.0-ce-mac47 2018-01-12

* 错误修复和小改进
  - 修复了 `docker push` 到不安全注册表的问题。修复了 [docker/for-mac#2392](https://github.com/docker/for-mac/issues/2392)
  - 分离用于代理 HTTP 和 HTTPS 内容的内部端口。

### Docker Community Edition 17.12.0-ce-mac46 2018-01-09

* 升级
  - [Docker 17.12.0-ce](https://github.com/docker/docker-ce/releases/tag/v17.12.0-ce)
  - [Docker compose 1.18.0](https://github.com/docker/compose/releases/tag/1.18.0)
  - [Docker Machine 0.13.0](https://github.com/docker/machine/releases/tag/v0.13.0)
  - Linux Kernel 4.9.60

* 新功能
  - 完全使用 Linuxkit 构建的 VM
  - 可以在磁盘首选项中更改 VM 磁盘大小。（请参阅 [docker/for-mac#1037](https://github.com/docker/for-mac/issues/1037)）
  - 对于在 High Sierra 上的 SSD 上运行 APFS 的系统，默认使用 `raw` 格式的 VM 磁盘。这提高了磁盘吞吐量（在 2015 年 MacBook Pro 上的 `dd` 测试中从 320MiB/秒提高到 600MiB/秒）和磁盘空间处理能力。
    现有磁盘保留为 qcow 格式，如果要切换到 raw 格式，您需要"删除所有数据"或"恢复出厂设置"。
  - DNS 名称 `docker.for.mac.host.internal` 应该用于从容器进行主机解析，而不是 `docker.for.mac.localhost`（仍然有效），因为有一个 RFC 禁止使用 localhost 的子域。请参阅 https://tools.ietf.org/html/draft-west-let-localhost-be-localhost-06。

* 错误修复和小改进
  - 在关于框中显示各个组件版本。
  - 避免更改主机代理设置时 VM 重启。
  - 不要通过外部代理转发容器之间的 HTTP 流量来破坏它。（请参阅 [docker/for-mac#981](https://github.com/docker/for-mac/issues/981)）
  - 文件共享设置现在存储在 settings.json 中。
  - 守护进程重启按钮已移至设置/重置选项卡。
  - 在 VM 崩溃的情况下，更好的 VM 状态处理和错误消息。
  - 修复了登录到具有证书问题的私有仓库的问题。（请参阅 [docker/for-mac#2201](https://github.com/docker/for-mac/issues/2201)）

## 2017 年稳定版本

### Docker Community Edition 17.09.1-ce-mac42 2017-12-11

* 升级
  - [Docker 17.09.1-ce](https://github.com/docker/docker-ce/releases/tag/v17.09.1-ce)
  - [Docker compose 1.17.1](https://github.com/docker/compose/releases/tag/1.17.1)
  - [Docker Machine 0.13.0](https://github.com/docker/machine/releases/tag/v0.13.0)

* 错误修复和小改进
  - 修复了在某些情况下不允许移动 qcow 磁盘的错误。

### Docker Community Edition 17.09.0-ce-mac35 2017-10-06

* 错误修复
  - 修复了在某些情况下 Docker For Mac 无法启动的问题：删除了 libgmp 的使用，该库有时会导致 vpnkit 进程死亡。

### Docker Community Edition 17.09.0-ce-mac33 2017-10-03
  - 当已存在 Docker For Mac 数据时，不显示 Toolbox 迁移助手。

### Docker Community Edition 17.09.0-ce-mac32 2017-10-02

* 升级
  - [Docker 17.09.0-ce](https://github.com/docker/docker-ce/releases/tag/v17.09.0-ce)
  - [Docker Compose 1.16.1](https://github.com/docker/compose/releases/tag/1.16.1)
  - [Docker Machine 0.12.2](https://github.com/docker/machine/releases/tag/v0.12.2)
  - [Docker Credential Helpers 0.6.0](https://github.com/docker/docker-credential-helpers/releases/tag/v0.6.0)
  - Linux Kernel 4.9.49
  - AUFS 20170911
  - DataKit 更新（修复 High Sierra 上的不稳定性）

* 新功能
  - 添加守护进程选项验证
  - VPNKit：添加了对 ping 的支持！
  - VPNKit：添加了 slirp/port-max-idle-timeout，允许调整甚至禁用超时
  - VPNKit：桥接模式现在在所有地方都是默认的
  - 使用 macOS 系统代理（如果定义）的透明代理直接
  - GUI 设置现在存储在 ~/Library/Group\ Containers/group.com.docker/settings.json 中。daemon.json 现在是 ~/.docker/ 中的一个文件
  - 您现在可以更改 Hyperkit 使用的默认 IP 地址，如果它与您的网络冲突

* 错误修复和小改进
  - 修复了 High Sierra 上的不稳定性（docker/for-mac#2069、docker/for-mac#2062、docker/for-mac#2052、docker/for-mac#2029、docker/for-mac#2024）
  - 修复了密码编码/解码问题（docker/for-mac#2008、docker/for-mac#2016、docker/for-mac#1919、docker/for-mac#712、docker/for-mac#1220）。
  - 内核：启用 TASK_XACCT 和 TASK_IO_ACCOUNTING（docker/for-mac#1608）
  - 更频繁地在 VM 中轮换日志
  - VPNKit：更改协议以支持从服务器报告的错误消息
  - VPNKit：修复了如果相应的 TCP 连接空闲超过 5 分钟会导致套接字泄漏的错误
    （与 [docker/for-mac#1374](https://github.com/docker/for-mac/issues/1374) 相关）
  - VPNKit：改进了有关 Unix 域套接字连接的日志记录
  - VPNKit：自动修剪 int 或 bool 数据库键的空格
  - 诊断可以取消并改进了帮助信息。修复了 docker/for-mac#1134、docker/for-mac#1474
  - 支持 docker-cloud 存储库和组织的分页。修复了 docker/for-mac#1538

### Docker Community Edition 17.06.2-ce-mac27 2017-09-06

**升级**

  - [Docker 17.06.2-ce](https://github.com/docker/docker-ce/releases/tag/v17.06.2-ce)
  - [Docker Machine 0.12.2](https://github.com/docker/machine/releases/tag/v0.12.2)

### Docker Community Edition 17.06.1-ce-mac24, 2017-08-21

**升级**

- [Docker 17.06.1-ce-rc1](https://github.com/docker/docker-ce/releases/tag/v17.06.1-ce-rc1)
- Linux Kernel 4.9.36
- AUFS 20170703

**错误修复和小改进**

- DNS 修复。修复了 [docker/for-mac#1763](https://github.com/docker/for-mac/issues/176)、[docker/for-mac#1811](https://github.com/docker/for-mac/issues/1811)、[docker/for-mac#1803](https://github.com/docker/for-mac/issues/1803)

- 避免不必要的 VM 重启（当更改代理排除项但未设置代理时）。修复了 [docker/for-mac#1809](https://github.com/docker/for-mac/issues/1809)、[docker/for-mac#1801](https://github.com/docker/for-mac/issues/1801)

### Docker Community Edition 17.06.0-ce-mac18, 2017-06-28s

**升级**

- [Docker 17.06.0-ce](https://github.com/docker/docker-ce/releases/tag/v17.06.0-ce)
- [Docker Credential Helpers 0.5.2](https://github.com/docker/docker-credential-helpers/releases/tag/v0.5.2)
- [Docker Machine 0.12.0](https://github.com/docker/machine/releases/tag/v0.12.0)
- [Docker compose 1.14.0](https://github.com/docker/compose/releases/tag/1.14.0)
- qcow-tool v0.10.0（改进 `compact` 的性能：mirage/ocaml-qcow#94）
- OSX Yosemite 10.10 被标记为已弃用
- Linux Kernel 4.9.31

**新功能**

- 与 Docker Cloud 集成：从本地 CLI 控制远程 Swarms 并查看您的存储库。
- GUI 选项，用于选择不使用凭证存储
- GUI 选项，用于在不丢失所有设置的情况下重置 Docker 数据（修复了 [docker/for-mac#1309](https://github.com/docker/for-mac/issues/1309)）
- 为主机添加一个实验性的 DNS 名称：`docker.for.mac.localhost`
- 支持用于验证注册表访问的客户端（即"登录"）证书（修复了 [docker/for-mac#1320](https://github.com/docker/for-mac/issues/1320)）
- OSXFS：支持 `cached` 挂载标志，以在不需要严格一致性时提高 macOS 挂载的性能

**错误修复和小改进**

- 在应用程序启动时重新同步 HTTP(S) 代理设置
- 正确解释系统代理设置为 `localhost`（请参阅 [docker/for-mac#1511](https://github.com/docker/for-mac/issues/1511)）
- Docker for Mac 捆绑的所有 Docker 二进制文件现在都已签名
- 在 whale 菜单中显示所有 Docker Cloud 组织和存储库（修复了 [docker/for-mac#1538](https://github.com/docker/for-mac/issues/1538)）
- OSXFS：改进了许多常见操作（如读取和写入）的延迟，大约提高了 25%
- 修复了选择文本表格视图并重新打开窗口时 GUI 崩溃的问题（修复了 [docker/for-mac#1477](https://github.com/docker/for-mac/issues/1477)）
- 重置为默认/卸载也会删除 `config.json` 和 `osxkeychain` 凭证
- 更详细的 VirtualBox 卸载要求（[docker/for-mac#1343](https://github.com/docker/for-mac/issues/1343)）
- 唤醒后请求时间同步以改进 [docker/for-mac#17](https://github.com/docker/for-mac/issues/17)
- VPNKit：改进了 DNS 超时处理（修复了 [docker/for-mac#202](https://github.com/docker/vpnkit/issues/202)）
- VPNKit：默认使用 DNSServiceRef API（仅对新安装或恢复出厂设置后启用）
- 在应用程序崩溃时添加一个恢复出厂设置按钮
- Toolbox 导入对话框现在默认为"跳过"
- 当 Docker 客户端请求升级到原始流时，应正确处理缓冲数据
- 从输出中删除了与实验性功能处理相关的错误消息
- 当用户主目录位于外部驱动器上时，`vmnetd` 不应崩溃
- 改进了设置数据库模式处理
- 磁盘修剪应按预期工作
- 诊断现在包含更多设置数据

### Docker Community Edition 17.03.1-ce-mac12, 2017-05-12s

**升级**

- CVE-2017-7308 的安全修复

### Docker Community Edition 17.03.1-ce-mac5, 2017-03-29s

**升级**

- [Docker Credential Helpers 0.4.2](https://github.com/docker/docker-credential-helpers/releases/tag/v0.4.2)


### Docker Community Edition 17.03.0-ce-mac1, 2017-03-02- 重命名为 Docker Community Edition

**新功能** 

- 与 Docker Cloud 集成：从本地 CLI 控制远程 Swarms 并查看您的存储库。此功能将逐步向所有用户推出
- Docker 现在会将您的 ID 安全地存储在 macOS 钥匙串中

**升级**

- [Docker 17.03.0-ce](https://github.com/docker/docker/releases/tag/v17.03.0-ce)
- [Docker Compose 1.11.2](https://github.com/docker/compose/releases/tag/1.11.2)
- [Docker Machine 0.10.0](https://github.com/docker/machine/releases/tag/v0.10.0)
- Linux kernel 4.9.12

**错误修复和小改进**

- 允许通过高级子面板中的链接重置错误的 daemon.json
- 移动磁盘映像时有更多选项
- 添加到实验性功能的链接
- 文件共享和守护进程表格空字段可编辑
- 在设置窗口中隐藏重启按钮
- 修复了当应用程序未聚焦时更新窗口隐藏的错误
- 不要在 Linux VM 内使用端口 4222
- 在启动参数中添加 page_poison=1
- 添加一个新的磁盘刷新选项
- DNS 转发器忽略来自故障服务器的响应（docker/for-mac#1025）
- DNS 转发器并行发送所有查询，按顺序处理结果
- DNS 转发器在一般搜索中包括带区域的服务器（docker/for-mac#997）
- 解析 /etc/hosts 中的别名（docker/for-mac#983）
- 可以通过主机上 /etc/resolver 目录中列出的服务器解析 DNS 请求
- 将 vCPU 限制为 64
- 修复了交换空间未挂载的问题
- 修复了 aufs xattr 删除问题（docker/docker#30245）
- osxfs：在读取非文件的扩展属性时捕获 EPERM
- VPNKit：修复了包含指向标签指针的指针的 DNS 数据包的解组
- VPNKit：在来自缓存的 DNS 响应上设置递归可用位
- VPNKit：避免诊断捕获太多数据
- VPNKit：修复了虚拟以太网链路上偶尔丢包（截断）的来源
- HyperKit：在转储状态时从 VMCS 转储客户机物理和线性地址
- HyperKit：内核使用 panic=1 参数启动

### Docker for Mac 1.13.1, 2017-02-09s

**升级**

- [Docker 1.13.1](https://github.com/docker/docker/releases/tag/v1.13.1)
- [Docker Compose 1.11.1](https://github.com/docker/compose/releases/tag/1.11.1)
- Linux kernel 4.9.8

**错误修复和小改进**

- 添加到实验性功能的链接
- 新的 1.13 可取消操作现在应该由 Docker for desktop 正确处理
- `daemon.json` 应该在 UI 中美观呈现
- 允许通过高级子面板中的链接重置错误的 `daemon.json`

### Docker for Mac 1.13.0, 2017-01-19s

**升级**

- [Docker 1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)
- [Docker Compose 1.10](https://github.com/docker/compose/releases/tag/1.10.0)
- [Docker Machine 0.9.0](https://github.com/docker/machine/releases/tag/v0.9.0)
- [Notary 0.4.3](https://github.com/docker/notary/releases/tag/v0.4.3)
- Linux kernel 4.9.4
- qcow-tool 0.7.2

**新功能**

- Linux 卷的存储位置现在可以移动
- 重启时回收磁盘大小
- 您现在可以编辑文件共享路径
- 内存可以以 256 MiB 为步长分配
- 代理现在可以完全禁用
- 支持使用 qemu 的 arm、aarch64、ppc64le 架构
- 用于 docker 守护进程高级配置的专用首选项面板（编辑 `daemon.json`）
- 可以切换 Docker 实验模式
- 更好地支持 Split DNS VPN 配置
- 使用更多 DNS 服务器，尊重顺序

**错误修复和小改进**

- Docker 重启时无法编辑设置
- 在关于框中支持复制/粘贴
- 每 24 小时自动更新轮询
- 内核使用 vsyscall=emulate 参数启动，Moby 中的 CONFIG_LEGACY_VSYSCALL 设置为 NONE
- 修复了在高写入负载下的 vsock 死锁
- 如果您选择退出分析，在发送错误报告之前会提示您批准
- 修复了搜索域可能被读取为 `DomainName` 的错误
- 用于 HTTP 代理设置的专用首选项面板
- 用于 CPU 和内存计算资源的专用首选项面板
- 隐私设置移至常规首选项面板
- 修复了关闭欢迎 whale 菜单时首选项面板消失的问题
- HyperKit：代码清理和小修复
- 改进了日志记录和诊断
- osxfs：切换到 libev/kqueue 以改进延迟
- VPNKit：改进了 DNS 处理
- VPNKit：改进了诊断
- VPNKit：转发的 UDP 数据报应该具有正确的源端口号
- VPNKit：添加 DNS 响应的本地缓存
- VPNKit：如果一个请求失败，允许其他并发请求成功。
  例如，这允许即使 IPv6 损坏，IPv4 服务器也能工作。
- VPNKit：修复了可能导致连接跟踪低估活动连接数的错误

## 2016 年稳定版本

### Docker for Mac 1.12.5, 2016-12-20s

**升级**

- Docker 1.12.5
- Docker Compose 1.9.0

### 跳过 Docker for Mac 1.12.4

我们没有发布 1.12.4 稳定版本

### Docker for Mac 1.12.3, 2016-11-09s

**升级**

- Docker 1.12.3
- Linux Kernel 4.4.27
- Notary 0.4.2
- Docker Machine 0.8.2
- Docker Compose 1.8.1
- Kernel vsock driver v7
- aufs 20160912

**错误修复和小改进**

**常规**

- 修复了设置更改期间 whale 动画不一致的问题

- 修复了某些窗口隐藏在另一个应用程序后面的问题

- 修复了在 VM 正确启动后 Docker 状态继续显示黄色/动画的问题

- 修复了 Docker for Mac 被错误报告为已更新的问题

- 现在在关于框中显示频道

- 崩溃报告现在通过 Bugsnag 而不是 HockeyApp 发送

- 修复了某些窗口未正确声明焦点的问题

- 在切换频道时添加了 UI，以防止用户丢失容器和设置

- 在 Toolbox 导入之前检查磁盘容量

- 在 `etc/ssl/certs/ca-certificates.crt` 中导入证书

- disk：为类似数据库的工作负载使"刷新"行为可配置。这解决了 1.12.1 中的性能回归问题。

**网络**

- 代理：修复了在容器重启时系统或自定义代理设置的应用

- DNS：减少主机上消耗的 UDP 套接字数量

- VPNkit：改进了连接限制代码，以避免主机上的套接字耗尽

- UDP：处理大于 2035 的数据报，最高达到配置的 macOS 内核限制

- UDP：使转发更加健壮；丢弃数据包并继续，而不是停止

**文件共享**

- osxfs：修复了对只读或模式 0 文件禁止 chown 的问题（修复了
  [docker/for-mac#117](https://github.com/docker/for-mac/issues/117)、
  [docker/for-mac#263](https://github.com/docker/for-mac/issues/263)、
  [docker/for-mac#633](https://github.com/docker/for-mac/issues/633)）

- osxfs：修复了导致某些读取永久运行的竞争条件

- osxfs：修复了同时卷挂载竞争条件，可能导致崩溃

**Moby**

- 增加 memlock 的默认 ulimit（修复了 [docker/for-mac#801](https://github.com/docker/for-mac/issues/801)）

### Docker for Mac 1.12.1, 2016-09-16

**新功能**

* 支持 macOS 10.12 Sierra

**升级**

* Docker 1.12.1
* Docker machine 0.8.1
* Linux kernel 4.4.20
* aufs 20160905

**错误修复和小改进**

**常规**

* 修复了 UI 与 com.docker.vmnetd 通信时的故障
  修复了 [docker/for-mac#90](https://github.com/docker/for-mac/issues/90)

* `docker-diagnose`：显示并记录诊断捕获的时间

* 不要在 `com.docker.vmnetd` 中计算容器文件夹
  修复了 [docker/for-mac#47](https://github.com/docker/for-mac/issues/47)

* 如果安装了 BlueStacks，则警告用户（可能导致内核崩溃）

* 自动更新间隔从 1 小时更改为 24 小时

* 包含 Zsh 补全

* UI 修复

**网络**

* VPNKit 支持搜索域

* slirp：支持最多 8 个外部 DNS 服务器

* slirp：减少 UDP NAT 使用的套接字数量，降低 NAT 规则提前超时的概率

* 来自 `/etc/hosts` 的条目现在应该可以从容器内解析

* 允许在除 `0.0.0.0` 和 `127.0.0.1` 之外的主机地址上绑定端口
  修复了 [docker/for-mac#68](https://github.com/docker/for-mac/issues/68) 中报告的问题

* 使用 Mac 系统配置数据库检测 DNS

**文件共享（osxfs）**

* 修复了线程泄漏

* 修复了与仍然打开的旧目录同名的新目录的故障

* 重命名事件现在会触发 DELETE 和/或 MODIFY `inotify` 事件
  （使用 TextEdit 保存现在可以工作了）

* 修复了导致 `inotify` 失败和崩溃的问题

* 修复了目录文件描述符泄漏

* 修复了套接字 `chowns`

**Moby**

* 使用默认 `sysfs` 设置，透明大页面已禁用

* `cgroup` 挂载以支持容器中的 `systemd`

* 将 Moby `fs.file-max` 增加到 524288

* 修复了 Moby 诊断和更新内核

**HyperKit**

* HyperKit 更新，包含 `dtrace` 支持和锁修复

### Docker for Mac 2016-08-11 1.12.0-afix 版本包含 osxfs 改进。

修复的问题可能
被视为容器中 apt-get 和 npm 的失败、错过的 inotify
事件或意外卸载。

**错误修复**

* osxfs：修复了导致访问重命名目录的子目录失败的问题（症状：npm 失败、apt-get 失败）

* osxfs：修复了导致某些 ATTRIB 和 CREATE inotify 事件无法传递以及其他 inotify 事件停止的问题

* osxfs：修复了当挂载目录的祖先目录被挂载时导致所有 inotify 事件停止的问题

* osxfs：修复了导致挂载在其他挂载下的卷自发卸载的问题


### Docker for Mac 1.12.0, 2016-07-28 稳定版本

**组件**

* Docker 1.12.0
* Docker Machine 0.8.0
* Docker Compose 1.8.0
