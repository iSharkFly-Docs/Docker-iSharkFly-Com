---
title: docker mcp catalog rm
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