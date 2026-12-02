---
title: docker plugin create
description: 从 rootfs 和配置创建插件。插件数据目录必须包含 config.json 和 rootfs 目录。
---

# docker plugin create

**描述:** 从 rootfs 和配置创建插件。插件数据目录必须包含 config.json 和 rootfs 目录。


**用法:** `docker plugin create [OPTIONS] PLUGIN PLUGIN-DATA-DIR`

## 描述

创建插件。在创建插件之前,需要准备插件的根文件系统以及 [config.json](/engine/extend/config)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--compress` |  | 使用 gzip 压缩上下文 |

## 示例

以下示例展示了如何创建一个示例 `plugin` 插件。

```console
$ ls -ls /home/pluginDir

total 4
4 -rw-r--r--  1 root root 431 Nov  7 01:40 config.json
0 drwxr-xr-x 19 root root 420 Nov  7 01:40 rootfs

$ docker plugin create plugin /home/pluginDir

plugin

$ docker plugin ls

ID              NAME            DESCRIPTION                  ENABLED
672d8144ec02    plugin:latest   A sample plugin for Docker   false
```

随后可以启用该插件供本地使用,或将其推送到公共注册表。
