---
title: # docker mcp secret ls

列出密钥

### 别名

`docker mcp secret ls`, `docker mcp secret list`

### 使用方法

```
docker mcp secret ls [OPTIONS]
```

### 描述

列出密钥

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` |  | 使用自定义模板格式化输出：<br>'table'：以带列标题的表格格式打印输出（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印输出<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-q`, `--quiet` |  | 仅显示 ID |
description: 列出本地操作系统密钥链中的所有密钥以及任何活跃的
  Secrets Engine provider
---

# docker mcp secret ls

**描述：** 列出本地操作系统密钥链以及任何活动的密钥引擎提供程序中的所有密钥


**用法：** `docker mcp secret ls`

## 描述

列出本地操作系统密钥链以及任何活动的密钥引擎提供程序中的所有密钥


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--json` |  | 以 JSON 格式打印。 |