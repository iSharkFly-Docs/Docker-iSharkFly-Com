---
title: 使用 DHI API
description: 使用 DHI GraphQL API 以编程方式查询 Docker 加固镜像数据。
---

# 使用 DHI API

DHI API 是一个 GraphQL API，用于以编程方式查询 Docker 加固镜像数据，
适用于在 DHI 数据之上构建自动化或仪表板等用例。

## 端点

将请求作为 `POST` 请求发送到：

```text
https://api.dso.docker.com/v1/graphql
```

## 请求格式

API 接受标准的 GraphQL 请求：一个包含 `query` 和
可选的 `variables` 的 JSON 主体。

```console
$ curl https://api.dso.docker.com/v1/graphql \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"query": "...", "variables": { ... }}'
```

每个查询除了其查询特定的参数外，还接受一个 `Context` 参数（在
`variables` 对象中通常命名为 `ctx`）：

| 参数 | 类型 | 必需 | 描述 |
|---|---|---|---|
| `ctx` | `Context` | 是 | 将请求范围限定到组织。 |
| `ctx.organization` | `String` | 是 | 令牌所属的 Docker 组织。 |

## 身份验证

[组织访问令牌](/security/access-tokens/organization-access-tokens)
(OAT) 或个人访问令牌 (PAT) 不直接用作承载
令牌。首先将其交换为访问令牌：

```console
$ curl -X POST https://hub.docker.com/v2/auth/token \
  -H "Content-Type: application/json" \
  -d '{"identifier": "<identifier>", "secret": "<token>"}'
```

对于 `identifier`，使用带有 PAT 的 Docker Hub 用户名，或使用带有 OAT 的
组织名称。响应包含访问令牌：

```json
{ "access_token": "..." }
```

将该 `access_token` 作为 `Authorization: Bearer <access_token>` 传递。同时在
`variables` 中将 `ctx.organization` 设置为令牌所属的组织
（参见[请求格式](#请求格式)）。

## 响应格式

响应遵循标准的 GraphQL 信封：

| 键 | 描述 |
|---|---|
| `data` | 请求的字段。如果字段无法解析，则为 `null`，例如由于授权失败。 |
| `errors` | 当字段解析失败时出现。包括 `message` 和标识哪个字段失败的 `path`。 |
| `extensions` | 元数据，例如 `correlation_id`，在报告问题时很有用。 |

例如，未经身份验证的请求或对您的令牌
无法访问的数据的请求，会在 `data` 下返回 `null` 结果以及 `errors` 中的授权
错误，而不是 HTTP 级别的失败：

```json
{
  "errors": [
    {
      "message": "You are not allowed to read data for this team",
      "path": ["someQuery"],
      "extensions": { "code": "DOWNSTREAM_SERVICE_ERROR", "status": 403 }
    }
  ],
  "data": { "someQuery": null },
  "extensions": { "correlation_id": "..." }
}
```

## 查询

### `imagePackagesForImageCoords`

根据摘要获取镜像中的每个包、针对它报告的每个 CVE，以及
Docker 是否抑制该 CVE。有关指导示例，请参见 [查询 Docker
加固镜像的 VEX](/dhi/how-to/vex-api)。

| 参数 | 类型 | 必需 | 描述 |
|---|---|---|---|
| `digest` | `String` | 是 | 镜像的平台清单摘要，而不是多架构索引摘要。 |
| `hostName` | `String` | 是 | `hub.docker.com` 或 `docker.io`。 |
| `repoName` | `String` | 是 | 仓库名称，带或不带命名空间前缀。 |
| `includeExcepted` | `Boolean` | 否 | 在响应中包括被抑制的 CVE 以及抑制原因。如果没有它，响应只显示净列表，对被抑制的内容没有可见性。 |
| `includeNodsa` | `Boolean` | 否 | 包括 Debian NODSA 排除项，这些在基于 Debian 的镜像上构成了大部分抑制。 |
| `includePublic` | `Boolean` | 否 | 当 `ctx.organization` 将请求范围限定到组织时也包括公共镜像。对于典型查找不需要。 |

将请求的响应字段限制为您计划呈现的内容。
诸如 `locations`、`description`、`vulnerableRange` 和 `epss` 之类的字段
会大幅增加响应大小，对于 CVE 计数或
被抑制的 CVE 视图不需要。

#### 响应字段

`vulnerabilityExceptions` 仅包含实际抑制
CVE 的记录，因此它始终与 `isExcepted` 一致：空数组意味着 CVE
是活跃的。使用 `isExcepted` 作为"此 CVE 是否被抑制"的过滤器。

| 字段 | 含义 |
|---|---|
| `isExcepted` | Docker 为此镜像抑制此 CVE。使用它进行过滤。 |
| `sourceType` | `EXTERNAL`（Debian NODSA）、`MANUAL_EXCEPTION`（Docker 分析师例外）或 `VEX_STATEMENT`（摄入的 VEX 文档）。 |
| `type` | `FALSE_POSITIVE` 和 `ACCEPTED_RISK` 抑制 CVE。`UNDER_INVESTIGATION` 和 `AFFECTED` 不抑制。 |
| `justification` | OpenVEX 理由值。对于 NODSA 排除项始终为 `null`。 |
| `additionalDetails` | 抑制的自由文本理由。 |
| `isDhiStatement` | 该声明是否从 DHI 基础镜像继承。 |
| `id` | 声明的稳定标识符。 |

#### 映射到 OpenVEX

如果您的管道使用 OpenVEX 文档（例如，Trivy 的 `--vex`
标志），每个被抑制的记录映射如下：

| OpenVEX 字段 | 来源 |
|---|---|
| `vulnerability.name` | `sourceId` |
| `products[].@id` | 父包的 `purl` |
| `status` | `not_affected`（来自 `type: FALSE_POSITIVE`） |
| `justification` | `justification`，对于 NODSA 排除项默认为 `vulnerable_code_cannot_be_controlled_by_adversary` |
| `status_notes` | `additionalDetails` |
| `@id` | `id` |
