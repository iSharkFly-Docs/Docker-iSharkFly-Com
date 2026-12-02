---
title: docker volume inspect
description: 显示一个或多个卷的详细信息
---

# docker volume inspect

**描述：** 显示一个或多个卷的详细信息

**用法：** `docker volume inspect [OPTIONS] VOLUME [VOLUME...]`

## 描述

返回有关卷的信息。默认情况下，此命令在 JSON 数组中呈现所有结果。您可以指定备用格式来为每个结果执行给定的模板。Go 的 [text/template](https://pkg.go.dev/text/template) 包描述了格式的所有详细信息。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--format` |  | 使用自定义模板格式化输出：<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |

## 示例

```console
$ docker volume create myvolume

myvolume
```

使用 `docker volume inspect` 命令检查卷的配置：

```console
$ docker volume inspect myvolume
```

输出为 JSON 格式，例如：

```json
[
  {
    "CreatedAt": "2020-04-19T11:00:21Z",
    "Driver": "local",
    "Labels": {},
    "Mountpoint": "/var/lib/docker/volumes/8140a838303144125b4f54653b47ede0486282c623c3551fbc7f390cdc3e9cf5/_data",
    "Name": "myvolume",
    "Options": {},
    "Scope": "local"
  }
]
```

### 格式化输出 (--format) {#format}

使用 `--format` 标志使用 Go 模板格式化输出，例如，要打印 `Mountpoint` 属性：

```console
$ docker volume inspect --format '{{ .Mountpoint }}' myvolume

/var/lib/docker/volumes/myvolume/_data
```
