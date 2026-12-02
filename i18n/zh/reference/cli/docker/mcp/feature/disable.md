---
title: # docker mcp feature disable

**描述：**禁用 MCP 功能

**用法：**

```
docker mcp feature disable FEATURE
```

**详细信息：**

禁用指定的 MCP（Model Context Protocol，模型上下文协议）功能。

**选项：**

| 选项 | 默认值 | 描述 |
|------|--------|------|
| `-h, --help` | | 显示帮助信息 |

**示例：**

禁用名为 "example-feature" 的功能：

```bash
docker mcp feature disable example-feature
```
description: 禁用实验性功能
---

# docker mcp feature disable

**描述：** 禁用实验性功能

**用法：** `docker mcp feature disable <feature-name>`

## 描述

禁用先前已启用的实验性功能。