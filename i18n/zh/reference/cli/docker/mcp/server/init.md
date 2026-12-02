---
title: docker mcp server init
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