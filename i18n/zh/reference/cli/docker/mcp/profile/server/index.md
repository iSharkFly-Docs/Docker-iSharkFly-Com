---
title: # docker mcp profile server

**说明**：创建 MCP 服务器配置文件

**用法**：`docker mcp profile server [OPTIONS] COMMAND`

## 描述

创建 MCP 服务器配置文件

## 子命令

| 命令 | 说明 |
|:-----|:-----|
| [`add`](add.md) | 向配置文件添加服务器 |
| [`ls`](ls.md) | 列出配置文件中的服务器 |
| [`rm`](rm.md) | 从配置文件移除服务器 |
description: 在配置文件中管理服务器
---

# docker mcp profile server

**描述：** 管理配置文件中的服务器

## 描述

管理配置文件中的服务器

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker mcp profile server add`](/reference/cli/docker/mcp/profile/server/add) | 向配置文件添加 MCP 服务器 |
| [`docker mcp profile server ls`](/reference/cli/docker/mcp/profile/server/ls) | 列出所有配置文件中的服务器 |
| [`docker mcp profile server remove`](/reference/cli/docker/mcp/profile/server/remove) | 从配置文件中移除 MCP 服务器 |