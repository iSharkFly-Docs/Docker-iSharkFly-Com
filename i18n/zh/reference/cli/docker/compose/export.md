---
title: docker compose export
description: 将服务容器的文件系统导出为 tar 归档文件
---

# docker compose export

**描述：** 将服务容器的文件系统导出为 tar 归档文件

**用法：** `docker compose export [OPTIONS] SERVICE`

## 描述

将服务容器的文件系统导出为 tar 归档文件

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--index` |  | 如果服务有多个副本，指定容器的索引。 |
| `-o`, `--output` |  | 写入文件，而不是 STDOUT |
