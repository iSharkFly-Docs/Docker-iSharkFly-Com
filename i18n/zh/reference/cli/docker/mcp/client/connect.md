---
title: # docker mcp client connect

连接到 MCP 服务器

### 用法

```
docker mcp client connect [OPTIONS] SERVER_NAME
```

### 描述

连接到 MCP 服务器并启动交互式会话

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` | | 使用自定义模板格式化输出：<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
description: 将 Docker MCP 工具包连接到客户端。支持的客户端：
  claude-code claude-desktop cline codex continue crush cursor gemini goose
  gordon kiro lmstudio opencode sema4 vscode zed"
---

# docker mcp client connect

**描述：** 将 Docker MCP 工具包连接到客户端。支持的客户端：claude-code claude-desktop cline codex continue crush cursor gemini goose gordon kiro lmstudio opencode sema4 vscode zed


**用法：** `docker mcp client connect [OPTIONS] &lt;mcp-client>

支持的客户端：claude-code claude-desktop cline codex continue crush cursor gemini goose gordon kiro lmstudio opencode sema4 vscode zed`

## 描述

将 Docker MCP 工具包连接到客户端。支持的客户端：claude-code claude-desktop cline codex continue crush cursor gemini goose gordon kiro lmstudio opencode sema4 vscode zed


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-g`, `--global` |  | 更改系统级配置或在当前 git 仓库中设置的客户端。 |
| `-p`, `--profile` |  | 用于客户端连接的配置文件。 |
| `-q`, `--quiet` |  | 仅显示错误信息。 |