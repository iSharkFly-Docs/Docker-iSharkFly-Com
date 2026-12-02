---
title: # docker mcp

docker mcp 是一个 Model Context Protocol (MCP) 服务器，它允许 AI 助手与 Docker 进行交互。

## 安装

```bash
npm install -g @docker/mcp
```

## 使用

将以下配置添加到您的 MCP 客户端配置中：

```json
{
  "mcpServers": {
    "docker": {
      "command": "docker-mcp"
    }
  }
}
```

## 功能

docker mcp 服务器提供以下工具：

- `list_containers` - 列出所有容器
- `list_images` - 列出所有镜像
- `inspect_container` - 检查容器
- `inspect_image` - 检查镜像
- `container_logs` - 获取容器日志
- `start_container` - 启动容器
- `stop_container` - 停止容器
- `remove_container` - 删除容器
- `pull_image` - 拉取镜像
- `remove_image` - 删除镜像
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