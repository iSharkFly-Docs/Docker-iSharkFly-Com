---
title: Docker Desktop 上的网络
description: 了解 Docker Desktop 如何处理网络、防火墙、文件访问、代理和端点可见性。
---

# Docker Desktop 上的网络

本页面解释了 Docker Desktop 如何在容器、VM 和主机之间路由网络流量和文件 I/O,以及防火墙和端点保护工具如何看到这种行为。

## 概述

Docker Desktop 在轻量级 Linux 虚拟机(VM)中运行 Docker Engine。根据您的系统配置和操作系统,Docker Desktop 使用不同的后端组件在 Docker VM 和主机之间路由网络和文件操作。

### 后端组件和职责

后端充当:

- 网络代理:在主机和 Linux VM 之间转换流量。
  - 在 Windows 和 Mac 上,由 `com.docker.backend` 进程处理。
  - 在 Linux 上,`qemu` 进程执行此功能。
- 文件服务器:处理从容器到主机文件系统的文件访问。
  - 使用 gRPC FUSE 时,后端执行文件共享。
  - 使用 `virtiofs` 或 `krun` 时,文件访问由这些各自的守护进程处理,而不是后端进程。
- 控制平面:管理 Docker API 调用、端口转发和代理配置。

下表更详细地总结了典型设置:

| 平台        | 设置                                 | 网络处理方式    | 文件共享处理方式                | 注意事项                                                      |
| --------------- | ------------------------------------- | ------------------------ | -------------------------------------- | ---------------------------------------------------------- |
| Windows         | Hyper-V                               | `com.docker.backend.exe` | `com.docker.backend.exe`               | 最简单的设置,对 EDR/防火墙工具完全可见  |
| Windows (WSL 2) | WSL 2                                 | `com.docker.backend.exe` | WSL 2 内核(从主机不可见) | 仅在需要 WSL 2 集成时推荐          |
| Mac             | Virtualization framework + gRPC FUSE  | `com.docker.backend`     | `com.docker.backend`                   | 推荐用于性能和可见性                 |
| Mac             | Virtualization framework + `virtiofs` | `com.docker.backend`     | Apple 的 Virtualization framework       | 更高性能但从主机无法看到文件访问 |
| Mac             | DockerVMM + `virtiofs`                | `com.docker.backend`     | `krun`                                 |                                         |
| Linux           | 原生 Linux VM                       | `qemu`                   | `virtiofsd`                            | Linux 上没有 `com.docker.backend` 进程                   |

## 容器如何连接到互联网

Docker Desktop 中的每个 Linux 容器都在由 Docker 管理的小型虚拟网络内运行,每个容器都连接到 Docker 管理的网络并接收自己的内部 IP 地址。您可以使用 `docker network ls`、`docker network create` 和 `docker network inspect` 查看和管理这些网络。它们由 [`daemon.json`](/engine/daemon/) 管理。

当容器发起网络请求时,例如使用 `apt-get update` 或 `docker pull`:

- 容器的 `eth0` 接口连接到 VM 内的虚拟网桥(`docker0`)。
- 来自容器的出站流量通过使用虚拟适配器(通常具有内部 IP,例如 `192.168.65.3`)的网络地址转换(NAT)发送。您可以使用 [Docker Desktop 设置](/desktop/settings-and-maintenance/settings#network)查看或更改此设置。
- 流量通过共享内存通道传输到主机系统,而不是通过传统的虚拟网络接口。这种方法确保可靠的通信,并避免与主机级网络适配器或防火墙配置发生冲突。
- 在主机上,Docker Desktop 的后端进程接收流量并使用与其他应用程序相同的网络 API 创建标准 TCP/IP 连接。

所有出站容器网络流量都源自 `com.docker.backend` 进程。防火墙、VPN 和安全工具(如 CrowdStrike)会看到来自此进程的流量 - 而不是来自 VM 或未知来源,因此防火墙和端点安全软件可以直接对 `com.docker.backend` 应用规则。

## 暴露的端口如何工作

当您使用 `-p` 或 `--publish` 标志发布容器端口时,Docker Desktop 使该容器端口可从主机系统或本地网络访问。

例如,使用 `docker run -p 80:80 nginx`:

- Docker Desktop 的后端进程在指定的主机端口上侦听,在本例中为端口 `80`。
- 当应用程序(例如 Web 浏览器)连接到该端口时,Docker Desktop 通过共享内存通道将连接转发到运行容器的 Linux VM 中。
- 在 VM 内部,连接被路由到容器的内部 IP 地址和端口,例如 `172.17.0.2:80`。
- 容器通过相同的路径响应,因此您可以像访问任何其他本地服务一样从主机访问它。

默认情况下,`docker run -p` 在所有网络接口(`0.0.0.0`)上侦听,但您可以将其限制为特定地址,例如 `127.0.0.1`(`localhost`)或特定网络适配器。可以在 [Docker Desktop 的网络设置](/desktop/settings-and-maintenance/settings#network)中修改此行为以默认绑定到 `localhost`。

主机防火墙可以通过过滤 `com.docker.backend` 来允许或拒绝入站连接。

## 在 Docker Desktop 中使用代理

Docker Desktop 可以使用系统的默认代理设置或您使用 [Docker Desktop 的代理设置](/desktop/settings-and-maintenance/settings#proxies)配置的自定义设置。

Docker Desktop 通过两个独立的代理路由流量。容器代理管理所有 `docker image pull` 操作,以及在启用隔离容器强制执行时运行的容器流量。Docker Desktop 代理管理主机级流量 - Desktop 应用程序、Docker CLI 和扩展 - 并且仅在未明确配置容器代理时才作为镜像拉取的后备。

请注意:

- 代理遵守系统或手动代理配置。
- 在 Windows 上,支持 Basic、NTLM 和 Kerberos 认证。
- 对于 Mac,本身不支持 NTLM/Kerberos。作为解决方法,在 `localhost` 上运行本地代理。
- 直接使用 Docker API 的 CLI 插件和其他工具必须使用 `HTTP_PROXY`、`HTTPS_PROXY` 和 `NO_PROXY` 环境变量单独配置。

## 防火墙和端点可见性

要限制 VM 或容器网络,对 `com.docker.backend.exe`(Windows)、`com.docker.backend`(Mac)或 `qemu`(Linux)应用规则,因为所有 VM 网络都通过这些进程传输。

使用 Windows Defender 防火墙或企业端点防火墙进行控制。这使得能够在主机级别进行流量检查和限制,而无需修改 Docker Engine。

CrowdStrike 和类似工具可以观察通过后端进程的所有流量和文件访问。

| 操作                                       | 对主机 EDR 可见? | 原因                                 |
| -------------------------------------------- | -------------------- | -------------------------------------- |
| 容器读取主机文件                   | 是                  | 访问由 `com.docker.backend` 处理 |
| 容器写入主机文件                  | 是                  | 相同进程执行写入        |
| 容器访问自己的文件系统层 | 否                   | 仅存在于 VM 内              |
