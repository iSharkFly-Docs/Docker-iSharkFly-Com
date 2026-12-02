---
title: 管理本地网络规则
description: 使用 sbx policy 为您机器上的沙盒允许、拒绝和删除本地网络规则。
---

# 管理本地网络规则

本地网络规则在您的[预设](/ai/governance/local/#start-from-a-preset)之上允许或阻止目标。您可以为所有沙盒或单个沙盒添加规则，将规则缩小到 HTTP 方法和路径，以及删除不再需要的规则。有关规则接受的主机模式，请参阅[网络和 HTTP 规则语法](/ai/governance/reference/network-rules#destinations)。

## 允许或阻止目标

使用 [`sbx policy allow`](/reference/cli/sbx/policy/allow/) 和 [`sbx policy deny`](/reference/cli/sbx/policy/deny/) 在活动预设之上添加或限制访问。更改立即生效。规则默认适用于所有沙盒：

```console
$ sbx policy allow network api.anthropic.com
$ sbx policy deny network ads.example.com
```

在一个命令中用逗号分隔的列表指定多个主机：

```console
$ sbx policy allow network "api.anthropic.com,*.npmjs.org,*.pypi.org"
```

### 主机名阻止限制

在本地沙盒中，与允许的主机共享 IP 地址的被拒绝主机仍然可以访问。网络规则匹配归属于连接的主机名，例如其 TLS 服务器名称指示（SNI）或 HTTP `Host`，但有以下限制：

- 在代理不解密的连接上，不检查加密流内的 HTTP `Host` 或 `:authority`。
- 在通过 `CONNECT` 隧道或不使用 `HTTP_PROXY` 发送的明文 HTTP 连接上，仅检查第一个请求的 `Host`。同一连接上的后续请求不会被检查。此限制不适用于发送到 `HTTP_PROXY` 的普通 HTTP。
- 当连接未命名主机时，使用沙盒解析到该地址的允许主机名，即使另一个主机名解析到同一地址被拒绝。

## 为单个沙盒允许或阻止目标

传递 `--sandbox <name>` 将规则范围限定为单个沙盒：

```console
$ sbx policy allow network --sandbox my-sandbox api.example.com
$ sbx policy deny network --sandbox my-sandbox ads.example.com
```

您还可以在创建沙盒时添加拒绝规则，在 `sbx create` 或 `sbx run` 上使用 `--deny-network`：

```console
$ sbx create --deny-network ads.example.com claude .
$ sbx run --deny-network ads.example.com claude
```

多次传递该标志以拒绝多个主机。以这种方式添加的规则出现在 `sbx policy ls <name>` 中，就像任何其他限定于沙盒的规则一样。

要阻止工具包允许的目标，请为使用该工具包的沙盒添加拒绝规则。拒绝规则优先于工具包的允许规则：

```console
$ sbx policy deny network --sandbox my-sandbox openrouter.ai
```

删除沙盒也会删除限定于它的规则。

## 允许或阻止 HTTP 方法和路径

前面部分中的规则匹配整个主机。HTTP 规则改为匹配主机上的特定 HTTP 方法和路径，因此您可以允许或阻止特定的 API 请求。例如，您可以让代理从 API 读取而不让它写入。

在允许或拒绝规则中添加 `--method` 以匹配特定的 HTTP 方法，添加 `--path` 以将其缩小到主机 URL 空间的一部分。引用路径以便您的 shell 不展开通配符：

```console
$ sbx policy allow network api.github.com --method GET --path '/repos/org/project/**'
```

写入不带方案的主机，例如 `api.github.com` 而不是 `https://api.github.com`。它遵循与网络规则相同的模式，可以包含端口，但必须是主机名。要匹配 IP 地址或 CIDR 范围，请使用不带 `--method` 或 `--path` 的网络规则。

路径和查询参数名称和值忽略 ASCII 字母大小写。有关示例和通配符行为，请参阅 [HTTP 规则](/ai/governance/reference/network-rules#http-method-and-path)。

### 选择方法

以逗号分隔的列表传递多个方法，或使用 `ANY` 匹配每个方法。方法名称不区分大小写，`ANY` 不能与特定方法组合：

```console
$ sbx policy allow network api.github.com --method GET,HEAD
```

接受的方法有 `GET`、`HEAD`、`POST`、`PUT`、`PATCH`、`DELETE`、`OPTIONS`、`CONNECT` 和 `TRACE`。

### 选择路径

没有 `--path` 的规则匹配主机上的每个路径。规则接受一个路径，路径需要方法。重复 `--path` 只保留最后一个值，逗号被读取为路径的一部分，因此为每个路径添加单独的规则：

```console
$ sbx policy allow network api.github.com --method GET --path '/repos/**'
$ sbx policy allow network api.github.com --method GET --path '/users/**'
```

路径必须以 `/` 开头并且是规范的。有关完整的路径规则，请参阅 [HTTP 方法和路径](/ai/governance/reference/network-rules#http-method-and-path)。

### 匹配查询参数

添加 `--query` 以要求 URL 查询参数，与路径分开。重复该标志以要求多个。与路径一样，查询限制需要方法，因此保留 `--method` 或使用 `--method ANY`：

```console
$ sbx policy allow network api.example.com --method GET --path '/search' \
    --query 'team=platform' --query 'label=release*'
```

有关值模式和匹配行为，请参阅[查询参数](/ai/governance/reference/network-rules#query-parameters)。

### 阻止允许主机的一部分

要限制主机的一部分，在更广泛的允许之上添加具有相同标志的拒绝规则：

```console
$ sbx policy allow network api.example.com
$ sbx policy deny network api.example.com --method POST --path '/admin/**'
```

## 删除规则

按资源或规则 ID 删除规则：

```console
$ sbx policy rm network --resource ads.example.com
$ sbx policy rm network --id 2d3c1f0e-4a73-4e05-bc9d-f2f9a4b50d67
```

要删除限定于沙盒的规则，请传递 `--sandbox <name>`：

```console
$ sbx policy rm network --sandbox my-sandbox --resource api.example.com
```

要删除 HTTP 规则，请命名您添加它时使用的相同方法、路径和任何 `--query` 标志，或使用其规则 ID：

```console
$ sbx policy rm network --resource api.example.com --method GET --path '/search' \
    --query 'team=platform' --query 'label=release*'
```

要查找规则的 ID，请运行 `sbx policy ls --wide`。有关更多详细信息，请参阅[检查策略状态和规则](/ai/governance/local/inspect)。

## 允许出站 UDP

出站 UDP 是实验性的，默认禁用。在添加 UDP 允许规则之前，请打开实验性功能和 UDP 出口。如果您在 UDP 出口关闭时保存 UDP 规则，CLI 会警告您：

```console
$ sbx settings set platform.allowExperimentalFeatures true
$ sbx settings set feature.udp-egress true
$ sbx policy allow network --protocol udp api.example.com:443
```

本地允许规则默认适用于 TCP。对于 UDP 使用 `--protocol udp`，或对于两者使用 `--protocol tcp,udp`。拒绝规则默认适用于两种协议，`--protocol` 将拒绝规则限制为一种。UDP 规则遵循与 TCP 规则相同的组织和本地优先级。

无论您的规则允许什么，某些 UDP 流量都会被阻止：

- 流向需要 HTTP、SOCKS5、系统或 PAC 选择代理的目标的流量，因为这些代理无法传输 UDP。
- 流向本地网络目标的流量，包括多播、链路本地和未指定地址、`255.255.255.255` 以及主机网络的广播地址。此阻止在评估任何策略之前应用，因此即使允许所有主机的规则也不允许它，并且来自沙盒的 mDNS 和 SSDP 等发现协议不起作用。到 `host.docker.internal` 的 UDP 不受影响。网络日志在规则 `<udp local network boundary>` 下记录这些连接。

列出 UDP 规则或检查目标：

```console
$ sbx policy ls --protocol udp
$ sbx policy check network --protocol udp api.example.com:443
```

当 UDP 出口禁用时，每个沙盒网络会在单独的日志条目中记录前 20 个不同的被拒绝外部 UDP 目标。更多目标共享 `<further blocked attempts>` 条目。对前 20 个目标之一的重复尝试仍会更新该目标的计数。该限制适用于网络的生命周期，每个网络都有自己的限制。所有这些 UDP 尝试仍然被阻止。

## 设置或重置预设

如果没有设置预设，当您在交互式终端中运行沙盒时，CLI 会提示您选择一个。有关更多详细信息，请参阅[从预设开始](/ai/governance/local/#start-from-a-preset)。要无提示设置预设，或使用新预设重新开始，请使用 `sbx policy init` 或 `sbx policy reset`。

### 无提示设置预设 {#set-the-preset-without-the-prompt}

在非交互式环境（如 CI 管道或无头服务器）中，CLI 无法提示您，因此 `sbx run` 等命令会返回错误，直到设置预设。在运行沙盒之前使用 `sbx policy init` 设置预设：

```console
$ sbx policy init balanced
```

可用值为 `allow-all`（开放）、`balanced`（平衡）和 `deny-all`（锁定）。`sbx policy init` 仅在设置预设之前有效。要在之后更改预设，请重置本地策略。

### 重置本地策略

要删除所有自定义规则并使用新预设重新开始，请使用 `sbx policy reset`：

```console
$ sbx policy reset
```

这会删除本地策略存储，重新启动守护进程，并提示您选择新预设。当守护进程关闭时，正在运行的沙盒会停止。传递 `--force` 跳过确认提示：

```console
$ sbx policy reset --force
```

> [!WARNING]
> `sbx policy reset` 删除所有本地配置的策略规则，包括您批准的任何目标。这些目标会在沙盒下次访问时再次请求。要在不删除本地规则的情况下获取组织策略更改，请改用 `sbx policy refresh`。有关更多详细信息，请参阅[组织策略更改未生效](/ai/governance/troubleshooting#organization-policy-changes-arent-taking-effect)。
