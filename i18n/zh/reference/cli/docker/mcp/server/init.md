---
title: # docker mcp server init

**用法**

```
docker mcp server init [OPTIONS] [TOOLBOX_PATH]
```

**描述**

初始化一个模型上下文协议（MCP）服务器配置。

此命令为 Docker 创建一个新的 MCP 服务器配置。如果未指定 `TOOLBOX_PATH`，它将尝试检测并使用 Claude Desktop、Zed 或 Windsurf 的配置文件。

**选项**

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `-f`, `--force` |  | 强制覆盖现有的 Docker MCP 服务器配置 |
description: 初始化一个新的 MCP 服务器项目
---

# docker mcp server init

**描述：** 初始化一个新的 MCP 服务器项目

**用法：** `docker mcp server init <directory>`

## 描述

在指定目录中初始化一个新的 MCP 服务器项目，包含样板代码、Dockerfile 和 compose.yaml


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--language` | `go` | 服务器的编程语言（目前仅支持 'go'） |
| `--template` | `basic` | 要使用的模板（basic, chatgpt-app-basic） |