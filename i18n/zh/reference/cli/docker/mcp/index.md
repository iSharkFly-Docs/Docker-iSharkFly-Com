---
title: docker mcp
description: 管理 MCP 服务器和客户端
---

# docker mcp

**描述：** 管理 MCP 服务器和客户端

## 描述

MCP Gateway 是 Docker 的开源企业级解决方案，用于编排模型上下文协议（Model Context Protocol，MCP）服务器和客户端。

更多信息请参阅 [Docker MCP](https://docs.docker.com/ai/mcp-gateway/) 和公共 [GitHub 仓库](https://github.com/docker/mcp-gateway)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-v`, `--version` |  | 打印版本信息并退出 |

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker mcp catalog`](/reference/cli/docker/mcp/catalog/) | 管理 MCP 服务器 OCI 目录 |
| [`docker mcp client`](/reference/cli/docker/mcp/client/) | 管理 MCP 客户端 |
| [`docker mcp feature`](/reference/cli/docker/mcp/feature/) | 管理实验性功能 |
| [`docker mcp gateway`](/reference/cli/docker/mcp/gateway/) | 管理 MCP 服务器网关 |
| [`docker mcp profile`](/reference/cli/docker/mcp/profile/) | 管理配置文件 |
| [`docker mcp secret`](/reference/cli/docker/mcp/secret/) | 管理本地操作系统密钥链中的密钥 |
| [`docker mcp server`](/reference/cli/docker/mcp/server/) | 管理服务器 |
| [`docker mcp tools`](/reference/cli/docker/mcp/tools/) | 管理工具 |
| [`docker mcp version`](/reference/cli/docker/mcp/version) | 显示版本信息 |