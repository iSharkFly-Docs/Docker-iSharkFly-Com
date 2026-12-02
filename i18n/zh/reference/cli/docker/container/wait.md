---
title: docker container wait
description: "阻塞直到一个或多个容器停止，然后打印它们的退出代码"
---

# docker container wait

**描述：** 阻塞直到一个或多个容器停止，然后打印它们的退出代码

**用法：** `docker container wait CONTAINER [CONTAINER...]`

**别名：** `docker wait`

## 描述

阻塞直到一个或多个容器停止，然后打印它们的退出代码

## 示例

在后台启动一个容器。

```console
$ docker run -dit --name=my_container ubuntu bash
```

运行 `docker wait`，它应该会阻塞直到容器退出。

```console
$ docker wait my_container
```

在另一个终端中，停止第一个容器。上面的 `docker wait` 命令返回退出代码。

```console
$ docker stop my_container
```

这是上面相同的 `docker wait` 命令，但现在它退出了，返回 `0`。

```console
$ docker wait my_container

0
```
