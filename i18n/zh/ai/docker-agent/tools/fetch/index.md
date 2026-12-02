---
title: Fetch 工具
description: 从 HTTP/HTTPS URL 读取内容。
---

# Fetch 工具

_从 HTTP/HTTPS URL 读取内容。_

## 概述

fetch 工具允许智能体从一个或多个 HTTP/HTTPS URL 检索内容。它是**只读的**——仅支持 `GET` 请求。该工具遵守 `robots.txt`，限制响应大小（每个 URL 1 MB），并可以将内容作为纯文本、Markdown（从 HTML 转换）或原始 HTML 返回。

> [!NOTE]
> **仅 GET**
>
> fetch 工具**不**支持 `POST`、`PUT`、`DELETE` 或其他方法，也不暴露请求体或每次调用的自定义头（工具集仍然可以为每个请求附加静态[凭据头](#custom-headers)）。要使用其他动词调用 REST 端点，请使用 [API 工具](/ai/docker-agent/tools/api/)或 [OpenAPI 工具集](/ai/docker-agent/tools/openapi/)。

## 配置

```yaml
toolsets:
  - type: fetch
```

### 选项

| 属性            | 类型          | 默认 | 描述                                                                                                                                                                                                                                                                                                      |
| ------------------- | ------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `timeout`           | int           | `30`    | 默认请求超时时间（秒）（可按工具调用覆盖）。                                                                                                                                                                                  |
| `escape_html`       | boolean       | `false` | 在多 URL JSON 结果中恢复 `<`、`>` 和 `&` 的旧版 HTML 转义。解码内容相同；单 URL 结果不受影响。请参阅 [JSON 输出兼容性](#json-output-compatibility)。 |
| `allowed_domains`   | array[string] | _无_  | 工具可以获取的主机允许列表。设置后，主机**不在**列表中的每个 URL 在进行任何网络调用之前被拒绝。与 `blocked_domains` 互斥。                                                                                                                            |
| `blocked_domains`   | array[string] | _无_  | 工具不得获取的主机拒绝列表。主机与这些模式之一匹配的 URL 在进行任何网络调用（包括 `robots.txt`）之前被拒绝。与 `allowed_domains` 互斥。                                                                                                      |
| `allow_private_ips` | boolean       | `false` | 选择允许访问**非公共** IP 地址（回环地址、RFC1918、链路本地地址——包括 `169.254.169.254` 的云元数据端点——多播地址和未指定地址）。需要访问 `localhost` / 内部服务时必需。请参阅下面的 [SSRF 保护](#ssrf-protection-and-reaching-localhost)。 |
| `headers`           | map[string]string | _无_ | 附加到工具集发出的**每个**请求（包括 `robots.txt`）的静态 HTTP 头。值支持 `${env.VAR}` 用于密钥。调用者提供的条目覆盖默认的 `User-Agent` 和格式驱动的 `Accept` 头。头在跨主机重定向时被剥离，因此凭据永远不会泄露到第三方主机。请参阅下面的[自定义头](#custom-headers)。 |

### 域名匹配

`allowed_domains` 和 `blocked_domains` 中的域名模式使用以下规则（不区分大小写）：

- **裸域名**——`example.com` 匹配主机 `example.com` _以及_任何子域名如 `docs.example.com`。它**不**匹配共享后缀的不相关主机（例如 `badexample.com`）。
- **前导点**——`.example.com` **仅**匹配严格的子域名（`docs.example.com`、`a.b.example.com`），不匹配顶级域 `example.com`。
- **通配符 glob**——`*.example.com` 是前导点形式的别名；顶级域被排除。`*` 仅作为前导 `*.` 令牌有效（像 `foo.*`、`*.*.example.com` 或裸 `*` 这样的条目在配置加载时被拒绝）。
- **IP 字面值**——IP 地址完全匹配（`169.254.169.254`）。
- **CIDR 范围**——`169.254.0.0/16`、`10.0.0.0/8`、`::1/128`、`fc00::/7`。当 URL 的主机解析为网络内的 IP 时匹配。主机名主机永远不匹配 CIDR 模式。格式错误的 CIDR 在配置加载时被拒绝。
- FQDN 格式 URL 中的**尾随点**（`http://example.com./`）在匹配前被剥离，因此它们无法绕过拒绝列表条目。

这两个列表是互斥的：单个 fetch 工具集可以设置 `allowed_domains` 或 `blocked_domains`，但不能同时设置两者。

配置列表后，每个重定向目标都会根据相同的列表重新检查。对允许的来源的请求如果重定向到禁止的主机，则在从重定向读取任何数据之前被拒绝。

> [!WARNING]
> **限制**
>
> 匹配纯粹是基于 URL 主机的字符串匹配。它**不**执行 DNS 解析，也**不**规范化替代 IP 编码（十进制 `2852039166`、十六进制 `0xa9.0xfe.0xa9.0xfe`、八进制等。IPv4 映射的 IPv6 地址会被规范化为它们的 IPv4 形式）。如果您需要拒绝访问特定 IP，也要列出其替代编码，或在网络层阻止。

### 自定义超时

```yaml
toolsets:
  - type: fetch
    timeout: 60
```

### JSON 输出兼容性

多 URL 调用返回 JSON 数组。默认情况下，`<`、`>` 和 `&` 保持
未转义以减少令牌使用。设置 `escape_html: true` 恢复之前的
编码（`<`、`>`、`&`）供需要与工具原始 JSON 输出字节级
兼容的消费者使用：

```yaml
toolsets:
  - type: fetch
    escape_html: true
```

两种编码都是有效的 JSON，解码后的内容和元数据相同。此
设置仅更改 JSON 序列化，不影响请求、HTML 到 Markdown/文本
转换或单 URL 输出。这是工具集设置，不是面向模型的工具
参数。原始 HTML 仍然通过 `format: html` 单独选择。

### 自定义头

附加静态头——通常是凭据——到每个请求。值支持 `${env.VAR}` 插值以便密钥不出现在 YAML 中，头在跨主机重定向时被删除，因此重定向链无法将它们泄露到第三方主机：

```yaml
toolsets:
  - type: fetch
    allowed_domains:
      - docs.internal.example.com
    headers:
      Authorization: "Bearer ${env.INTERNAL_DOCS_TOKEN}"
      X-Internal-Client: "docker-agent"
```

> [!WARNING]
> **将凭据头与允许列表配对**
>
> 当 `headers` 携带凭据（例如 `Authorization`）时，将 `allowed_domains` 设置为应接收它们的特定主机。标准库已经在跨域重定向时剥离一个小的允许列表（`Authorization`、`Cookie`、`WWW-Authenticate`），fetch 工具还会在跨主机重定向时额外剥离每个操作员提供的头——但允许列表是防止意外泄露的最强保证。

### 限制为特定域名

```yaml
toolsets:
  - type: fetch
    allowed_domains:
      - docker.com          # docker.com 和 *.docker.com
      - github.com          # github.com 和 *.github.com
      - .githubusercontent.com  # 仅子域名，例如 raw.githubusercontent.com
```

### 阻止敏感主机

```yaml
toolsets:
  - type: fetch
    blocked_domains:
      - 169.254.169.254       # 云元数据端点（字面 IP）
      - 169.254.0.0/16        # 整个链路本地范围（CIDR）
      - 10.0.0.0/8            # RFC1918 私有范围
      - "*.internal.example.com"  # 任何子域名（通配符）
      - internal.example.com  # 内部企业主机名
```

> [!NOTE]
> **默认已阻止**
>
> 您**不**需要将回环地址、RFC1918、链路本地地址（包括 `169.254.169.254`）、多播地址或未指定地址添加到 `blocked_domains` 来保护 fetch 工具的 SSRF 保护直接路径：它在拨号时拒绝这些解析地址。当符合条件的请求通过 Docker Desktop 的 PAC 代理路由时，该代理选择并强制执行其自己的目标策略。如果您还想在任何网络调用_之前_拒绝这些主机（并向智能体显示更清晰的错误消息），或者如果您设置了 `allow_private_ips: true` 并想拒绝特定子集，上面的示例很有用。

### Docker Desktop 代理

当 Docker Desktop 运行时，远程 HTTP(S) 智能体配置源和内置 HTTP 工具集在正常环境代理路由之前通过其 PAC 代理发送符合条件的公共目标。PAC `DIRECT` 结果选择 Docker Desktop 的直接出口。`NO_PROXY` 不绕过 Desktop PAC 选择；设置 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY=1`（或 `true`、`yes` 或 `on`）仅按请求绕过 Desktop 适配器并恢复标准的 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 和 `NO_PROXY` 路由。回环地址始终保持直接连接。

对于受保护的客户端，Docker Desktop PAC 路由仅限于 Docker 拥有的主机名（docker.com 和 docker.io 系列）；所有其他主机使用直接的 SSRF 保护路径，无论 Desktop 状态如何。在允许的集合内，本地 DNS 预检需要一个或多个公共地址才能选择 Docker Desktop；查找有时间限制（2 秒），如果在请求自己的上下文仍然活动时超时，解析会回退到 Docker Desktop 路由而不是无限期阻塞。NXDOMAIN、空结果、其他解析器错误以及私有或混合答案仍然保持在 SSRF 保护的直接路径上。此预检不验证 Docker Desktop 选择的出口，无论 PAC 选择代理还是 `DIRECT`。`allow_private_ips: true` 为受信任的内部服务移除直接路径地址保护，但 Desktop PAC 仍然优先于符合条件的非回环目标。

有关 Docker Desktop 代理配置，请参阅 [Docker Desktop 代理设置](/desktop/settings-and-maintenance/settings#proxies)。Docker 的 [PAC 文件](https://docs.docker.com/enterprise/security/hardened-desktop/air-gapped-containers/#proxy-auto-configuration-pac-files)文档描述了托管容器和镜像拉取流量的 `containersProxy` 设置，而不是 Docker Agent 的主机代理适配器路径。

### SSRF 保护和访问 localhost

默认情况下，fetch 工具的**直接路径**拒绝连接到**非公共 IP 地址**——即使原本公共主机的 DNS 解析到其中之一（因此 DNS 重绑定也被阻止）。此拨号时检查在 Docker Desktop 不可用或被绕过时适用。Docker Agent 不评估 PAC，因此 Docker Desktop 选择的出口——通过代理或使用 PAC `DIRECT`——在此本地拨号时强制执行之外。检查拒绝：

- **回环地址**——`127.0.0.0/8`、`::1`（这就是阻止 `http://localhost/...` 和 `http://127.0.0.1/...` 的原因）
- **RFC1918 私有范围**——`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`
- **链路本地地址**——`169.254.0.0/16`（IPv4，包括云元数据端点 `169.254.169.254`）和 `fe80::/10`（IPv6）
- **多播地址**和**未指定地址**（`0.0.0.0`、`::`）
- **IPv4 映射的 IPv6**——像 `::ffff:127.0.0.1` 或 `::ffff:169.254.169.254` 这样的地址被规范化为它们的 IPv4 形式并相应地被阻止

这是默认设置，因为 LLM 驱动的获取是经典的服务器端请求伪造（SSRF）向量：否则，提示注入的 URL 可以到达运行智能体的主机上的内部服务、云元数据或管理接口。

如果智能体合法地需要调用 **localhost** 或**内部服务**，请使用 `allow_private_ips: true` 选择加入：

```yaml
toolsets:
  - type: fetch
    allow_private_ips: true
    allowed_domains:
      - localhost
      - 127.0.0.1
      - 10.0.0.0/8            # 内部企业范围
```

> [!WARNING]
> **与允许列表配对**
>
> 仅设置 `allow_private_ips: true` 会重新暴露 SSRF 攻击面。我们强烈建议将其与 `allowed_domains` 条目结合使用，将工具限制为智能体实际需要的特定内部主机或 CIDR（例如 `localhost`、`127.0.0.1` 或您的内部 CIDR）。
>
> **注意：**`allowed_domains` 在 DNS 解析_之前_检查（基于主机名的字符串），而 SSRF 检查在 DNS 解析_之后_发生（在解析的 IP 上）。这意味着 `allowed_domains` 和 `blocked_domains` 的评估独立于 `allow_private_ips` 并继续适用。`allowed_domains` 中解析为私有 IP 的公共主机名仍然会被阻止，除非设置了 `allow_private_ips: true`。

## 工具接口

工具集暴露一个工具 `fetch`，具有以下参数：

| 参数 | 类型           | 必需 | 描述                                                                                                 |
| --------- | -------------- | -------- | ----------------------------------------------------------------------------------------------------------- |
| `urls`    | array[string]  | ✓        | 要获取的一个或多个 HTTP/HTTPS URL（全部通过 `GET`）。                                                       |
| `format`  | string         | ✓        | 输出格式：`text`、`markdown` 或 `html`。请求时 HTML 响应被转换为 text/markdown。 |
| `timeout` | integer        | ✗        | 每次调用的请求超时时间（秒）。覆盖工具集默认值。有效范围：`1`-`300`。                 |

响应每个 URL 上限为 **1 MB**。通过 `robots.txt` 禁止智能体用户代理的主机将被跳过并显示明确的错误。

> [!TIP]
> **Fetch vs. API 工具**
>
> 当智能体需要在运行时读取任意公共 URL 时使用 `fetch`。使用 [API 工具](/ai/docker-agent/tools/api/)将特定的结构化 HTTP 端点（包括非 `GET` 动词）作为命名工具暴露。

## 域名过滤

`allowed_domains`、`blocked_domains` 和 `allow_private_ips` 选项允许您控制 fetch 工具可以访问哪些主机。完整参考在上面的[选项](#options)表和[域名匹配](#domain-matching)部分。

**要点：**

- `allowed_domains`——允许列表；只有列出的主机（及其子域名对于裸域名条目）可访问
- `blocked_domains`——拒绝列表；与 `allowed_domains` 互斥（如果同时设置会抛出配置错误）
- `allow_private_ips`——默认为 `false`；设置为 `true` 以访问回环 / RFC-1918 / 链路本地地址
- 相同的 `allow_private_ips` 标志也支持 `api`、`openapi`、`a2a` 和远程 `mcp` 工具集

请参阅 [`examples/fetch_domain_filtering.yaml`](https://github.com/docker/docker-agent/blob/main/examples/fetch_domain_filtering.yaml) 获取完整的过滤示例，以及 [`examples/remote_mcp_allow_private_ips.yaml`](https://github.com/docker/docker-agent/blob/main/examples/remote_mcp_allow_private_ips.yaml) 获取远程 MCP 工具集上的等效模式。
