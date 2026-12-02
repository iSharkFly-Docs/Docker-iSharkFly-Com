---
title: # docker mcp gateway run

**描述：** 运行 MCP 网关

**用法：**

```
docker mcp gateway run [OPTIONS] GATEWAY_NAME
```

**选项：**

| 选项 | 默认值 | 描述 |
|------|--------|------|
| `-d, --detach` | | 在后台运行网关 |
| `--rm` | | 网关退出时自动删除 |

**示例：**

运行一个 MCP 网关：

```console
$ docker mcp gateway run my-gateway
```

在后台运行网关：

```console
$ docker mcp gateway run --detach my-gateway
```
description: 运行网关
---

# docker mcp gateway run

**描述：** 运行网关

**用法：** `docker mcp gateway run`

## 描述

运行网关

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--additional-catalog` |  | 要追加到默认目录的额外目录路径 |
| `--additional-config` |  | 要与默认 config.yaml 合并的额外配置路径 |
| `--additional-registry` |  | 要与默认 registry.yaml 合并的额外注册表路径 |
| `--additional-tools-config` |  | 要与默认 tools.yaml 合并的额外工具路径 |
| `--block-network` |  | 阻止工具访问被禁止的网络资源 |
| `--block-secrets` | `true` | 阻止密钥被发送到工具或从工具接收 |
| `--catalog` |  | docker 目录的路径（绝对路径或相对于 ~/.docker/mcp/catalogs/ 的路径） |
| `--config` |  | 配置文件的路径（绝对路径或相对于 ~/.docker/mcp/ 的路径） |
| `--cpus` | `1` | 分配给每个 MCP 服务器的 CPU 数量（默认为 1） |
| `--debug-dns` |  | 调试 DNS 解析 |
| `--dry-run` |  | 启动网关但不监听连接（用于测试配置） |
| `--enable-all-servers` |  | 启用目录中的所有服务器（而不是使用单独的 --servers 选项） |
| `--interceptor` |  | 要使用的拦截器列表（格式：when:type:path，例如 'before:exec:/bin/path'） |
| `--log-calls` | `true` | 记录对工具的调用 |
| `--long-lived` |  | 容器是长期运行的，在网关停止之前不会被删除，适用于有状态的服务器 |
| `--mcp-registry` |  | 用于获取服务器的 MCP 注册表 URL（可重复） |
| `--memory` | `2Gb` | 分配给每个 MCP 服务器的内存（默认为 2Gb） |
| `--oci-ref` |  | 要使用的 OCI 镜像引用 |
| `--port` |  | 要监听的 TCP 端口（默认在 stdio 上监听） |
| `--profile` |  | 要使用的配置文件 ID（与 --servers 和 --enable-all-servers 互斥） |
| `--registry` |  | 注册表文件的路径（绝对路径或相对于 ~/.docker/mcp/ 的路径） |
| `--secrets` | `docker-desktop` | 用冒号分隔的密钥搜索路径。可以是 `docker-desktop` 或 .env 文件的路径（默认使用 Docker Desktop 的密钥 API） |
| `--servers` |  | 要启用的服务器名称（如果非空，则忽略 --registry 标志） |
| `--static` |  | 启用静态模式（即预启动服务器） |
| `--tools` |  | 要启用的工具列表 |
| `--tools-config` |  | 工具文件的路径（绝对路径或相对于 ~/.docker/mcp/ 的路径） |
| `--transport` | `stdio` | stdio、sse 或 streaming。使用 MCP_GATEWAY_AUTH_TOKEN 环境变量进行 localhost 身份验证以防止 DNS 重绑定攻击。 |
| `--verbose` |  | 详细输出 |
| `--verify-signatures` |  | 验证服务器镜像的签名 |
| `--watch` | `true` | 监视更改并重新配置网关 |