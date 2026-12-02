---
title: docker plugin rm
description: 删除一个或多个插件
---

# docker plugin rm

**描述:** 删除一个或多个插件

**用法:** `docker plugin rm [OPTIONS] PLUGIN [PLUGIN...]`

**别名:** `docker plugin remove`

## 描述

删除插件。如果插件已启用,则无法删除它,必须先使用 [`docker plugin disable`](/reference/cli/docker/plugin/disable) 禁用插件,然后再删除它,或者使用 `--force`。不建议使用 `--force`,因为它可能会影响正在使用该插件的运行容器的功能。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 强制删除活动插件 |

## 示例

以下示例禁用并删除 `sample-volume-plugin:latest` 插件:

```console
$ docker plugin disable tiborvass/sample-volume-plugin

tiborvass/sample-volume-plugin

$ docker plugin rm tiborvass/sample-volume-plugin:latest

tiborvass/sample-volume-plugin
```
