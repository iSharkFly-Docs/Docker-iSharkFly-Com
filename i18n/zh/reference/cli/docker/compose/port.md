---
title: docker compose port
description: 列出端口映射或打印服务的特定映射的公共端口
---

# docker compose port

**描述：** 列出端口映射或打印服务的特定映射的公共端口


**用法：** `docker compose port [OPTIONS] SERVICE [PRIVATE_PORT]`

## 描述

列出端口映射或打印服务的特定映射的公共端口


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--index` |  | 如果服务有多个副本，指定容器的索引 |
| `--protocol` | `tcp` | tcp 或 udp |
