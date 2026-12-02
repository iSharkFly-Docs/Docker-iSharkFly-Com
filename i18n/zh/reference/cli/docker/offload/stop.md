---
title: docker offload stop
description: 停止 Docker Offload 会话
---

# docker offload stop

**描述：** 停止 Docker Offload 会话

**用法：** `docker offload stop [OPTIONS]`

## 描述

停止 Docker Offload 会话。

停止的作用以及适用的选项取决于您的命令使用的 Docker Offload 版本。这由 Docker Desktop 设置中的 **Enable Docker Offload** 决定。

当设置关闭或未显示时，您使用当前版本的 Docker Offload。停止会暂停沙盒，下一个 `docker offload create` 会恢复它。账户上的每台机器都使用同一个沙盒，因此停止会为所有机器暂停它。要删除沙盒，请改用 `docker offload rm`。`--terminate` 选项不可用。

当设置开启时，您使用 Docker Offload v1。停止会结束会话，云环境及其中的所有内容都会被移除。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--terminate` |  | 终止远程租约。仅限 Docker Offload v1 |
