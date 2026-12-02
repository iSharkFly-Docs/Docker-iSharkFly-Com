---
title: # docker mcp profile create

创建新的配置文件

### 用法

```
docker mcp profile create [OPTIONS] PROFILE
```

### 描述

创建新的配置文件

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--model` | | 要使用的模型 |
| `--provider` | | 要使用的提供商 |
description: 创建一个新的 MCP 服务器配置文件
---

# docker mcp profile create

**描述：** 创建一个新的 MCP 服务器配置文件

**用法：** `docker mcp profile create --name <name> [--id <id>] --server <ref1> --server <ref2> ... [--connect <client1> --connect <client2> ...]`

## 描述

创建一个将多个 MCP 服务器组合在一起的新配置文件。
配置文件允许您将相关的服务器作为一个单元进行组织和管理。
配置文件与目录是解耦的。服务器可以是：
  - MCP 注册表引用（例如 http://registry.modelcontextprotocol.io/v0/servers/312e45a4-2216-4b21-b9a8-0f1a51425073）
  - 带 docker:// 前缀的 OCI 镜像引用（例如 "docker://my-server:latest"）。镜像必须是自描述的。
  - 带 catalog:// 前缀的目录引用（例如 "catalog://mcp/docker-mcp-catalog/github+obsidian"）。
  - 带 file:// 前缀的本地文件引用（例如 "file://./server.yaml"）。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--connect` |  | 要连接的客户端：mcp-client（可以多次指定）。支持的客户端：[claude-code claude-desktop cline codex continue crush cursor gemini goose gordon kiro lmstudio opencode sema4 vscode zed] |
| `--id` |  | 配置文件的 ID（默认为名称的 slug 化版本） |
| `--name` |  | 配置文件的名称（必需） |
| `--server` |  | 使用 URI 指定要包含的服务器：https://（MCP 注册表引用）或 docker://（Docker 镜像引用）或 catalog://（目录引用）或 file://（本地文件路径）。可以多次指定。 |

## 示例

  # 使用目录中的服务器创建配置文件
  docker mcp profile create --name dev-tools --server catalog://mcp/docker-mcp-catalog/github+obsidian

  # 使用多个服务器创建配置文件（OCI 引用）
  docker mcp profile create --name my-profile --server docker://my-server:latest --server docker://my-other-server:latest

  # 使用 MCP 注册表引用创建配置文件
  docker mcp profile create --name my-profile --server http://registry.modelcontextprotocol.io/v0/servers/71de5a2a-6cfb-4250-a196-f93080ecc860

  # 创建时连接到客户端
  docker mcp profile create --name dev-tools --connect cursor