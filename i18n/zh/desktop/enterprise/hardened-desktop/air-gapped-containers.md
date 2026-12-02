---
title: 气隙容器
description: 使用 Docker Desktop 气隙容器通过代理规则、PAC 文件和网络隔离限制出站容器流量
---

# 气隙容器

> **订阅：** 企业版  
> **适用对象：** 管理员

气隙容器允许您通过控制容器可以发送和接收数据的位置来限制容器网络访问。此功能将自定义代理规则应用于容器网络流量，帮助保护容器不应具有不受限制的互联网访问的环境。

Docker Desktop 可以配置容器网络流量以接受连接、拒绝连接或通过 HTTP 或 SOCKS 代理进行隧道传输。您可以控制策略应用于哪些 TCP 端口，以及是使用单个代理还是通过代理自动配置（PAC）文件使用每个目标策略。

## 谁应该使用气隙容器？

如果满足以下情况，请使用气隙容器：

- 您的组织要求容器仅与已批准的内部服务通信
- 您需要满足要求网络隔离的合规标准（例如 SOC 2、ISO 27001 或 PCI DSS）
- 您希望防止容器在构建或运行时泄漏数据或访问未经批准的外部端点

## 气隙容器的工作原理

`containersProxy` 管理两条不同的流量路径：

- 镜像拉取（始终强制执行）：Docker Desktop 在虚拟机启动时将 `http.docker.internal:3128` 硬编码为 `daemon.json` 中守护进程的代理，因此所有 `docker pull` 和 Compose pull 操作始终通过 `containersProxy`，包括任何 PAC 文件规则。
- 运行中容器的出站流量（选择性启用）：Docker Desktop 拦截容器 TCP 连接，并仅对 `transparentPorts` 中列出的端口应用代理规则。如果没有它，运行中容器的流量会完全绕过 `containersProxy`。

> [!IMPORTANT]
>
> 如果您在 `containersProxy` 下配置了 PAC 文件，则 PAC 文件必须返回适当的代理服务器以连接到托管镜像的注册中心。

其他注意事项：

- 如果 PAC 文件下载失败，容器会阻止对目标 URL 的请求
- 主机名可用于端口 80 和 443，但其他端口仅提供 IP 地址

## 前提条件

在配置气隙容器之前，您必须：

- 启用[强制登录](/desktop/enterprise/enforce-sign-in/)以确保用户使用您的组织进行身份验证
- 拥有 Docker 企业版订阅
- 配置[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)与 `admin-settings.json` 文件以管理组织策略

## 配置气隙容器

将容器代理添加到您的 [`admin-settings.json` 文件](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file)。例如：

```json
{
  "configurationFileVersion": 2,
  "containersProxy": {
    "locked": true,
    "mode": "manual",
    "http": "",
    "https": "",
    "exclude": [],
    "pac": "http://192.168.1.16:62039/proxy.pac",
    "transparentPorts": "*"
  }
}
```

### 配置参数

`containersProxy` 设置控制应用于 `docker image pull` 以及在配置了 `transparentPorts` 时运行中容器出站流量的网络策略：

| 参数 | 描述 | 值 |
|-----------|-------------|-------|
| `locked` | 防止开发者覆盖设置 | `true`（锁定）、`false`（默认） |
| `mode` | 代理配置方法 | `system`（使用系统代理）、`manual`（自定义） |
| `http` | HTTP 代理服务器 | URL（例如 `"http://proxy.company.com:8080"`） |
| `https` | HTTPS 代理服务器 | URL（例如 `"https://proxy.company.com:8080"`） |
| `exclude` | 绕过代理的地址 | 主机名/IP 数组 |
| `pac` | 代理自动配置文件 URL | PAC 文件的 URL |
| `embeddedPac` | 内联编写的代理自动配置脚本，优先于 `pac` | PAC 脚本内容 |
| `transparentPorts` | 受代理规则约束的端口 | 逗号分隔的端口或通配符（`"*"`） |

### 配置示例

阻止所有外部访问，包括镜像拉取：

```json
"containersProxy": {
  "locked": true,
  "mode": "manual",
  "http": "",
  "https": "",
  "exclude": [],
  "embeddedPac": "function FindProxyForURL(url, host) { return \"PROXY reject.docker.internal:1234\"; }",
  "transparentPorts": "*"
}
```

如果没有 PAC 脚本且未设置代理，连接将直接发出，因此空的 `http` 和 `https` 值不会阻止任何内容。此示例中的 PAC 脚本会拒绝每个请求。

允许特定的内部服务：

```json
"containersProxy": {
  "locked": true,
  "mode": "manual",
  "http": "",
  "https": "",
  "exclude": [],
  "embeddedPac": "function FindProxyForURL(url, host) { if (dnsDomainIs(host, 'internal.company.com') || isInNet(host, '10.0.0.0', '255.0.0.0')) { return 'DIRECT'; } return 'PROXY reject.docker.internal:1234'; }",
  "transparentPorts": "80,443"
}
```

