---
title: # docker mcp tools call

调用 MCP 工具并返回结果

### 用法

```
docker mcp tools call [OPTIONS] TOOL_NAME [ARGUMENTS]
```

### 描述

调用指定的 MCP 工具并返回其结果。工具名称必须与可用工具列表中的名称完全匹配。

参数应以 JSON 格式提供，或通过标准输入传递。

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `--format` | `json` | 输出格式（json\|text） |
| `--server` | | 要使用的 MCP 服务器名称 |

### 示例

使用参数调用工具：

```console
$ docker mcp tools call read_file '{"path": "/etc/hostname"}'
```

从标准输入读取参数调用工具：

```console
$ echo '{"path": "/etc/hostname"}' | docker mcp tools call read_file -
```
description: 调用工具
---

# docker mcp tools call

**描述：** 调用工具

**用法：** `docker mcp tools call`

## 描述

调用工具