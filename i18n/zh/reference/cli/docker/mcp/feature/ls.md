---
title: # docker mcp feature ls

列出 MCP 功能

### 用法

```
docker mcp feature ls [OPTIONS]
```

### 描述

列出所有可用的 MCP 功能及其状态

### 选项

| 选项 | 默认值 | 描述 |
|------|--------|------|
| `--format` | | 使用自定义模板格式化输出：<br>'table': 以表格格式打印输出（默认）<br>'table TEMPLATE': 使用给定的 Go 模板以表格格式打印输出<br>'json': 以 JSON 格式打印<br>'TEMPLATE': 使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-q`, `--quiet` | | 仅显示功能名称 |
description: 列出所有可用的功能及其状态
---

# docker mcp feature ls

**描述：** 列出所有可用的功能及其状态

**用法：** `docker mcp feature ls`

**别名：** `docker mcp feature list`

## 描述

列出所有可用的实验性功能，并显示它们是启用还是禁用状态。