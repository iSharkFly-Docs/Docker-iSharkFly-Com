---
title: Docker Compose 中的环境变量优先级
description: 场景概述，说明如何在 Compose 中解析环境变量
---

# Docker Compose 中的环境变量优先级

当在多个源中设置相同的环境变量时，Docker Compose 遵循优先级规则来确定容器环境中该变量的值。

本页面解释了当在多个位置定义环境变量时，Docker Compose 如何确定环境变量的最终值。

优先级顺序（从高到低）如下：
1. 在 CLI 中[使用 `docker compose run -e` 设置](/compose/how-tos/environment-variables/set-environment-variables#set-environment-variables-with-docker-compose-run---env)。
2. 使用 `environment` 或 `env_file` 属性设置，但值从您的 [shell](/compose/how-tos/environment-variables/variable-interpolation#substitute-from-the-shell) 或环境文件插值而来（默认的 [`.env` 文件](/compose/how-tos/environment-variables/variable-interpolation#env-file)，或在 CLI 中使用 [`--env-file` 参数](/compose/how-tos/environment-variables/variable-interpolation#substitute-with---env-file)）。
3. 在 Compose 文件中仅使用 [`environment` 属性](/compose/how-tos/environment-variables/set-environment-variables#use-the-environment-attribute)设置。
4. 在 Compose 文件中使用 [`env_file` 属性](/compose/how-tos/environment-variables/set-environment-variables#use-the-env_file-attribute)。
5. 在容器镜像的 [ENV 指令](/reference/dockerfile#env)中设置。
   只有在 `environment`、`env_file` 或 `run --env` 没有 Docker Compose 条目时，`Dockerfile` 中的任何 `ARG` 或 `ENV` 设置才会生效。

> [!NOTE] 
> 
> 当未设置 `--env-file` 时，Compose 可能会加载最多两个 `.env` 文件。
> 它首先从项目目录加载一个（由 `--project-directory` 确定，如果设置了的话，
> 否则为第一个 `-f`/`--file` Compose 文件的目录，否则为 `PWD`）。
> 如果该文件将 `COMPOSE_FILE` 设置为不同目录中的路径，Compose 会从该目录加载
> 第二个具有较低优先级的 `.env` 文件。有关更多信息，请参阅
> [本地 `.env` 文件与项目目录 `.env` 文件](/compose/how-tos/environment-variables/variable-interpolation#local-env-file-versus-project-directory-env-file)。

## 简单示例

在以下示例中，`.env` 文件和 Compose 文件中的 `environment` 属性为同一环境变量设置了不同的值：

```console
$ cat ./webapp.env
NODE_ENV=test

$ cat compose.yaml
services:
  webapp:
    image: 'webapp'
    env_file:
     - ./webapp.env
    environment:
     - NODE_ENV=production
```

使用 `environment` 属性定义的环境变量优先。

```console
$ docker compose run webapp env | grep NODE_ENV
NODE_ENV=production
```

## 高级示例 

下表以 `VALUE` 为例，这是一个定义镜像版本的环境变量。

### 表格工作原理

每一列代表一个可以设置值或替换 `VALUE` 值的上下文。

列 `Host OS environment` 和 `.env` 文件仅用于说明目的。实际上，它们本身不会导致容器中的变量，但与 `environment` 或 `env_file` 属性结合使用时会。

每一行代表设置、替换或两者兼有的 `VALUE` 的上下文组合。**Result** 列指示每个场景中 `VALUE` 的最终值。

|  # |  `docker compose run`  |  `environment` 属性  |  `env_file` 属性  |  镜像 `ENV` |  `主机 OS` 环境  |  `.env` 文件      |   结果  |
|:--:|:----------------:|:-------------------------------:|:----------------------:|:------------:|:-----------------------:|:-----------------:|:----------:|
|  1 |   -              |   -                             |   -                    |   -          |  `VALUE=1.4`            |  `VALUE=1.3`      | -               |
|  2 |   -              |   -                             |  `VALUE=1.6`           |  `VALUE=1.5` |  `VALUE=1.4`            |   -               |**`VALUE=1.6`**  |
|  3 |   -              |  `VALUE=1.7`                    |   -                    |  `VALUE=1.5` |  `VALUE=1.4`            |   -               |**`VALUE=1.7`**  |
|  4 |   -              |   -                             |   -                    |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.5`**  |
|  5 |`--env VALUE=1.8` |   -                             |   -                    |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.8`**  |
|  6 |`--env VALUE`     |   -                             |   -                    |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.4`**  |
|  7 |`--env VALUE`     |   -                             |   -                    |  `VALUE=1.5` |   -                     |  `VALUE=1.3`      |**`VALUE=1.3`**  |
|  8 |   -              |   -                             |   `VALUE`              |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.4`**  |
|  9 |   -              |   -                             |   `VALUE`              |  `VALUE=1.5` |   -                     |  `VALUE=1.3`      |**`VALUE=1.3`**  |
| 10 |   -              |  `VALUE`                        |   -                    |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.4`**  |
| 11 |   -              |  `VALUE`                        |   -                    |  `VALUE=1.5` |  -                      |  `VALUE=1.3`      |**`VALUE=1.3`**  |
| 12 |`--env VALUE`     |  `VALUE=1.7`                    |   -                    |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.4`**  |
| 13 |`--env VALUE=1.8` |  `VALUE=1.7`                    |   -                    |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.8`**  |
| 14 |`--env VALUE=1.8` |   -                             |  `VALUE=1.6`           |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.8`**  |
| 15 |`--env VALUE=1.8` |  `VALUE=1.7`                    |  `VALUE=1.6`           |  `VALUE=1.5` |  `VALUE=1.4`            |  `VALUE=1.3`      |**`VALUE=1.8`**  |

### 理解优先级结果

结果 1：本地环境优先，但 Compose 文件未设置为在容器内复制此变量，因此未设置此类变量。

结果 2：Compose 文件中的 `env_file` 属性为 `VALUE` 定义了显式值，因此相应地设置了容器环境。

结果 3：Compose 文件中的 `environment` 属性为 `VALUE` 定义了显式值，因此相应地设置了容器环境。

结果 4：镜像的 `ENV` 指令声明了变量 `VALUE`，由于 Compose 文件未设置为覆盖此值，因此此变量由镜像定义。

结果 5：`docker compose run` 命令的 `--env` 标志设置了显式值，并覆盖镜像设置的值。

结果 6：`docker compose run` 命令的 `--env` 标志设置为从环境复制值。主机 OS 值优先并复制到容器的环境中。

结果 7：`docker compose run` 命令的 `--env` 标志设置为从环境复制值。从 `.env` 文件中选择值来定义容器的环境。

结果 8：Compose 文件中的 `env_file` 属性设置为从本地环境复制 `VALUE`。主机 OS 值优先并复制到容器的环境中。

结果 9：Compose 文件中的 `env_file` 属性设置为从本地环境复制 `VALUE`。从 `.env` 文件中选择值来定义容器的环境。

结果 10：Compose 文件中的 `environment` 属性设置为从本地环境复制 `VALUE`。主机 OS 值优先并复制到容器的环境中。

结果 11：Compose 文件中的 `environment` 属性设置为从本地环境复制 `VALUE`。从 `.env` 文件中选择值来定义容器的环境。

结果 12：`--env` 标志的优先级高于 `environment` 和 `env_file` 属性，并设置为从本地环境复制 `VALUE`。主机 OS 值优先并复制到容器的环境中。

结果 13 至 15：`--env` 标志的优先级高于 `environment` 和 `env_file` 属性，因此设置该值。

## 下一步

- [在 Compose 中设置环境变量](/compose/how-tos/environment-variables/set-environment-variables)
- [在 Compose 文件中使用变量插值](/compose/how-tos/environment-variables/variable-interpolation)
