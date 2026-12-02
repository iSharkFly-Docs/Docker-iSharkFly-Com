---
title: # docker mcp catalog server inspect

检查目录服务器

### 用法

```
docker mcp catalog server inspect SERVER [OPTIONS]
```

### 描述

检查目录服务器的配置和状态

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` | | 使用自定义模板格式化输出：<br>'json': 以 JSON 格式打印<br>'table': 以表格形式打印，包含列标题（默认）<br>'table TEMPLATE': 使用给定的 Go 模板以表格形式打印<br>'TEMPLATE': 使用给定的 Go 模板打印输出。<br><br>有关使用模板格式化输出的更多信息，请参考 https://docs.docker.com/go/formatting/ |
description: 检查目录中的服务器
---

# docker mcp catalog server inspect

**描述：** 检查目录中的服务器

**用法：** `docker mcp catalog server inspect <oci-reference> <server-name>`

## 描述

检查目录中的服务器

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` | `human` | 支持的格式：json、yaml、human。 |