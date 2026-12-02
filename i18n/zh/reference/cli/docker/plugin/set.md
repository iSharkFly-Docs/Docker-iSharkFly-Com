---
title: docker plugin set
description: 更改插件的设置
---

# docker plugin set

**描述:** 更改插件的设置

**用法:** `docker plugin set PLUGIN KEY=VALUE [KEY=VALUE...]`

## 描述

更改插件的设置。插件必须处于禁用状态。

当前支持的设置有:
 * env 变量
 * 挂载源
 * 设备路径
 * args

## 示例

### 更改环境变量

以下示例更改 `sample-volume-plugin` 插件上的环境变量 `DEBUG`。

```console
$ docker plugin inspect -f {{.Settings.Env}} tiborvass/sample-volume-plugin
[DEBUG=0]

$ docker plugin set tiborvass/sample-volume-plugin DEBUG=1

$ docker plugin inspect -f {{.Settings.Env}} tiborvass/sample-volume-plugin
[DEBUG=1]
```

### 更改挂载源

以下示例更改 `myplugin` 插件上 `mymount` 挂载的源。

```console
$ docker plugin inspect -f '{{with $mount := index .Settings.Mounts 0}}{{$mount.Source}}{{end}}' myplugin
/foo

$ docker plugins set myplugin mymount.source=/bar

$ docker plugin inspect -f '{{with $mount := index .Settings.Mounts 0}}{{$mount.Source}}{{end}}' myplugin
/bar
```

> [!NOTE]
> 由于 `mymount` 中只有 `source` 是可设置的,
> `docker plugins set mymount=/bar myplugin` 也同样有效。

### 更改设备路径

以下示例更改 `myplugin` 插件上 `mydevice` 设备的路径。

```console
$ docker plugin inspect -f '{{with $device := index .Settings.Devices 0}}{{$device.Path}}{{end}}' myplugin

/dev/foo

$ docker plugins set myplugin mydevice.path=/dev/bar

$ docker plugin inspect -f '{{with $device := index .Settings.Devices 0}}{{$device.Path}}{{end}}' myplugin

/dev/bar
```

> [!NOTE]
> 由于 `mydevice` 中只有 `path` 是可设置的,
> `docker plugins set mydevice=/dev/bar myplugin` 也同样有效。

### 更改参数源

以下示例更改 `myplugin` 插件上 args 的值。

```console
$ docker plugin inspect -f '{{.Settings.Args}}' myplugin

["foo", "bar"]

$ docker plugins set myplugin myargs="foo bar baz"

$ docker plugin inspect -f '{{.Settings.Args}}' myplugin

["foo", "bar", "baz"]
```
