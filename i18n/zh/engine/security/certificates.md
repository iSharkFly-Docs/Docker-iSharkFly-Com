---
title: 使用证书验证仓库客户端
description: 如何设置和使用证书与注册表来验证访问
---

# 使用证书验证仓库客户端

在[使用 HTTPS 运行 Docker](/engine/security/protect-access) 中，你了解到默认情况下，Docker 通过非联网的 Unix 套接字运行，并且必须启用 TLS 才能让 Docker 客户端和守护进程通过 HTTPS 安全通信。TLS 确保注册表端点的真实性以及往返注册表的流量被加密。

本文演示如何使用基于证书的客户端-服务器身份验证来确保 Docker 注册表服务器和 Docker 守护进程（注册表服务器的客户端）之间的流量被加密并正确验证。

我们向你展示如何为注册表安装证书颁发机构（CA）根证书以及如何设置客户端 TLS 证书以进行验证。

## 了解配置

自定义证书通过在守护进程的证书根目录下使用与注册表主机名相同的名称创建目录来配置，例如 `localhost`。所有 `*.crt` 文件都作为 CA 根添加到此目录。

证书根所在的位置取决于平台：

- 原生 Linux 引擎：`/etc/docker/certs.d/`
- 无根 Linux：`$XDG_CONFIG_HOME/docker/certs.d`（默认为 `~/.config/docker/certs.d`），而不是 `/etc/docker/certs.d`
- 原生 Windows 引擎（Windows 容器）：`%PROGRAMDATA%\docker\certs.d`（通常为 `C:\ProgramData\docker\certs.d`）。如果注册表地址包含端口，请从目录名称中删除冒号，因为 Windows 文件名不能包含 `:`。例如，`registry.example.com:5000` 变为 `registry.example.com5000`。
- 带 Linux 容器的 Docker Desktop：将客户端证书放在主机上的 `~/.docker/certs.d` 中。Docker Desktop 将它们复制到虚拟机中；不要自己在虚拟机内配置 `/etc/docker/certs.d`。受信任的 CA 也可以来自主机证书存储（在 Windows 上，是 Windows 证书存储）。

> [!NOTE]
>
> 在 Linux 上，任何根证书颁发机构都与系统默认值合并，包括主机的根 CA 集。如果你在 Windows Server 上运行 Docker，或在 Windows 容器上运行 Docker Desktop for Windows，则仅在未配置自定义根证书时才使用系统默认证书。

一个或多个 `<filename>.key/cert` 对的存在向 Docker 表明访问所需的仓库需要自定义证书。

> [!NOTE]
>
> 如果存在多个证书，则按字母顺序尝试每个证书。如果存在 4xx 级或 5xx 级身份验证错误，Docker 会继续尝试下一个证书。

以下说明了使用自定义证书的配置：

```text
    /etc/docker/certs.d/        <-- 证书目录
    └── localhost:5000          <-- 主机名:端口
       ├── client.cert          <-- 客户端证书
       ├── client.key           <-- 客户端密钥
       └── ca.crt               <-- 签署注册表证书的根 CA，PEM 格式
```

前面的示例是特定于操作系统的，仅用于说明目的。你应该查阅操作系统文档以创建操作系统提供的捆绑证书链。


## 创建客户端证书

使用 OpenSSL 的 `genrsa` 和 `req` 命令首先生成 RSA 密钥，然后使用该密钥创建证书。

```console
$ openssl genrsa -out client.key 4096
$ openssl req -new -x509 -text -key client.key -out client.cert
```

> [!NOTE]
>
> 这些 TLS 命令仅在 Linux 上生成一组有效的证书。macOS 中的 OpenSSL 版本与 Docker 所需的证书类型不兼容。

## 故障排除提示

Docker 守护进程将 `.crt` 文件解释为 CA 证书，将 `.cert` 文件解释为客户端证书。如果 CA 证书意外地使用了 `.cert` 扩展名而不是正确的 `.crt` 扩展名，Docker 守护进程会记录以下错误消息：

```text
Missing key KEY_NAME for client certificate CERT_NAME. CA certificates should use the extension .crt.
```

如果在没有端口号的情况下访问 Docker 注册表，请不要将端口添加到目录名称中。以下显示了通过 `docker login my-https.registry.example.com` 访问的默认端口 443 上的注册表的配置：

```text
    /etc/docker/certs.d/
    └── my-https.registry.example.com          <-- 不带端口的主机名
       ├── client.cert
       ├── client.key
       └── ca.crt
```

## 相关信息

* [使用受信任的镜像](/engine/security/trust/)
* [保护 Docker 守护进程套接字](/engine/security/protect-access)
