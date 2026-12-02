---
title: # docker mcp catalog list

列出可用的 MCP 服务器

### 用法

```
docker mcp catalog list [OPTIONS]
```

### 描述

列出所有可用的 MCP（模型上下文协议）服务器及其详细信息

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` | | 使用自定义模板格式化输出：<br>'table'：以表格格式打印输出（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
description: 列出目录
---

# docker mcp catalog list

**描述：** 列出目录

**用法：** `docker mcp catalog list`

**别名：** `docker mcp catalog ls`

## 描述

列出目录

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` | `human` | 支持的格式：json、yaml、human。 |