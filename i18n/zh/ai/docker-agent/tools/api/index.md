---
title: API 工具
description: 创建调用 HTTP API 的自定义工具。
---

# API 工具

_创建调用 HTTP API 的自定义工具。_

## 概述

API 工具类型允许您定义向外部 API 发送 HTTP 请求的自定义工具。这对于将智能体与 REST API、Webhook 或任何基于 HTTP 的服务集成非常有用，无需编写代码。

> [!NOTE]
> **何时使用**
>
> - 与没有 MCP 服务器的 REST API 集成
> - 简单的 HTTP 操作（GET、POST）
> - 在构建完整 MCP 服务器之前快速原型设计

## 配置

```yaml
agents:
  assistant:
    model: openai/gpt-4o
    description: 具有 API 访问能力的助手
    instruction: 您可以查询天气信息。
    toolsets:
      - type: api
        api_config:
          name: get_weather
          method: GET
          endpoint: "https://api.weather.example/v1/current?city=${city}"
          instruction: 获取城市的当前天气
          args:
            city:
              type: string
              description: 要获取天气的城市名称
          required: ["city"]
          headers:
            Authorization: "Bearer ${env.WEATHER_API_KEY}"
```

## 属性

`api` 工具集除了 `api_config` 块外，还接受以下工具集级别的字段：

