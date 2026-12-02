---
title: # docker mcp profile push

**描述**：将配置文件推送到 Docker Hub

**用法**：`docker mcp profile push <profile-name>`

**别名**：`docker mcp profile push`

此命令将本地 MCP 配置文件推送到 Docker Hub，使其可以在其他机器上使用或与团队成员共享。

## 示例

将名为 "my-profile" 的配置文件推送到 Docker Hub：

```console
$ docker mcp profile push my-profile
```
description: 推送配置文件到 OCI 仓库
---

# docker mcp profile push

**描述：** 将配置文件推送到 OCI 镜像仓库

**用法：** `docker mcp profile push <profile-id> <oci-reference>`

## 描述

将配置文件推送到 OCI 镜像仓库