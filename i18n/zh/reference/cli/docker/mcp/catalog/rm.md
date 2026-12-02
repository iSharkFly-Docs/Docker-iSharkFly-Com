---
title: # docker mcp catalog rm

从目录中移除 MCP 服务器

### 用法

```
docker mcp catalog rm SERVER_NAME
```

### 描述

从目录中移除 MCP 服务器。这不会卸载服务器，只是从目录中移除配置。

### 选项

| 选项 | 默认值 | 描述 |
|:-----|:-------|:-----|
| `-f`, `--force` |  | 强制移除服务器 |
description: 移除目录
---

# docker mcp catalog rm

**描述：** 删除目录

**用法：** `docker mcp catalog rm <name>`

## 描述

删除本地配置的目录。这将删除该目录及其所有服务器定义。
Docker 官方目录无法被删除。

## 示例

  # 删除目录
  docker mcp catalog rm old-servers