---
title: # docker mcp profile list

列出所有配置文件

### 用法

```
docker mcp profile list [OPTIONS]
```

### 描述

列出所有配置文件

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` |  | 使用自定义模板格式化输出：<br>'table'：以带列标题的表格格式打印输出（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
description: 列出配置文件
---

# docker mcp profile list

**描述：** 列出配置文件

**用法：** `docker mcp profile list`

**别名：** `docker mcp profile ls`

## 描述

列出配置文件

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` | `human` | 支持的格式：json、yaml、human。 |