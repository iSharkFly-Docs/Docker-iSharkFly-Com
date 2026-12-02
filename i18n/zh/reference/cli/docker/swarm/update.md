---
title: docker swarm update
description: 更新 Swarm
---

# docker swarm update

**描述：** 更新 Swarm

**用法：** `docker swarm update [OPTIONS]`

**编排器：** Swarm

## 描述

使用新的参数值更新 Swarm。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--autolock` |  | 更改管理节点自动锁定设置（true\|false） |
| `--cert-expiry` | `2160h0m0s` | 节点证书的有效期（ns\|us\|ms\|s\|m\|h） |
| `--dispatcher-heartbeat` | `5s` | 调度器心跳周期（ns\|us\|ms\|s\|m\|h） |
| `--external-ca` |  | 一个或多个证书签名端点的规范 |
| `--max-snapshots` |  | API 1.25+ 要保留的额外 Raft 快照数量 |
| `--snapshot-interval` | `10000` | API 1.25+ Raft 快照之间的日志条目数 |
| `--task-history-limit` | `5` | 任务历史记录保留限制 |

## 示例

```console
$ docker swarm update --cert-expiry 720h
```
