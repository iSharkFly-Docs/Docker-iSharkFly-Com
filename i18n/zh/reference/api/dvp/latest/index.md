---
title: 发布者分析 API 1.0.0
description: 发布者分析 HTTP API 参考，版本 1.0.0。
---

# 发布者分析 API 1.0.0

Docker DVP 数据 API 允许 [Docker 认证发布者](https://docs.docker.com/docker-hub/publish/) 查看其命名空间的镜像拉取分析数据。分析数据可以通过 CSV 格式检索为原始数据或摘要格式。
  
#### 摘要数据

在你的摘要数据 CSV 中，你可以访问下面列出的数据点。你可以请求完整一周（周一到周日）或完整一个月（在下个月的第一天可用）的摘要数据。

摘要数据有两个级别：

- 仓库级别，每个命名空间和仓库的摘要
- 标签或摘要级别，每个命名空间、仓库和引用（标签或摘要）的摘要

摘要数据格式包含以下数据点：

- 唯一 IP 地址计数
- 按标签拉取计数
- 按摘要拉取计数
- 版本检查计数

#### 原始数据

在你的原始数据 CSV 中，你可以访问下面列出的数据点。你可以请求完整一周（周一到周日）或完整一个月（在下个月的第一天可用）的原始数据。**注意：** 每个操作都表示为单独一行。

- 类型（行业）
- 主机（云提供商）
- 国家（地理位置）
- 时间戳
- 命名空间
- 仓库
- 引用（始终包含摘要，可用时提供标签）
- HTTP 请求方法
- 操作，以下之一：
  - 按标签拉取
  - 按摘要拉取
  - 版本检查
- User-Agent

## 服务器

- `https://hub.docker.com/api/publisher/analytics/v1`

## 操作

完整的请求和响应详情请参见 [docs.docker.com](/reference/api/dvp/latest/)。

### discovery

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/` | [获取命名空间和仓库](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaces/) |
| `GET` | `/namespaces` | [获取用户的命名空间](https://docs.docker.com/reference/api/dvp/latest/operations/getUserNamespaces/) |
| `GET` | `/namespaces/{namespace}` | [获取命名空间](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespace/) |

### namespaces

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/namespaces/{namespace}/pulls` | [获取拉取数据](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespacePulls/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years` | [获取有数据的年份](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceYears/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years/{year}/{timespantype}` | [获取有数据的时间跨度](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceTimespans/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years/{year}/{timespantype}/{timespan}` | [获取时间跨度的命名空间元数据](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceTimespanMetadata/) |
| `GET` | `/namespaces/{namespace}/pulls/exports/years/{year}/{timespantype}/{timespan}/{dataview}` | [获取时间跨度的命名空间数据](https://docs.docker.com/reference/api/dvp/latest/operations/getNamespaceDataByTimespan/) |
| `GET` | `/namespaces/{namespace}/repos/{repo}/pulls` | [获取拉取数据](https://docs.docker.com/reference/api/dvp/latest/operations/getRepoPulls/) |
| `GET` | `/repos/pulls` | [获取多个仓库的拉取数据](https://docs.docker.com/reference/api/dvp/latest/operations/getManyReposPulls/) |

### authentication

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `POST` | `/v2/users/2fa-login` | [第二因素认证](https://docs.docker.com/reference/api/dvp/latest/operations/PostUsers2FALogin/) |
| `POST` | `/v2/users/login` | [创建认证令牌](https://docs.docker.com/reference/api/dvp/latest/operations/PostUsersLogin/) |
