---
title: 关于 Docker Compose 的常见问题
description: Docker Compose 常见问题的答案，包括 v1 与 v2、命令、关闭行为和开发设置。
---

# 关于 Docker Compose 的常见问题

### `docker compose` 和 `docker-compose` 有什么区别

Docker Compose 命令行工具的第一版于 2014 年首次发布。它使用 Python 编写，使用 `docker-compose` 命令调用。通常，Compose v1 项目在 `compose.yaml` 文件中包含一个顶级 version 元素，值范围从 2.0 到 3.8，这些值指的是特定的文件格式。

Docker Compose 命令行工具的第二版于 2020 年发布，使用 Go 编写，使用 `docker compose` 命令调用。Compose v2 会忽略 compose.yaml 文件中的 version 顶级元素。

Compose v5 于 2025 年发布，使用相同的 `docker compose` 命令，在功能上与 Compose v2 完全相同。它的主要区别在于引入了官方的 [Go SDK](/compose/compose-sdk)。

更多信息，请参阅 [Compose 的历史和发展](/compose/intro/history)。

### `up`、`run` 和 `start` 有什么区别？

通常，您需要使用 `docker compose up`。使用 `up` 来启动或重启 `compose.yaml` 中定义的所有服务。在默认的"附加"模式下，您可以看到所有容器的所有日志。在"分离"模式（`-d`）下，Compose 在启动容器后退出，但容器继续在后台运行。

`docker compose run` 命令用于运行"一次性"或"临时"任务。它需要您要运行的服务名称，并且只启动运行服务所依赖的服务的容器。使用 `run` 来运行测试或执行管理任务，例如从数据卷容器中删除或添加数据。`run` 命令的行为类似于 `docker run -ti`，它会打开一个交互式终端到容器，并返回与容器中进程的退出状态匹配的退出状态。

`docker compose start` 命令仅用于重启以前创建但已停止的容器。它从不创建新容器。

### 为什么我的服务需要 10 秒才能重新创建或停止？

`docker compose stop` 命令尝试通过发送 `SIGTERM` 信号来停止容器。然后它会等待 [默认超时时间 10 秒](/reference/cli/docker/compose/stop)。超时后，会向容器发送 `SIGKILL` 信号以强制终止它。如果您正在等待此超时，这意味着您的容器在收到 `SIGTERM` 信号时没有关闭。

关于容器中 [进程处理信号](https://medium.com/@gchudnov/trapping-signals-in-docker-containers-7a57fdda7d86) 的问题已经有很多文章讨论过。

要解决此问题，请尝试以下方法：

- 确保在 Dockerfile 中使用 `CMD` 和 `ENTRYPOINT` 的 exec 形式。

  例如，使用 `["program", "arg1", "arg2"]` 而不是 `"program arg1 arg2"`。使用字符串形式会导致 Docker 使用 `bash` 运行您的进程，而 bash 不能正确处理信号。Compose 始终使用 JSON 形式，因此如果您在 Compose 文件中覆盖命令或入口点，则无需担心。

- 如果可以，修改您正在运行的应用程序，为 `SIGTERM` 添加显式的信号处理程序。

- 将 `stop_signal` 设置为应用程序知道如何处理的信号：

  ```yaml
  services:
    web:
      build: .
      stop_signal: SIGINT
  ```

- 如果您无法修改应用程序，可以使用轻量级的 init 系统（如 [s6](https://skarnet.org/software/s6/)）或信号代理（如 [dumb-init](https://github.com/Yelp/dumb-init) 或 [tini](https://github.com/krallin/tini)）来包装应用程序。这些包装器都可以正确处理 `SIGTERM`。

### 如何在同一主机上运行 Compose 文件的多个副本？

Compose 使用项目名称为项目的所有容器和其他资源创建唯一标识符。要运行项目的多个副本，请使用 `-p` 命令行选项或 [`COMPOSE_PROJECT_NAME` 环境变量](/compose/how-tos/environment-variables/envvars#compose_project_name) 设置自定义项目名称。

### 我可以使用 JSON 而不是 YAML 作为我的 Compose 文件吗？

可以。[YAML 是 JSON 的超集](https://stackoverflow.com/a/1729545/444646)，因此任何 JSON 文件都应该是有效的 YAML。要在 Compose 中使用 JSON 文件，请指定要使用的文件名，例如：

```console
$ docker compose -f compose.json up
```

### 我应该使用 `COPY`/`ADD` 还是数据卷来包含我的代码？

您可以使用 `Dockerfile` 中的 `COPY` 或 `ADD` 指令将代码添加到镜像中。如果您需要将代码与 Docker 镜像一起重新定位，例如将代码发送到另一个环境（生产、CI 等）时，这很有用。

如果您想对代码进行更改并立即看到它们的反映，请使用 `volume`，例如当您正在开发代码并且您的服务器支持热代码重载或实时重载时。

在某些情况下，您可能想同时使用两者。您可以使用 `COPY` 让镜像包含代码，并在 Compose 文件中使用 `volume` 在开发期间从主机包含代码。数据卷会覆盖镜像的目录内容。
