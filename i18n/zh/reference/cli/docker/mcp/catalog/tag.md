---
title: # docker mcp catalog tag

由于您只提供了标题 "docker mcp catalog tag"，这是一个命令标题，通常在技术文档中会保持原样或按照以下方式处理：

如果这是完整的待翻译内容，翻译如下：

---

docker mcp catalog tag

---

**说明**：Docker 命令本身通常不翻译，保持原文。如果您有该命令的完整文档内容（包括描述、用法、选项等），请提供完整内容以便进行准确翻译。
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