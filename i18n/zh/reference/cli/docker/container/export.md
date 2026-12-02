---
title: docker container export
description: 将容器的文件系统导出为 tar 归档
---

# docker container export

**描述：** 将容器的文件系统导出为 tar 归档

**用法：** `docker container export [OPTIONS] CONTAINER`

**别名：** `docker export`

## 描述

`docker export` 命令不导出与容器关联的卷的内容。如果卷挂载在容器中现有目录的顶部，`docker export` 将导出底层目录的内容，而不是卷的内容。

有关导出卷中数据的示例，请参阅用户指南中的[备份、恢复或迁移数据卷](/engine/storage/volumes#back-up-restore-or-migrate-data-volumes)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-o`, `--output` |  | 写入文件，而不是 STDOUT |

## 示例

以下命令产生相同的结果。

```console
$ docker export red_panda > latest.tar
```

```console
$ docker export --output="latest.tar" red_panda
```
