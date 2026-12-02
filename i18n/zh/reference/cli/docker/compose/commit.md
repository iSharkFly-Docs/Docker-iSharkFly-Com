---
title: docker compose commit
description: 从服务容器的更改创建新镜像
---

# docker compose commit

**描述：** 从服务容器的更改创建新镜像

**用法：** `docker compose commit [OPTIONS] SERVICE [REPOSITORY[:TAG]]`

## 描述

从服务容器的更改创建新镜像

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--author` |  | 作者（例如，"John Hannibal Smith <hannibal@a-team.com>"） |
| `-c`, `--change` |  | 对创建的镜像应用 Dockerfile 指令 |
| `--index` |  | 如果服务有多个副本，指定容器的索引。 |
| `-m`, `--message` |  | 提交消息 |
| `-p`, `--pause` | `true` | 提交期间暂停容器 |
