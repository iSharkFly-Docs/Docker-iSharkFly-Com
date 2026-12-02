---
title: # docker mcp client disconnect

断开与 MCP 服务器的连接

### 用法

```
docker mcp client disconnect [OPTIONS] SERVER_NAME
```

### 描述

断开与 MCP (Model Context Protocol) 服务器的连接。

此命令会断开与指定 MCP 服务器的活动连接。断开连接后，该服务器的工具和资源将不再可用，直到重新建立连接。

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:------|:-----|
| `-h`, `--help` | | 显示帮助信息 |
description: 断开 Docker MCP Toolkit 与客户端的连接。支持
  clients: claude-code claude-desktop cline codex continue crush cursor gemini
  goose gordon kiro lmstudio opencode sema4 vscode zed"
---

# docker mcp client disconnect

**描述：** 断开 Docker MCP 工具包与客户端的连接。支持的客户端：claude-code claude-desktop cline codex continue crush cursor gemini goose gordon kiro lmstudio opencode sema4 vscode zed


**用法：** `docker mcp client disconnect [OPTIONS] &lt;mcp-client>

支持的客户端：claude-code claude-desktop cline codex continue crush cursor gemini goose gordon kiro lmstudio opencode sema4 vscode zed`

## 描述

断开 Docker MCP 工具包与客户端的连接。支持的客户端：claude-code claude-desktop cline codex continue crush cursor gemini goose gordon kiro lmstudio opencode sema4 vscode zed


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-g`, `--global` |  | 更改系统范围的配置或当前 git 仓库中的客户端设置。 |
| `-q`, `--quiet` |  | 仅显示错误信息。 |