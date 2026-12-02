---
title: docker compose up
description: 创建并启动容器
---

# docker compose up

**描述：** 创建并启动容器

**用法：** `docker compose up [OPTIONS] [SERVICE...]`

## 描述

构建、（重新）创建、启动并附加到服务的容器。

除非服务已经在运行，否则此命令还会启动任何链接的服务。

`docker compose up` 命令聚合每个容器的输出（就像 `docker compose logs --follow` 所做的那样）。
可以选择使用 `--attach` 标志附加到服务子集，或使用 `--no-attach` 排除某些服务，
以防止输出被某些冗长的服务淹没。

当命令退出时，所有容器都会停止。运行 `docker compose up --detach` 会在后台启动容器并使它们保持运行。
使用 `--wait`，命令会在服务运行或健康后退出，并使它们保持运行。

如果服务存在现有容器，并且在创建容器后更改了服务的配置或镜像，
`docker compose up` 会通过停止和重新创建容器来获取更改（保留挂载的卷）。
要阻止 Compose 获取更改，请使用 `--no-recreate` 标志。

如果您想强制 Compose 停止并重新创建所有容器，请使用 `--force-recreate` 标志。

如果进程遇到错误，此命令的退出代码为 `1`。
如果进程使用 `SIGINT`（ctrl + C）或 `SIGTERM` 中断，容器会停止，退出代码为 `0`。

### 预启动钩子失败

当 `pre_start` 生命周期钩子以非零代码退出时，Compose 会停止服务启动并保留
钩子的容器，以便您可以检查出了什么问题：

```console
$ docker ps -a --filter label=com.docker.compose.hook=pre_start
$ docker logs <container-id>
```

在下一次 `compose up` 时，同一服务的任何保留的钩子容器都会在钩子再次运行之前自动清理。
运行 `compose down` 也会删除它们。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--abort-on-container-exit` |  | 如果任何容器停止，则停止所有容器。与 -d 不兼容 |
| `--abort-on-container-failure` |  | 如果任何容器以失败退出，则停止所有容器。与 -d 不兼容 |
| `--always-recreate-deps` |  | 重新创建依赖容器。与 --no-recreate 不兼容。 |
| `--attach` |  | 限制附加到指定的服务。与 --attach-dependencies 不兼容。 |
| `--attach-dependencies` |  | 自动附加到依赖服务的日志输出 |
| `--build` |  | 在启动容器之前构建镜像 |
| `-d`, `--detach` |  | 分离模式：在后台运行容器 |
| `--exit-code-from` |  | 返回所选服务容器的退出代码。暗示 --abort-on-container-exit |
| `--force-recreate` |  | 即使配置和镜像没有更改，也重新创建容器 |
| `--menu` |  | 在附加运行时启用交互式快捷方式。与 --detach 不兼容。也可以通过设置 COMPOSE_MENU 环境变量启用/禁用。 |
| `--no-attach` |  | 不附加（流日志）到指定的服务 |
| `--no-build` |  | 不构建镜像，即使它是策略 |
| `--no-color` |  | 产生单色输出 |
| `--no-deps` |  | 不启动链接的服务 |
| `--no-log-prefix` |  | 不在日志中打印前缀 |
| `--no-recreate` |  | 如果容器已经存在，不要重新创建它们。与 --force-recreate 不兼容。 |
| `--no-start` |  | 创建服务后不启动它们 |
| `--pull` | `policy` | 运行前拉取镜像（"always"\|"missing"\|"never"） |
| `--quiet-build` |  | 抑制构建输出 |
| `--quiet-pull` |  | 拉取时不打印进度信息 |
| `--remove-orphans` |  | 删除 Compose 文件中未定义的服务的容器 |
| `-V`, `--renew-anon-volumes` |  | 重新创建匿名卷，而不是从先前容器中检索数据 |
| `--scale` |  | 将 SERVICE 扩展到 NUM 个实例。如果存在，则覆盖 Compose 文件中的 `scale` 设置。 |
| `-t`, `--timeout` |  | 附加时或容器已经在运行时用于容器关闭的超时时间（秒） |
| `--timestamps` |  | 显示时间戳 |
| `--wait` |  | 等待服务处于运行中\|健康状态，流式传输它们的日志，除非设置了 --detach |
| `--wait-timeout` |  | 等待项目处于运行中\|健康状态的最大持续时间（秒） |
| `-w`, `--watch` |  | 监视源代码并在文件更新时重建/刷新容器。 |
| `-y`, `--yes` |  | 对所有提示假设"是"作为答案并以非交互方式运行 |
