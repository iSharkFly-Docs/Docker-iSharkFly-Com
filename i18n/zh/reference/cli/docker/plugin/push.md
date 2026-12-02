---
title: docker plugin push
description: 将插件推送到注册表
---

# docker plugin push

**描述:** 将插件推送到注册表

**用法:** `docker plugin push [OPTIONS] PLUGIN[:TAG]`

## 描述

使用 `docker plugin create` 创建插件并准备好分发后,使用 `docker plugin push` 将镜像分享到 Docker Hub 或自托管注册表。

注册表凭据由 [docker login](/reference/cli/docker/login) 管理。

## 示例

以下示例展示了如何推送示例 `user/plugin` 插件。

```console
$ docker plugin ls

ID             NAME                    DESCRIPTION                  ENABLED
69553ca1d456   user/plugin:latest      A sample plugin for Docker   false

$ docker plugin push user/plugin
```
