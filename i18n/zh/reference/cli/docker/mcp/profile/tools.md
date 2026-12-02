---
title: docker mcp profile tools
description: 管理配置文件中服务器的工具允许列表
---

# docker mcp profile tools

**描述：** 管理配置文件中服务器的工具允许列表

**用法：** `docker mcp profile tools <profile-id> [--enable <tool> ...] [--disable <tool> ...] [--enable-all <server> ...] [--disable-all <server> ...]`

## 描述

管理配置文件中服务器的工具允许列表。
工具使用点号表示法指定：&lt;serverName>.&lt;toolName>

使用 --enable 为服务器启用特定工具（可以多次指定）。
使用 --disable 为服务器禁用特定工具（可以多次指定）。
使用 --enable-all 为服务器启用所有工具（可以多次指定）。
使用 --disable-all 为服务器禁用所有工具（可以多次指定）。

要查看已启用的工具，请使用：docker mcp profile show &lt;profile-id>

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--disable` |  | 禁用特定工具：&lt;serverName>.&lt;toolName>（可重复） |
| `--disable-all` |  | 禁用服务器的所有工具：&lt;serverName>（可重复） |
| `--enable` |  | 启用特定工具：&lt;serverName>.&lt;toolName>（可重复） |
| `--enable-all` |  | 启用服务器的所有工具：&lt;serverName>（可重复） |

## 示例

  # 为服务器启用特定工具
  docker mcp profile tools my-profile --enable github.create_issue --enable github.list_repos

  # 为服务器禁用特定工具
  docker mcp profile tools my-profile --disable github.create_issue --disable github.search_code

  # 在一个命令中启用和禁用
  docker mcp profile tools my-profile --enable github.create_issue --disable github.search_code

  # 启用服务器的所有工具
  docker mcp profile tools my-profile --enable-all github

  # 禁用服务器的所有工具
  docker mcp profile tools my-profile --disable-all github

  # 查看配置文件中所有已启用的工具
  docker mcp profile show my-profile