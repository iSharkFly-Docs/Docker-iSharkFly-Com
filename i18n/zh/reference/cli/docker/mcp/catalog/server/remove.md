---
title: # docker mcp catalog server remove

从 MCP 目录中移除服务器

### 用法

```
docker mcp catalog server remove [OPTIONS] SERVER
```

### 描述

从 MCP 目录中移除服务器

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `-c, --catalog` |  | 要移除服务器的目录名称 |
description: 从目录中移除 MCP 服务器
---

# docker mcp catalog server remove

**描述：** 从目录中移除 MCP 服务器

**用法：** `docker mcp catalog server remove <oci-reference> --name <name1> --name <name2> ...`

**别名：** `docker mcp catalog server rm`

## 描述

通过服务器名称从目录中移除 MCP 服务器。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--name` |  | 要移除的服务器名称（可以多次指定） |

## 示例

  # 按名称移除服务器
  docker mcp catalog server remove mcp/my-catalog:latest --name github --name slack

  # 移除单个服务器
  docker mcp catalog server remove mcp/my-catalog:latest --name github