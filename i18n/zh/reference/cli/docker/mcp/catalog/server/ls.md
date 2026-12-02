---
title: # docker mcp catalog server ls

列出目录服务器

### 用法

```
docker mcp catalog server ls [OPTIONS]
```

### 描述

列出目录服务器

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` | | 使用自定义模板格式化输出：<br>'table'：以表格格式打印输出（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印输出<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
description: 列出目录中的服务器
---

# docker mcp catalog server ls

**描述：** 列出目录中的服务器

**用法：** `docker mcp catalog server ls <oci-reference>`

**别名：** `docker mcp catalog server list`

## 描述

列出目录中的所有服务器。

使用 --filter 来搜索与查询匹配的服务器（对服务器名称进行不区分大小写的子串匹配）。
过滤器使用 key=value 格式（例如，name=github）。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--filter` |  | 过滤输出（例如，name=github） |
| `--format` | `human` | 支持的格式：json、yaml、human。 |

## 示例

  # 列出目录中的所有服务器
  docker mcp catalog server ls mcp/docker-mcp-catalog:latest

  # 按名称过滤服务器
  docker mcp catalog server ls mcp/docker-mcp-catalog:latest --filter name=github

  # 组合多个过滤器（使用短标志）
  docker mcp catalog server ls mcp/docker-mcp-catalog:latest -f name=slack -f name=github

  # 以 JSON 格式输出
  docker mcp catalog server ls mcp/docker-mcp-catalog:latest --format json