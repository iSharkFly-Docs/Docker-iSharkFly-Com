---
title: OpenAPI 工具
description: 从 OpenAPI 规范自动生成工具。
---

# OpenAPI 工具

_从 OpenAPI 规范自动生成工具。_

## 概述

OpenAPI 工具从 URL 获取 OpenAPI 3.x 规范，并为每个 API 操作创建一个工具。每个端点的参数、请求体和描述都被转换为智能体可以直接调用的可调用工具。

## 配置

```yaml
toolsets:
  - type: openapi
    url: "https://petstore3.swagger.io/api/v3/openapi.json"
```

### 带自定义头

向生成的工具发出的每个 HTTP 请求传递自定义头（例如，用于认证）：

```yaml
toolsets:
  - type: openapi
    url: "https://api.example.com/openapi.json"
    headers:
      Authorization: "Bearer ${env.API_TOKEN}"
      X-Custom-Header: "my-value"
```

### 自定义超时

覆盖默认的 30 秒 HTTP 超时（适用于获取规范和生成的工具调用）：

```yaml
toolsets:
  - type: openapi
    url: "https://api.example.com/openapi.json"
    timeout: 60
```

### 访问内部服务

默认情况下，OpenAPI 工具的**直接路径**拒绝连接到非公共 IP 地址，包括解析为内部地址的公共主机名。Docker Agent 不评估 PAC，因此在 Docker Desktop 不可用或被绕过时，拨号时保护适用；Docker Desktop 选择的出口——通过代理或使用 PAC `DIRECT`——在本地拨号时强制执行之外。当规范或其 `servers` 条目合法地指向 localhost 或您的内部网络时，使用 `allow_private_ips` 选择加入：

```yaml
toolsets:
  - type: openapi
    url: "http://localhost:8080/openapi.json"
    allow_private_ips: true
```

当 Docker Desktop 运行时，符合条件的公共目标在标准环境代理路由之前使用其 PAC 代理。PAC `DIRECT` 响应选择 Docker Desktop 的直接出口。`NO_PROXY` 不绕过 Desktop PAC 选择；设置 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY=1`（或 `true`、`yes` 或 `on`）仅按请求绕过 Desktop 适配器并恢复标准的 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 和 `NO_PROXY` 路由。回环地址始终保持直接连接。对于受保护的请求，Docker Desktop PAC 路由仅限于 Docker 拥有的主机名（docker.com 和 docker.io 系列）；所有其他主机使用直接的 SSRF 保护路径。在允许的集合内，本地 DNS 预检需要公共地址才能选择 Docker Desktop；查找有时间限制（2 秒），如果在请求自己的上下文仍然活动时超时，解析会回退到 Docker Desktop 路由而不是无限期阻塞。NXDOMAIN、空结果、其他解析器错误以及私有或混合答案仍然保持在 SSRF 保护的直接路径上。此预检不验证 Docker Desktop 选择的出口，无论 PAC 选择代理还是 `DIRECT`。`allow_private_ips: true` 为受信任的内部服务移除该直接路径保护，但 Desktop PAC 仍然优先于符合条件的非回环目标。请参阅 [Docker Desktop 代理](/ai/docker-agent/tools/fetch/#docker-desktop-proxy)。

## 属性

| 属性            | 类型              | 必需 | 描述                                                                                                                                                                                                                                                       |
| ------------------- | ----------------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `url`               | string            | ✓        | OpenAPI 规范的 URL（JSON 或 YAML 格式）。支持 `${env.VAR}` 插值。                                                                                                                                                                              |
| `headers`           | map[string]string | ✗        | 随每个请求发送的自定义 HTTP 头——规范获取和每个生成的工具调用。值支持 `${env.VAR}` 和 `${headers.NAME}` 占位符（后者在 docker agent 作为服务器暴露时从调用者的传入请求转发头）。 |
| `timeout`           | int               | ✗        | HTTP 客户端超时时间（秒）（默认：`30`）。适用于规范获取和生成的工具请求。                                                                                                                                                 |
| `max_output_bytes` | integer | ✗ | 返回的响应文本的最大字节数。省略为 30,000；`0` 禁用此截断但保留 1 MiB HTTP 读取上限。 |
| `allow_private_ips` | boolean           | ✗        | 选择允许访问**非公共** IP 地址（回环地址、RFC1918、链路本地地址——包括 `169.254.169.254` 的云元数据端点——多播地址和未指定地址）。仅当规范或其服务器合法地指向内部服务时设置为 `true`。默认情况下，这些地址在 DNS 解析后的拨号时被拒绝，因此 DNS 重绑定无法绕过检查。 |

## 工作原理

1. 规范在启动时从配置的 `url` 获取。
2. 每个操作（GET、POST、PUT……）成为以其 `operationId` 命名的单独工具（或在未设置 `operationId` 时使用 `method_path`）。
3. 路径和查询参数作为工具参数暴露。请求体属性以 `body_` 为前缀。
4. 只读操作（GET、HEAD、OPTIONS）相应地标注。
5. 响应作为文本返回；错误包括 HTTP 状态码。

## 返回文本大小

生成的工具默认返回最多 30,000 字节的响应文本。设置
`max_output_bytes` 为更大的正数限制，或 `0` 以禁用此文本截断：

```yaml
toolsets:
  - type: openapi
    url: https://raw.githubusercontent.com/PokeAPI/pokeapi/master/openapi.yml
    tools: [pokemon_retrieve]
    max_output_bytes: 0
```

单独的 **1 MiB HTTP 响应读取上限**仍然适用。更大的输出也仍然
受智能体级 `max_tool_result_tokens`、上下文限制和提供商
限制的约束。获取更多文本可能会增加延迟和令牌成本；当大部分响应
不相关时，字段过滤适配器可能更可取。

## 限制

- OpenAPI 规范必须是 **10 MB 或更小**。
- 单个 API 响应在 **1 MB** 处截断。

## 示例

请参阅完整的 [Pet Store 示例](https://github.com/docker/docker-agent/blob/main/examples/openapi-petstore.yaml)获取工作的智能体配置。
