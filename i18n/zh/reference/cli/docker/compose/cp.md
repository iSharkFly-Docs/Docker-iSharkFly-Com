---
title: docker compose cp
description: 在服务容器和本地文件系统之间复制文件/文件夹
---

# docker compose cp

**描述：** 在服务容器和本地文件系统之间复制文件/文件夹

**用法：** `docker compose cp [OPTIONS] SERVICE:SRC_PATH DEST_PATH|-
	docker compose cp [OPTIONS] SRC_PATH|- SERVICE:DEST_PATH`

## 描述

在服务容器和本地文件系统之间复制文件/文件夹

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 包括由 run 命令创建的容器 |
| `-a`, `--archive` |  | 归档模式（复制所有 uid/gid 信息） |
| `-L`, `--follow-link` |  | 始终跟随 SRC_PATH 中的符号链接 |
| `--index` |  | 如果服务有多个副本，指定容器的索引 |
