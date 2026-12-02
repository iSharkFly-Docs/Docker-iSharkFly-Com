---
title: # docker mcp profile server ls

列出配置文件中的服务器

### 用法

```
docker mcp profile server ls [OPTIONS] PROFILE
```

### 描述

列出给定配置文件中的所有服务器

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `-q`, `--quiet` |  | 仅显示服务器名称 |
description: 跨配置文件列出服务器
---

# docker mcp profile server ls

**描述：** 列出所有配置文件中的服务器

**用法：** `docker mcp profile server ls`

**别名：** `docker mcp profile server list`

## 描述

列出按配置文件分组的所有服务器。

使用 --filter 可以搜索与查询匹配的服务器（对服务器名称进行不区分大小写的子字符串匹配）。
过滤器使用 key=value 格式（例如，name=github, profile=my-dev-env）。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--filter` |  | 过滤输出（例如，name=github, profile=my-dev-env） |
| `--format` | `human` | 支持的格式：json、yaml、human。 |

## 示例

  # 列出所有配置文件中的所有服务器
  docker mcp profile server ls

  # 按名称过滤服务器
  docker mcp profile server ls --filter name=github

  # 显示特定配置文件中的服务器
  docker mcp profile server ls --filter profile=my-dev-env

  # 组合多个过滤器（使用短标志）
  docker mcp profile server ls -f name=slack -f profile=my-dev-env

  # 以 JSON 格式输出
  docker mcp profile server ls --format json