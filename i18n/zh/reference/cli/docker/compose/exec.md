---
title: docker compose exec
description: 在运行的容器中执行命令
---

# docker compose exec

**描述：** 在运行的容器中执行命令

**用法：** `docker compose exec [OPTIONS] SERVICE COMMAND [ARGS...]`

## 描述

这相当于 `docker exec` 针对 Compose 服务。

使用此子命令，您可以在服务中运行任意命令。默认情况下命令会分配一个 TTY，因此您可以使用 `docker compose exec web sh` 之类的命令来获取交互式提示。

默认情况下，Compose 将以交互模式进入容器并分配 TTY，而等效的 `docker exec` 命令需要传递 `--interactive --tty` 标志才能获得相同的行为。Compose 也支持这两个标志，以便在命令之间提供平滑的迁移，只要它们默认情况下是无操作的。尽管如此，`interactive` 可用于强制禁用交互模式（`--interactive=false`），通常在脚本内部使用 `docker compose exec` 命令时。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--detach` |  | 分离模式：在后台运行命令 |
| `-e`, `--env` |  | 设置环境变量 |
| `--index` |  | 如果服务有多个副本，指定容器的索引 |
| `-T`, `--no-tty` | `true` | 禁用伪 TTY 分配。默认情况下 'docker compose exec' 会分配一个 TTY。 |
| `--privileged` |  | 为进程授予扩展权限 |
| `-u`, `--user` |  | 以此用户身份运行命令 |
| `-w`, `--workdir` |  | 此命令的工作目录路径 |
