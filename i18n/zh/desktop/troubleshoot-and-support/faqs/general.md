---
title: 桌面版通用常见问题
description: 所有平台的 Docker Desktop 常见问题解答
---

# 桌面版通用常见问题

### 我可以离线使用 Docker Desktop 吗？

是的，您可以离线使用 Docker Desktop。但是，您无法访问需要活动互联网连接的功能。此外，在离线或气隙环境中使用 Docker Desktop 时，任何需要登录的功能都将无法使用。

### 如何连接到远程 Docker Engine API？

要连接到远程 Engine API，您可能需要为 Docker 客户端和开发工具提供 Engine API 的位置。

Mac 和 Windows WSL 2 用户可以通过 Unix socket 连接到 Docker Engine：`unix:///var/run/docker.sock`。Linux 版 Docker Desktop 使用位于 `~/.docker/desktop/docker.sock` 的[每用户 socket](/desktop/troubleshoot-and-support/faqs/linuxfaqs#how-do-i-use-docker-sdks-with-docker-desktop-for-linux)，而不是系统范围的 `/var/run/docker.sock`。

如果您正在使用 [Apache Maven](https://maven.apache.org/) 等应用程序，它们期望设置 `DOCKER_HOST` 和 `DOCKER_CERT_PATH` 环境变量，请指定这些变量以通过 Unix socket 连接到 Docker 实例。

例如：

```console
$ export DOCKER_HOST=unix:///var/run/docker.sock
```

Windows 版 Docker Desktop 用户可以通过**命名管道**连接到 Docker Engine：`npipe:////./pipe/docker_engine`，或通过此 URL 的 **TCP socket**：`tcp://localhost:2375`。

有关详细信息，请参阅 [Docker Engine API](/reference/api/engine/)。

### 如何从容器连接到主机上的服务？

主机的 IP 地址会发生变化，或者如果您没有网络访问权限则根本没有 IP 地址。建议您连接到特殊的 DNS 名称 `host.docker.internal`，它会解析为主机使用的内部 IP 地址。

有关更多信息和示例，请参阅[如何从容器连接到主机上的服务](/desktop/features/networking/#connect-a-container-to-a-service-on-the-host)。

### 我可以将 USB 设备传递给容器吗？

Docker Desktop 不支持直接的 USB 设备透传。但是，您可以使用 USB over IP 将常见的 USB 设备连接到 Docker Desktop 虚拟机，然后转发到容器。有关更多详细信息，请参阅[在 Docker Desktop 中使用 USB/IP](/desktop/features/usbip)。

### 如何验证 Docker Desktop 是否正在使用代理服务器？

要验证，请查看 `httpproxy.log` 中记录的最新事件。在 macOS 上，该文件位于 `~/Library/Containers/com.docker.docker/Data/log/host`，在 Windows 上位于 `%LOCALAPPDATA%/Docker/log/host/`。

以下是您可以看到的几个示例：

- Docker Desktop 使用应用程序级设置（代理模式手动）进行代理：

   ```console
   host will use proxy: app settings http_proxy=http://172.211.16.3:3128 https_proxy=http://172.211.16.3:3128
   Linux will use proxy: app settings http_proxy=http://172.211.16.3:3128 https_proxy=http://172.211.16.3:3128
   ```

- Docker Desktop 使用系统级设置（代理模式系统）进行代理：

   ```console
   host will use proxy: static system http_proxy=http://172.211.16.3:3128 https_proxy=http://172.211.16.3:3128 no_proxy=
   Linux will use proxy: static system http_proxy=http://172.211.16.3:3128 https_proxy=http://172.211.16.3:3128 no_proxy=
   ```

- Docker Desktop 未配置为使用代理服务器：

   ```console
   host will use proxy: disabled
   Linux will use proxy: disabled
   ```

- Docker Desktop 配置为使用应用程序级设置（代理模式手动）并使用 PAC 文件：

   ```console
   using a proxy PAC file: http://127.0.0.1:8081/proxy.pac
   host will use proxy: app settings from PAC file http://127.0.0.1:8081/proxy.pac
   Linux will use proxy: app settings from PAC file http://127.0.0.1:8081/proxy.pac
   ```

- 使用配置的代理服务器进行连接请求：

   ```console
   CONNECT desktop.docker.com:443: host connecting via static system HTTPS proxy http://172.211.16.3:3128
   ```

### 为什么 Kubernetes 在企业代理后卡在"启动中"状态？

如果您的机器设置了 `HTTP_PROXY` 或 `HTTPS_PROXY` 环境变量，且 `NO_PROXY` 不包含 `kubernetes.docker.internal`，则对 Kubernetes API 服务器的请求将发送到代理而不是本地集群。Docker Desktop 的 `kubeconfig` 使用 `kubernetes.docker.internal` 作为服务器地址。代理无法访问它并返回错误，例如 `502 Bad Gateway` 或 `Forbidden`。IP 地址 `127.0.0.1` 永远不会被代理，这就是为什么直接连接到集群可以工作的原因。

您可能会看到以下症状：

- Docker Desktop 显示 **启动中 - 等待节点准备就绪**，并且永远不会完成。
- `kubectl get nodes` 失败并出现错误，例如 `Get "https://kubernetes.docker.internal:6443/...": Bad Gateway` 或 `Forbidden`。
- 集群正在运行。`docker ps` 显示控制平面容器处于运行状态。

要确认代理是原因，请在 PowerShell 中运行以下命令：

```powershell
Get-ChildItem Env: | Where-Object Name -match 'proxy'
curl.exe -vk https://kubernetes.docker.internal:6443/version
curl.exe -vk --noproxy "*" https://kubernetes.docker.internal:6443/version
```

如果代理是原因，第二个命令会返回 `502` 状态，第三个命令会返回 `200` 和 JSON 格式的 Kubernetes 版本。

要解决此问题，请将 `kubernetes.docker.internal` 添加到 `NO_PROXY`。以下命令为当前用户设置 `NO_PROXY`。它会替换现有值，因此请在列表中包含现有条目：

```powershell
[Environment]::SetEnvironmentVariable('NO_PROXY','localhost,127.0.0.1,.example.com,kubernetes.docker.internal,.docker.internal','User')
```

### 如何在没有管理员权限的情况下运行 Docker Desktop？

Docker Desktop 仅在安装时需要管理员权限。安装后，运行时不需要管理员权限。但是，为了让非管理员用户运行 Docker Desktop，必须使用特定的安装程序标志进行安装，并满足某些先决条件，这些条件因平台而异。

<Tabs :tabs="[{label:'Mac',value:'Mac'},{label:'Windows',value:'Windows'}]">

<TabItem value="Mac">

要在 Mac 上运行 Docker Desktop 而无需管理员权限，请通过命令行安装并传递 `--user=<userid>` 安装程序标志：

```console
$ /Applications/Docker.app/Contents/MacOS/install --user=<userid>
```

然后，您可以使用指定的用户 ID 登录到您的机器，并启动 Docker Desktop。

> [!NOTE]
> 
> 在启动 Docker Desktop 之前，如果 `~/Library/Group Containers/group.com.docker/` 目录中已存在 `settings-store.json` 文件，您将看到**完成 Docker Desktop 设置**窗口，当您选择**完成**时会提示需要管理员权限。为避免这种情况，请确保在启动应用程序之前删除任何先前安装留下的 `settings-store.json` 文件。

</TabItem>

<TabItem value="Windows">

> [!NOTE]
>
> 如果您使用的是 WSL 2 后端，请首先确保满足 WSL 2 的[最低要求版本](/desktop/features/wsl/best-practices)。否则，请先更新 WSL 2。

要在 Windows 上运行 Docker Desktop 而无需管理员权限，请通过命令行安装并传递 `--always-run-service` 安装程序标志。

```console
$ "Docker Desktop Installer.exe" install --always-run-service
```

</TabItem>

</Tabs>
