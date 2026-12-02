---
title: # docker mcp profile server remove

从配置文件中移除 MCP 服务器

### 用法

```
docker mcp profile server remove [OPTIONS] PROFILE SERVER
```

### 描述

从配置文件中移除 MCP 服务器

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `-f`, `--force` |  | 强制移除服务器，即使配置文件不存在 |
description: 从配置文件中移除 MCP 服务器
---

# docker mcp profile server remove

**说明：** 从配置文件中移除 MCP 服务器

**用法：** `docker mcp profile server remove <profile-id> --name <name1> --name <name2> ...`

**别名：** `docker mcp profile server rm`

## 说明

通过服务器名称从配置文件中移除 MCP 服务器。

## 选项

| 选项 | 默认值 | 说明 |
|--------|---------|-------------|
| `--name` |  | 要移除的服务器名称（可以多次指定） |

## 示例

 # 通过名称移除多个服务器
  docker mcp profile server remove dev-tools --name github --name slack

  # 移除单个服务器
  docker mcp profile server remove dev-tools --name github