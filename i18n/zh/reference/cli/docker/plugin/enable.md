---
title: docker plugin enable
description: 启用插件
---

# docker plugin enable

**描述:** 启用插件

**用法:** `docker plugin enable [OPTIONS] PLUGIN`

## 描述

启用插件。插件必须已安装才能被启用,请参阅 [`docker plugin install`](/reference/cli/docker/plugin/install)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--timeout` | `30` | HTTP 客户端超时时间(秒) |

## 示例

以下示例显示 `sample-volume-plugin` 插件已安装但处于禁用状态:

```console
$ docker plugin ls

ID            NAME                                    DESCRIPTION                ENABLED
69553ca1d123  tiborvass/sample-volume-plugin:latest   A test plugin for Docker   false
```

要启用该插件,请使用以下命令:

```console
$ docker plugin enable tiborvass/sample-volume-plugin

tiborvass/sample-volume-plugin

$ docker plugin ls

ID            NAME                                    DESCRIPTION                ENABLED
69553ca1d123  tiborvass/sample-volume-plugin:latest   A test plugin for Docker   true
```
