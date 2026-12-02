---
title: # docker mcp catalog server add

向 MCP 目录添加服务器

### 用法

```
docker mcp catalog server add <server_name> <server_path>
```

### 描述

向 MCP 目录添加服务器。服务器名称必须唯一。服务器路径必须是有效的本地路径。

### 示例

```console
$ docker mcp catalog server add my-server /path/to/server
```
description: 将 MCP 服务器添加到目录
---

# docker mcp catalog server add

**描述：** 将 MCP 服务器添加到目录

**用法：** `docker mcp catalog server add <oci-reference> [--server <ref1> --server <ref2> ...]`

## 描述

使用各种 URI 方案将 MCP 服务器添加到目录。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--server` |  | 使用 URI 指定要包含的服务器：https://（MCP 注册表引用）或 docker://（Docker 镜像引用）或 catalog://（目录引用）或 file://（本地文件路径）。可以多次指定。 |

## 示例

  # 从另一个目录添加服务器
  docker mcp catalog server add mcp/my-catalog:latest --server catalog://mcp/docker-mcp-catalog:latest/github

  # 使用 OCI 引用添加服务器
  docker mcp catalog server add mcp/my-catalog:latest --server docker://my-server:latest

  # 使用 MCP 注册表引用添加服务器
  docker mcp catalog server add mcp/my-catalog:latest --server https://registry.modelcontextprotocol.io/v0/servers/71de5a2a-6cfb-4250-a196-f93080ecc860

  # 混合使用服务器引用
  docker mcp catalog server add mcp/my-catalog:latest --server catalog://mcp/docker-mcp-catalog:latest/github --server docker://my-server:latest