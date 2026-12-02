---
title: # docker mcp catalog ls

列出目录中的所有 MCP 服务器

### 用法

```
docker mcp catalog ls
```

### 描述

列出目录中的所有 MCP 服务器
description: 列出所有已配置的目录
---

# docker mcp catalog ls

**描述：** 列出所有已配置的目录

**用法：** `docker mcp catalog ls`

## 描述

列出所有已配置的目录，包括 Docker 官方目录和任何本地管理的目录。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式。支持："json"、"yaml"。 |

## 示例

  # 列出所有目录
  docker mcp catalog ls

  # 以 JSON 格式列出目录
  docker mcp catalog ls --format=json