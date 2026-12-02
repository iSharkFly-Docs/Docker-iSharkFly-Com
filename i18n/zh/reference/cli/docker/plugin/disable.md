---
title: docker plugin disable
description: 禁用插件
---

# docker plugin disable

**描述:** 禁用插件

**用法:** `docker plugin disable [OPTIONS] PLUGIN`

## 描述

禁用插件。插件必须已安装才能被禁用,请参阅 [`docker plugin install`](/reference/cli/docker/plugin/install)。如果不使用 `-f` 选项,则无法禁用具有引用(例如卷、网络)的插件。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 强制禁用活动插件 |

## 示例

以下示例显示 `sample-volume-plugin` 插件已安装并启用:

```console
$ docker plugin ls

ID            NAME                                    DESCRIPTION                ENABLED
69553ca1d123  tiborvass/sample-volume-plugin:latest   A test plugin for Docker   true
```

要禁用该插件,请使用以下命令:

```console
$ docker plugin disable tiborvass/sample-volume-plugin

tiborvass/sample-volume-plugin

$ docker plugin ls

ID            NAME                                    DESCRIPTION                ENABLED
69553ca1d123  tiborvass/sample-volume-plugin:latest   A test plugin for Docker   false
```
