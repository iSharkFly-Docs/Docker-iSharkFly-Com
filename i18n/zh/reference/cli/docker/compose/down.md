---
title: docker compose down
description: 停止并删除容器、网络
---

# docker compose down

**描述：** 停止并删除容器、网络

**用法：** `docker compose down [OPTIONS] [SERVICES]`

## 描述

停止容器并删除由 `up` 创建的容器、网络、卷和镜像。

默认情况下，仅删除以下内容：

- Compose 文件中定义的服务的容器。
- Compose 文件的 networks 部分中定义的网络。
- 默认网络（如果使用）。

定义为外部的网络和卷永远不会被删除。

默认情况下不删除匿名卷。但是，由于它们没有稳定的名称，因此不会通过后续的 `up` 自动挂载。对于需要在更新之间保留的数据，请使用显式路径作为绑定挂载或命名卷。

### 预启动钩子容器

当 `pre_start` 生命周期钩子失败时，Compose 会保留其容器以进行事后检查，而不是立即删除它。`compose down` 会自动删除这些保留的钩子容器作为拆除的一部分，因此它们不会随时间累积。

要在运行 `down` 之前列出保留的钩子容器：

```console
$ docker ps -a --filter label=com.docker.compose.hook=pre_start
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--remove-orphans` |  | 删除 Compose 文件中未定义的服务的容器 |
| `--rmi` |  | 删除服务使用的镜像。"local" 仅删除没有自定义标签的镜像（"local"\|"all"） |
| `-t`, `--timeout` |  | 以秒为单位指定关闭超时 |
| `-v`, `--volumes` |  | 删除 Compose 文件的 "volumes" 部分中声明的命名卷和附加到容器的匿名卷 |
