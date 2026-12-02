---
title: # docker mcp profile server add

向配置文件添加服务器

### 用法

```
docker mcp profile server add [OPTIONS] PROFILE SERVER
```

### 描述

将服务器添加到指定的配置文件中。

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--arg` | | 要传递给服务器的参数 |
| `--command` | | 启动服务器的命令 |
| `--env` | | 要为服务器设置的环境变量 |
description: 将 MCP 服务器添加到配置文件
---

# docker mcp profile server add

**描述：** 向配置文件添加 MCP 服务器

**用法：** `docker mcp profile server add <profile-id> [--server <ref1> --server <ref2> ...]`

## 描述

向配置文件添加 MCP 服务器。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--server` |  | 使用 URI 指定要包含的服务器：https://（MCP Registry 引用）或 docker://（Docker 镜像引用）或 catalog://（目录引用）或 file://（本地文件路径）。可以多次指定。 |

## 示例

  # 从目录添加服务器
  docker mcp profile server add dev-tools --server catalog://mcp/docker-mcp-catalog/github+obsidian

  # 使用 OCI 引用添加服务器
  docker mcp profile server add my-profile --server docker://my-server:latest

  # 使用 MCP Registry 引用添加服务器
  docker mcp profile server add my-profile --server http://registry.modelcontextprotocol.io/v0/servers/71de5a2a-6cfb-4250-a196-f93080ecc860

  # 混合使用服务器引用
  docker mcp profile server add dev-tools --server catalog://mcp/docker-mcp-catalog/github+obsidian --server docker://my-server:latest