PAC 脚本允许内部域和 `10.0.0.0/8` 地址，并拒绝其他所有内容。使用 `dnsDomainIs` 匹配主机名，使用 `isInNet` 匹配 IP 地址。`exclude` 设置无法允许 PAC 脚本拒绝的请求，因此将其留空。

通过企业代理路由：

```json
"containersProxy": {
  "locked": true,
  "mode": "manual",
  "http": "http://corporate-proxy.company.com:8080",
  "https": "http://corporate-proxy.company.com:8080",
  "exclude": ["localhost", "*.company.local"],
  "transparentPorts": "*"
}
```

## 代理自动配置（PAC）文件

PAC 文件通过为不同目标定义规则，提供对容器网络访问的精细控制。

### 基本 PAC 文件结构

```javascript
function FindProxyForURL(url, host) {
	if (localHostOrDomainIs(host, 'internal.corp')) {
		return "PROXY 10.0.0.1:3128";
	}
	if (isInNet(host, "192.168.0.0", "255.255.255.0")) {
	    return "DIRECT";
	}
    return "PROXY reject.docker.internal:1234";
}
```

### 一般注意事项

 - `FindProxyForURL` 函数的 URL 参数格式为 `http://host_or_ip:port` 或 `https://host_or_ip:port`
 - 如果您有一个内部容器试图访问 `https://docs.docker.com//desktop/enterprise/hardened-desktop/air-gapped-containers`，Docker 代理服务将向 `FindProxyForURL` 提交 docs.docker.com 作为 host 值，提交 https://docs.docker.com:443 作为 URL 值，如果您在 PAC 文件中使用 `shExpMatch` 函数，如下所示：

   <!-- vale off -->
   ```console
   if(shExpMatch(url, "https://docs.docker.com:443//desktop/enterprise/hardened-desktop/*")) return "DIRECT";
   ```

   `shExpMatch` 函数将失败，请改用：

   ```console
   if (host == docs.docker.com && url.indexOf(":443") > 0) return "DIRECT";
   ```
   <!-- vale on -->

### PAC 文件返回值

| 返回值 | 操作 |
|--------------|--------|
| `PROXY host:port` | 通过指定主机和端口的 HTTP 代理路由 |
| `SOCKS5 host:port` | 通过指定主机和端口的 SOCKS5 代理路由 |
| `DIRECT` | 允许直接连接，无需代理 |
| `PROXY reject.docker.internal:any_port` | 完全阻止请求 |

### 高级 PAC 文件示例

```javascript
function FindProxyForURL(url, host) {
  // 允许访问 Docker Hub 以获取已批准的基础镜像
  if (dnsDomainIs(host, ".docker.io") || host === "docker.io") {
    return "PROXY corporate-proxy.company.com:8080";
  }

  // 允许内部包仓库
  if (localHostOrDomainIs(host, 'nexus.company.com') ||
      localHostOrDomainIs(host, 'artifactory.company.com')) {
    return "DIRECT";
  }

  // 允许特定端口上的开发工具
  if (url.indexOf(":3000") > 0 || url.indexOf(":8080") > 0) {
    if (isInNet(host, "10.0.0.0", "255.0.0.0")) {
      return "DIRECT";
    }
  }

  // 阻止访问开发者的 localhost
  if (host === "host.docker.internal" || host === "localhost") {
    return "PROXY reject.docker.internal:1234";
  }

  // 阻止所有其他外部访问
  return "PROXY reject.docker.internal:1234";
}
```

## 验证气隙容器配置

应用配置后，测试容器网络限制是否有效：

测试被阻止的访问：

```console
$ docker run --rm alpine wget -O- https://www.google.com
# 应该根据您的代理规则失败或超时
```

测试允许的访问：

```console
$ docker run --rm alpine wget -O- https://internal.company.com
# 如果 internal.company.com 在您的排除列表或 PAC 规则中，应该成功
```

测试代理路由：

```console
$ docker run --rm alpine wget -O- https://docker.io
# 如果通过已批准的代理路由，应该成功
```

## 安全注意事项

- 网络策略强制执行：气隙容器在 Docker Desktop 级别工作。高级用户可能通过各种方式绕过限制，因此在高安全性环境中请考虑额外的网络级控制。
- 开发工作流影响：过于严格的策略可能会破坏合法的开发工作流。彻底测试并为必要的服务提供明确的例外。
- PAC 文件管理：在可靠的内部基础设施上托管 PAC 文件。PAC 下载失败会导致容器网络访问被阻止。
- 性能注意事项：具有许多规则的复杂 PAC 文件可能会影响容器网络性能。保持规则简单高效。

## 后续步骤

- [探索增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)以进一步限制容器在运行时可以执行的操作
- [了解 Docker Desktop 如何处理主机和容器网络](/desktop/features/networking/)
