---
title: docker container diff
description: 检查容器文件系统上文件或目录的更改
---

# docker container diff

**描述：** 检查容器文件系统上文件或目录的更改

**用法：** `docker container diff CONTAINER`

**别名：** `docker diff`

## 描述

列出容器文件系统中自容器创建以来更改的文件和目录。跟踪三种不同类型的更改：

| 符号 | 描述                     |
|--------|---------------------------------|
| `A`    | 添加了文件或目录   |
| `D`    | 删除了文件或目录 |
| `C`    | 更改了文件或目录 |

您可以使用完整或缩短的容器 ID 或使用 `docker run --name` 选项设置的容器名称。

## 示例

检查 `nginx` 容器的更改：

```console
$ docker diff 1fdfd1f54c1b

C /dev
C /dev/console
C /dev/core
C /dev/stdout
C /dev/fd
C /dev/ptmx
C /dev/stderr
C /dev/stdin
C /run
A /run/nginx.pid
C /var/lib/nginx/tmp
A /var/lib/nginx/tmp/client_body
A /var/lib/nginx/tmp/fastcgi
A /var/lib/nginx/tmp/proxy
A /var/lib/nginx/tmp/scgi
A /var/lib/nginx/tmp/uwsgi
C /var/log/nginx
A /var/log/nginx/access.log
A /var/log/nginx/error.log
```
