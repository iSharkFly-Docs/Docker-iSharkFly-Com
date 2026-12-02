---
title: 平台常见问题解答
description: 关于 Docker 平台安全、容器、网络和虚拟机的常见问题解答。
outline:
  - 2
  - 2
---

# 平台常见问题解答

## 一般问题

### 如何报告漏洞？

如果您在 Docker 中发现了安全漏洞，请负责任地向 security@docker.com 报告，以便 Docker 可以快速解决。

### Docker 在登录失败后会锁定用户吗？

Docker Hub 在 5 分钟内登录失败 10 次后会锁定用户。锁定持续时间为 5 分钟。此策略适用于 Docker Hub、Docker Desktop 和 Docker Scout 身份验证。

### 您是否支持使用 YubiKey 的物理多因素身份验证 (MFA)？

您可以通过使用身份提供商 (IdP) 的 SSO 配置物理多因素身份验证 (MFA)。请咨询您的 IdP 是否支持 YubiKey 等物理 MFA 设备。

### 会话如何管理？会过期吗？

Docker 使用令牌来管理用户会话，具有不同的过期期限：

- Docker Desktop：90 天后注销您，或 30 天不活动后注销
- Docker Hub 和 Docker Home：24 小时后注销您

Docker 还通过 SAML 属性支持您的 IdP 的默认会话超时。有关更多信息，请参阅 [SSO 属性](/security/authentication/single-sign-on/connect#sso-attributes)。

### Docker 如何区分员工用户和承包商用户？

组织使用已验证的域来区分用户类型。电子邮件域不是已验证域的团队成员在组织中显示为"访客"用户。

### 活动日志可用多长时间？

Docker 活动日志可用 90 天。您负责导出日志或设置驱动程序将日志发送到内部系统以进行更长时间的保留。

### 我可以导出包含用户角色和权限的用户列表吗？

可以，使用[导出成员](/accounts/organization/manage/members#export-members-csv-file)功能导出包含组织用户及其角色和团队信息的 CSV 文件。

### 在使用没有 SCIM 的 SSO 时，如何删除不属于我的 IdP 的用户？

如果未启用 SCIM，您必须手动从组织中删除用户。SCIM 可以自动删除用户，但仅适用于启用 SCIM 后添加的用户。在启用 SCIM 之前添加的用户必须手动删除。

有关更多信息，请参阅[管理组织成员](/accounts/organization/manage/members)。

### Scout 从容器镜像中收集哪些元数据？

有关 Docker Scout 存储的元数据信息，请参阅[数据处理](/scout/deep-dive/data-handling)。

### Marketplace 扩展如何进行安全审查？

扩展的安全审查尚未实施。扩展不属于 Docker 第三方风险管理计划的一部分。

### 我可以阻止用户将镜像推送到 Docker Hub 私有仓库吗？

不存在禁用私有仓库的直接设置。但是，[注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)允许管理员通过 Docker Home 控制开发人员可以通过 Docker Desktop 访问哪些注册表。

## Docker Desktop

### Docker Desktop 如何处理身份验证信息？

Docker Desktop 使用主机操作系统的安全密钥管理来存储身份验证令牌：

- macOS：[钥匙串](https://support.apple.com/guide/security/keychain-data-protection-secb0694df1a/web)
- Windows：[通过 Wincred 的安全和身份 API](https://learn.microsoft.com/en-us/windows/win32/api/wincred/)
- Linux：[Pass](https://www.passwordstore.org/)。

### 容器

#### 在 Docker Desktop 中容器如何与主机隔离？

Docker Desktop 在自定义 Linux 虚拟机内运行所有容器（本机 Windows 容器除外）。这在容器和主机之间增加了强隔离，即使容器以 root 身份运行也是如此。

重要注意事项包括：

- 容器可以访问通过 Docker Desktop 设置配置为文件共享的主机文件
- 容器默认情况下以 root 身份运行，但在 Docker Desktop VM 内具有有限的能力
- 特权容器（`--privileged`、`--pid=host`、`--cap-add`）在 VM 内以提升的权限运行，使它们能够访问 VM 内部和 Docker Engine

启用增强容器隔离后，每个容器都在 Docker Desktop VM 内的专用 Linux 用户命名空间中运行。即使是特权容器也只在其容器边界内拥有权限，而不是在 VM 中。ECI 使用先进技术来防止容器突破 Docker Desktop VM 和 Docker Engine。

#### 容器可以访问主机文件系统的哪些部分？

容器只能访问以下主机文件：

1. 使用 Docker Desktop 设置共享的文件
1. 明确绑定挂载到容器中的文件（例如，`docker run -v /path/to/host/file:/mnt`）

#### 以 root 身份运行的容器可以访问主机上管理员拥有的文件吗？

不可以。主机文件共享使用用户空间文件服务器（在 `com.docker.backend` 中作为 Docker Desktop 用户运行），因此容器只能访问 Docker Desktop 用户已有权限访问的文件。

### 网络和虚拟机

#### 如何限制容器的互联网访问？

Docker Desktop 没有内置机制来实现此功能，但您可以在主机上使用进程级防火墙。将规则应用于 `com.docker.vpnkit` 用户空间进程以控制其可以连接的位置（DNS 允许列表、数据包过滤器）以及可以使用的端口/协议。

对于企业环境，请考虑[气隙容器](/desktop/enterprise/hardened-desktop/air-gapped-containers)，它为容器提供网络访问控制。

#### 我可以对容器网络流量应用防火墙规则吗？

可以。Docker Desktop 使用用户空间进程（`com.docker.vpnkit`）进行网络连接，该进程继承启动它的用户的约束，如防火墙规则、VPN 设置和 HTTP 代理属性。

#### Docker Desktop for Windows with Hyper-V 是否允许用户创建其他虚拟机？

不可以。`DockerDesktopVM` 名称在服务中是硬编码的，因此您无法使用 Docker Desktop 创建或操作其他虚拟机。

#### Docker Desktop 如何通过 Hyper-V 和 WSL 2 实现网络隔离？

Docker Desktop 对 WSL 2（在 `docker-desktop` 发行版中）和 Hyper-V（在 `DockerDesktopVM` 中）使用相同的 VM 进程。主机/VM 通信使用 `AF_VSOCK` 管理程序套接字（共享内存），而不是网络交换机或接口。所有主机网络都使用来自 `com.docker.vpnkit.exe` 和 `com.docker.backend.exe` 进程的标准 TCP/IP 套接字执行。

有关更多信息，请参阅 [Docker Desktop 网络在底层如何工作](https://www.docker.com/blog/how-docker-desktop-networking-works-under-the-hood/)。