| 属性            | 类型    | 必需 | 描述                                                                                                                                                                                                                                                       |
| ------------------- | ------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `api_config`        | object  | ✓        | HTTP 工具定义。请参阅下表。                                                                                                                                                                                                                    |
| `timeout`           | int     | ✗        | HTTP 客户端超时时间（秒）（默认：`30`）。适用于生成的工具发出的每个调用。                                                                                                                                   |
| `allow_private_ips` | boolean | ✗        | 选择允许访问**非公共** IP 地址（回环地址、RFC1918、链路本地地址——包括 `169.254.169.254` 的云元数据端点——多播地址和未指定地址）。仅当配置的端点合法地指向内部服务时才设置为 `true`。请参阅[访问内部服务](#reaching-internal-services)。 |

### `api_config`

| 属性        | 类型   | 必需 | 描述                                      |
| --------------- | ------ | -------- | ------------------------------------------------ |
| `name`          | string | ✓        | 工具名称（智能体如何引用它）          |
| `method`        | string | ✓        | HTTP 方法：`GET` 或 `POST`                     |
| `endpoint`      | string | ✓        | URL 端点（支持 `${param}` 插值） |
| `instruction`   | string | ✗        | 显示给智能体的描述                   |
| `args`          | object | ✗        | 参数定义（JSON Schema 属性）   |
| `required`      | array  | ✗        | 必需参数名称列表                 |
| `headers`       | object | ✗        | 要包含的 HTTP 头。值支持 `${env.VAR}` 和 `${headers.NAME}` 占位符（后者从调用者的传入请求转发头，当 docker agent 本身作为 HTTP 服务器暴露时很有用）。 |
| `output_schema` | object | ✗        | 响应的 JSON Schema。由 MCP / 代码模式消费者使用；工具响应仍然作为原始字符串返回给模型。                                                                                          |

## HTTP 方法

### GET 请求

对于 GET 请求，参数被插值到 URL 中：

```yaml
toolsets:
  - type: api
    api_config:
      name: search_users
      method: GET
      endpoint: "https://api.example.com/users?q=${query}&limit=${limit}"
      instruction: 按名称搜索用户
      args:
        query:
          type: string
          description: 搜索查询
        limit:
          type: integer
          description: 最大结果数（默认 10）
      required: ["query"]
```

### POST 请求

对于 POST 请求，参数作为 JSON 在请求体中发送：

```yaml
toolsets:
  - type: api
    api_config:
      name: create_task
      method: POST
      endpoint: "https://api.example.com/tasks"
      instruction: 创建新任务
      args:
        title:
          type: string
          description: 任务标题
        description:
          type: string
          description: 任务描述
        priority:
          type: string
          enum: ["low", "medium", "high"]
          description: 任务优先级
      required: ["title"]
      headers:
        Content-Type: "application/json"
        Authorization: "Bearer ${env.API_TOKEN}"
```

## URL 插值

使用 `${param}` 语法将参数值插入 URL：

```yaml
endpoint: "https://api.example.com/users/${user_id}/posts/${post_id}"
```

参数值通过模板展开作为字符串插入。需要时在模板中添加 URL 编码（例如，`${encodeURIComponent(city)}`）。

## 请求头

请求头可以包含环境变量：

```yaml
headers:
  Authorization: "Bearer ${env.API_KEY}"
  X-Custom-Header: "static-value"
  Content-Type: "application/json"
```

## 输出模式

可选地记录预期的响应格式：

```yaml
toolsets:
  - type: api
    api_config:
      name: get_user
      method: GET
      endpoint: "https://api.example.com/users/${id}"
      instruction: 按 ID 获取用户详情
      args:
        id:
          type: string
          description: 用户 ID
      required: ["id"]
      output_schema:
        type: object
        properties:
          id:
            type: string
          name:
            type: string
          email:
            type: string
          created_at:
            type: string
```

## 示例：GitHub API

```yaml
agents:
  github_assistant:
    model: openai/gpt-4o
    description: 可以查询 GitHub 的助手
    instruction: 您可以查找 GitHub 仓库和用户。
    toolsets:
      - type: api
        api_config:
          name: get_repo
          method: GET
          endpoint: "https://api.github.com/repos/${owner}/${repo}"
          instruction: 获取 GitHub 仓库的信息
          args:
            owner:
              type: string
              description: 仓库所有者（用户或组织）
            repo:
              type: string
              description: 仓库名称
          required: ["owner", "repo"]
          headers:
            Accept: "application/vnd.github.v3+json"
            Authorization: "Bearer ${env.GITHUB_TOKEN}"

      - type: api
        api_config:
          name: get_user
          method: GET
          endpoint: "https://api.github.com/users/${username}"
          instruction: 获取 GitHub 用户的信息
          args:
            username:
              type: string
              description: GitHub 用户名
          required: ["username"]
          headers:
            Accept: "application/vnd.github.v3+json"
```

## 限制

- 仅支持 GET 和 POST 方法
- 响应体限制为 1MB
- 每个请求默认 30 秒超时（可通过 `timeout` 字段覆盖）
- 仅支持 HTTP 和 HTTPS URL
- 不支持文件上传或多部分表单
- 在其直接路径上，对非公共 IP 范围（回环地址、RFC1918、链路本地地址、云元数据端点、多播地址、未指定地址）的请求在拨号时被拒绝——即使原本公共主机的 DNS 解析到这些地址也是如此。设置 `allow_private_ips: true` 可禁用该检查。

## 访问内部服务

```yaml
toolsets:
  - type: api
    timeout: 60
    allow_private_ips: true
    api_config:
      name: get_local_status
      method: GET
      endpoint: "http://localhost:8080/health"
      instruction: 检查本地服务健康状态
```

> [!WARNING]
> **SSRF**
>
> 设置 `allow_private_ips: true` 会重新暴露此工具的 SSRF 攻击面。仅当配置的 `endpoint` 是受信任的内部服务时才启用它——提示注入的智能体无法将调用重定向到其他地方，因为端点在配置中是固定的，但来自配置主机的重定向仍然可能到达意外的位置。

当 Docker Desktop 运行时，符合条件的公共目标会在标准环境代理路由之前使用其 PAC 代理。PAC `DIRECT` 响应选择 Docker Desktop 的直接出口。`NO_PROXY` 不会绕过 Desktop PAC 选择；设置 `DOCKER_AGENT_DISABLE_DESKTOP_PROXY=1`（或 `true`、`yes` 或 `on`）仅按请求绕过 Desktop 适配器并恢复标准的 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 和 `NO_PROXY` 路由。回环地址始终保持直接连接。对于受保护的请求，Docker Desktop PAC 路由仅限于 Docker 拥有的主机名（docker.com 和 docker.io 系列）；所有其他主机使用直接的 SSRF 保护路径。在允许的集合内，本地 DNS 预检需要公共地址才能选择 Docker Desktop；查找有时间限制（2 秒），如果在请求自己的上下文仍然活动时超时，解析会回退到 Docker Desktop 路由而不是无限期阻塞。NXDOMAIN、空结果、其他解析器错误以及私有或混合答案仍然保持在 SSRF 保护的直接路径上。此预检不验证 Docker Desktop 选择的出口，无论 PAC 选择代理还是 `DIRECT`。`allow_private_ips: true` 为受信任的内部服务移除该直接路径地址保护，但 Desktop PAC 仍然优先于符合条件的非回环目标。请参阅 [Docker Desktop 代理](/ai/docker-agent/tools/fetch/#docker-desktop-proxy)。

> [!TIP]
> **对于复杂 API**
>
> 对于需要认证流程、分页或复杂请求/响应处理的 API，请考虑使用 MCP 服务器。API 工具最适合简单的无状态 HTTP 操作。

> [!WARNING]
> **安全性**
>
> 请求头中的 API 密钥和令牌在调试日志中可见。使用环境变量（`${env.VAR}`）而不是在配置文件中硬编码密钥。
