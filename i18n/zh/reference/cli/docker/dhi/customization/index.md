---
title: docker dhi customization
description: 管理 Docker Hardened Images 自定义
---

# docker dhi customization

**描述：** 管理 Docker Hardened Images 自定义

**别名：** `docker dhi c`, `docker dhi custo`

## 描述

用于列出、创建、编辑和删除 Docker Hardened Images 自定义的命令


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--org` |  | Docker Hub 组织（覆盖配置） |

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker dhi customization build`](/reference/cli/docker/dhi/customization/build/) | 管理自定义构建 |
| [`docker dhi customization create`](/reference/cli/docker/dhi/customization/create) | 从 YAML 文件创建新的自定义 |
| [`docker dhi customization delete`](/reference/cli/docker/dhi/customization/delete) | 删除一个或多个自定义 |
| [`docker dhi customization edit`](/reference/cli/docker/dhi/customization/edit) | 从 YAML 文件编辑现有的自定义 |
| [`docker dhi customization get`](/reference/cli/docker/dhi/customization/get) | 获取特定自定义的详细信息 |
| [`docker dhi customization list`](/reference/cli/docker/dhi/customization/list) | 列出所有自定义 |
| [`docker dhi customization prepare`](/reference/cli/docker/dhi/customization/prepare) | 从 DHI 基础镜像标签准备新的自定义 YAML 文件 |
