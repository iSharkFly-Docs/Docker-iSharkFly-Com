---
title: docker mcp catalog tag
description: 创建目录的标记副本
---

# docker mcp catalog tag

**描述：** 创建目录的标签副本

**用法：** `docker mcp catalog tag SOURCE_IMAGE[:TAG] TARGET_IMAGE[:TAG]`

## 描述

通过为现有目录添加新名称或版本标签来创建新目录。
这将创建一个具有新引用的源目录副本，类似于 Docker 镜像标签。

## 示例

  # 为目录添加新版本标签
  docker mcp catalog tag mcp/my-catalog:v1 mcp/my-catalog:v2

  # 创建具有不同名称的标签副本
  docker mcp catalog tag mcp/team-catalog:latest mcp/prod-catalog:v1.0

  # 不指定明确版本进行标签（使用 latest）
  docker mcp catalog tag mcp/my-catalog mcp/my-catalog:backup