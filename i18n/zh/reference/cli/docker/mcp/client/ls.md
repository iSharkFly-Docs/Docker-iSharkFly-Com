---
title: # docker mcp client ls

列出 MCP 客户端

### 用法

```
docker mcp client ls [OPTIONS]
```

### 描述

列出所有已配置的 MCP 客户端及其状态

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` | | 使用自定义模板格式化输出：<br>'table'：以表格格式打印输出（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印输出<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-q`, `--quiet` | | 仅显示客户端 ID |
description: 列出客户端配置
---

# docker mcp client ls

**描述：** 列出客户端配置

**用法：** `docker mcp client ls`

## 描述

列出客户端配置

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-g`, `--global` |  | 更改系统范围的配置或当前 git 仓库中的客户端设置。 |
| `--json` |  | 以 JSON 格式打印。 |