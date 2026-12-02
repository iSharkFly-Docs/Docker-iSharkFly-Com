---
title: 配置上游代理
description: 将本地沙箱、守护进程和主机 CLI 流量路由通过上游代理，包括云连接、PAC 文件、SOCKS5 和您的操作系统系统代理。
---

# 配置上游代理

本页描述本地沙箱、本地守护进程和主机 CLI 与云沙箱连接的代理设置。这些设置不配置源自云沙箱内部的流量。有关云沙箱出口控制，请参阅[云网络策略](/ai/sandboxes/cloud/network-policy)。

> [!IMPORTANT]
> 上游代理支持是实验性的。本页描述的所有内容——代理 URL、PAC 文件、SOCKS5、使用 OS 系统代理、代理身份验证以及配置它们的设置——都可能会更改。在 [docker/sbx-releases](https://github.com/docker/sbx-releases) 仓库中分享反馈和错误报告。

上游代理是 Docker Sandboxes 在通往互联网的途中转发出站流量的企业或网络代理。这与网络策略是分开的，网络策略决定_哪些_目的地是允许的。上游代理决定_如何_让允许的流量到达它们。有关如何设置网络策略，请参阅[沙箱治理](/ai/governance/)。

Docker Sandboxes 发送两种出站流量，您可以独立代理它们：

- 沙箱流量——来自本地沙箱内部的网络访问。
- 守护进程和主机 CLI 流量——守护进程自己的访问，包括镜像拉取、遥测和功能标志，以及主机 CLI 请求，包括 `sbx login`、`sbx diagnose --upload`、云命令、`sbx move`、TUI 和云 SSH。

## 默认行为

默认情况下，两种流量都使用您操作系统的代理设置，包括在那里配置的任何 PAC URL。您不需要配置任何东西。在 macOS 和 Windows 上，`sbx` 在运行时跟踪 OS 代理设置，因此对网络、VPN 或 PAC 配置的更改无需重启即可获取。如果您的 OS 没有配置代理，流量直接发送。

## 手动设置代理

使用 [`sbx settings set`](/ai/sandboxes/configuration/settings#change-a-setting) 为一种或两种流量覆盖默认值：

```console
$ sbx settings set proxy http://proxy.corp:3128          # 两种流量
$ sbx settings set proxy.sandbox socks5://proxy.corp:1080 # 仅沙箱流量
$ sbx settings set proxy.daemon direct                    # 仅守护进程流量
```

代理值可以是以下任何一种：

| 值                                                                                  | 含义                                                                                          |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| _(未设置)_                                                                              | 回退到更广泛的范围，然后是环境变量，然后是 OS 系统代理（默认） |
| `http://host:port` 或 `https://host:port`                                              | HTTP 或 HTTPS 代理                                                                           |
| `socks5://host:port` 或 `socks5h://host:port`                                          | SOCKS5 代理                                                                           |
| `pac+http://host/proxy.pac`、`pac+https://host/proxy.pac` 或 `file:///path/proxy.pac` | PAC（代理自动配置）文件                                                                   |
| `system`                                                                               | 强制使用 OS 系统代理                                                             |
| `direct`                                                                               | 强制直接连接，不使用代理                                                          |

使用 `socks5://`，DNS 在连接交给代理之前在本地解析。使用 `socks5h://`，DNS 解析委托给代理。

### 从代理中排除目的地

排除列表镜像相同的范围。每个都接受以逗号分隔的主机、域后缀、IP 地址或 CIDR 范围列表，或 `*` 以完全绕过代理：

```console
$ sbx settings set no_proxy "*.internal.corp,10.0.0.0/8"    # 两种流量
$ sbx settings set no_proxy.sandbox "*.svc.cluster.local"   # 仅沙箱流量
$ sbx settings set no_proxy.daemon "registry.internal"      # 仅守护进程流量
```

## 环境变量

因为 `sbx` 从您的 shell 运行，它也遵守标准和遗留代理环境变量，所以现有设置无需迁移即可继续工作：

- `HTTP_PROXY`、`HTTPS_PROXY` 和 `NO_PROXY`（及其小写形式）——标准变量。当没有配置 `proxy` 或 `no_proxy` 设置时，它们适用于两种流量。
- `DOCKER_SANDBOXES_PROXY` 和 `DOCKER_SANDBOXES_NO_PROXY`——`proxy.sandbox` 和 `no_proxy.sandbox` 的环境形式。它们仅适用于沙箱流量，从不影响守护进程流量。

有关如何将环境变量更改应用于 CLI 和守护进程，请参阅[设置环境变量](/ai/sandboxes/configuration/settings#environment-variables)。

## 优先级

对于每种流量，第一个匹配获胜：

1. 范围特定值：
   - 沙箱流量的 `proxy.sandbox` 或 `DOCKER_SANDBOXES_PROXY`
   - 守护进程流量的 `proxy.daemon`
2. `proxy` 设置
3. shell 中的 `HTTP_PROXY` 或 `HTTPS_PROXY`
4. OS 系统代理（默认）
5. 直接

匹配的排除列表（`no_proxy.<scope>`，然后 `no_proxy`）适用于选定的代理，标准 `NO_PROXY` 变量仍然适用于环境路径。

例如，如果 `proxy` 指定共享代理而 `proxy.sandbox` 设置为 `direct`，沙箱流量直接连接而守护进程流量使用共享代理。如果没有配置代理设置，`HTTP_PROXY` 优先于 OS 系统代理。

## 更改何时生效

代理设置根据使用者在不同时间生效：

- 沙箱范围（`proxy.sandbox`、`no_proxy.sandbox` 以及 `proxy` 和 `no_proxy` 的沙箱端）在创建沙箱网络代理时解析。更改后创建的沙箱使用更新的设置。现有沙箱保留其选定的上游代理，直到 `sbx daemon restart` 重建其网络代理。仅重启沙箱是不够的。
- 守护进程范围（`proxy.daemon`、`no_proxy.daemon` 以及 `proxy` 和 `no_proxy` 的守护进程端）在守护进程启动时解析一次。对守护进程自己流量的更改需要 `sbx daemon restart`。
- 主机 CLI 客户端在每次调用时读取守护进程范围的设置。更改在下次调用时应用，无需守护进程重启。

`DOCKER_SANDBOXES_*` 环境变量是单独的情况。它们仅控制沙箱流量，如[环境变量](#环境变量)中所述，但 `sbx` 在守护进程启动时从守护进程的环境中读取它们，因此更改其中一个也需要守护进程重启。如果这些变量之一覆盖存储的设置，取消设置变量并重启守护进程以使存储的设置生效。

当使用 `system` 或 PAC 代理时，`sbx` 仍然实时跟踪 OS 级代理更改（如切换网络、连接 VPN 或更新的 PAC 内容）。

主机网络更改也可能使已建立的沙箱连接停滞。要调整或禁用关闭这些连接的超时，请参阅 [`egress.stalledConnectionTimeoutSeconds`](/ai/sandboxes/configuration/settings#egressstalledconnectiontimeoutseconds)。

## 云 SSH

云 SSH 使用配置的主机代理连接到 SSH 网关。某些代理拒绝到网关 SSH 端口的连接。如果您的网络允许直接 SSH 连接，请绕过云 SSH 的代理：

```console
$ sbx settings set proxy.sshDirect true
```

此设置完全跳过云 SSH 的代理，而不首先尝试它。其他主机 CLI 请求继续使用配置的代理。更改在下次 SSH 连接时应用，无需守护进程重启。将其设置为 `false` 以再次使用代理。

## 身份验证

如果上游代理要求您进行身份验证，`sbx` 支持两种机制。

### 代理 URL 中的凭据

将凭据放在代理 URL 中：HTTP 或 HTTPS 代理使用 `http://user:pass@host:port`，SOCKS5 使用 `socks5://user:pass@host:port`。这适用于所有平台，涵盖使用 Basic 身份验证挑战的代理。

### Windows 集成身份验证

使用 `407` 挑战回答 `CONNECT` 并仅接受集成方案（NTLM 或 Kerberos/Negotiate）的代理可以改用您的 Windows 登录身份进行身份验证。这是选择加入的，默认关闭：

```console
$ sbx settings set proxy.integratedAuth true
```

该设置没有范围：它适用于沙箱和守护进程流量。如果代理提供多种方案，使用最强的，优先选择 Negotiate 而不是 NTLM。更改遵循与[其他代理设置相同的时间表](#更改何时生效)：在下次调用时用于支持的 CLI 客户端，在创建沙箱时，以及在 `sbx daemon restart` 后用于守护进程流量和现有沙箱代理。

您的身份保留在主机上。对上游代理的身份验证发生在沙箱边界的主机端，在网络策略已应用之后，因此没有凭据进入沙箱，沙箱可能到达哪些目的地也没有任何改变。

这依赖于 Windows SSPI，因此在 macOS 或 Linux 上没有效果。在这些平台上，代理 URL 中的凭据仍然是唯一选项。

## 相关页面

- [网络隔离](/ai/sandboxes/security/isolation)——流量如何离开沙箱及其通过的网络策略
- [故障排除：API 调用因证书错误失败](/ai/sandboxes/troubleshooting#api-calls-fail-with-a-certificate-error)——当代理检查 HTTPS 流量时安装内部根 CA
