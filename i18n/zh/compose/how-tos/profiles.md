---
title: 在 Compose 中使用配置文件
description: 如何在 Docker Compose 中使用配置文件
---

# 在 Compose 中使用配置文件

配置文件（Profiles）通过选择性地激活服务，帮助您针对不同的环境或用例调整 Compose 应用程序。服务可以分配给一个或多个配置文件；未分配的服务默认启动/停止，而已分配的服务仅在其配置文件处于活动状态时才启动/停止。这种设置意味着特定的服务，例如用于调试或开发的服务，可以包含在单个 `compose.yml` 文件中，并且仅在需要时激活。

## 为服务分配配置文件

服务通过 [`profiles` 属性](/reference/compose-file/services#profiles)与配置文件关联，该属性接受一个配置文件名称数组：

```yaml
services:
  frontend:
    image: frontend
    profiles: [frontend]

  phpmyadmin:
    image: phpmyadmin
    depends_on: [db]
    profiles: [debug]

  backend:
    image: backend

  db:
    image: mysql
```

在这里，服务 `frontend` 和 `phpmyadmin` 分别分配给配置文件 `frontend` 和 `debug`，因此仅在启用其各自的配置文件时才启动。

没有 `profiles` 属性的服务始终处于启用状态。在这种情况下，运行 `docker compose up` 将只启动 `backend` 和 `db`。

有效的配置文件名称遵循正则表达式格式 `[a-zA-Z0-9][a-zA-Z0-9_.-]+`。

> [!TIP]
>
> 应用程序的核心服务不应分配 `profiles`，这样它们始终处于启用状态并自动启动。作业（Jobs）也支持 [`profiles` 属性](/reference/compose-file/jobs#profiles)，并遵循与服务相同的规则：具有 `profiles` 的作业仅在其配置文件之一处于活动状态时才处于活动状态，除非您使用 `docker compose run` 定位它。

## 启动特定配置文件

要启动特定配置文件，请提供 `--profile` [命令行选项](/reference/cli/docker/compose/)或使用 [`COMPOSE_PROFILES` 环境变量](/compose/how-tos/environment-variables/envvars#compose_profiles)：

```console
$ docker compose --profile debug up
```
```console
$ COMPOSE_PROFILES=debug docker compose up
```

这两个命令都会启动启用了 `debug` 配置文件的服务。在前面的 `compose.yaml` 文件中，这会启动服务 `db`、`backend` 和 `phpmyadmin`。

### 启动多个配置文件

您还可以启用多个配置文件，例如使用 `docker compose --profile frontend --profile debug up`，将启用配置文件 `frontend` 和 `debug`。

可以通过传递多个 `--profile` 标志或为 `COMPOSE_PROFILES` 环境变量提供逗号分隔的列表来指定多个配置文件：

```console
$ docker compose --profile frontend --profile debug up
```

```console
$ COMPOSE_PROFILES=frontend,debug docker compose up
```

如果要同时启用所有配置文件，可以运行 `docker compose --profile "*"`。

## 自动启动配置文件和依赖解析

当您在命令行上显式定位具有一个或多个已分配配置文件的服务时，无需手动启用配置文件，因为 Compose 会运行该服务，无论其配置文件是否已激活。这对于运行一次性服务或调试工具很有用。

仅启动目标服务（以及通过 `depends_on` 声明的任何依赖项）。共享相同配置文件的其他服务将不会启动，除非：
- 它们也被显式定位，或
- 使用 `--profile` 或 `COMPOSE_PROFILES` 显式启用配置文件。

当在命令行上显式定位具有已分配 `profiles` 的服务时，其配置文件将自动启动，因此您无需手动启动它们。这可用于一次性服务和调试工具。例如，考虑以下配置：

```yaml
services:
  backend:
    image: backend

  db:
    image: mysql

  db-migrations:
    image: backend
    command: myapp migrate
    depends_on:
      - db
    profiles:
      - tools
```

```sh
# 仅启动 backend 和 db（不涉及配置文件）
$ docker compose up -d

# 运行 db-migrations 服务，无需手动启用 'tools' 配置文件
$ docker compose run db-migrations
```

在此示例中，`db-migrations` 即使分配给 tools 配置文件也会运行，因为它被显式定位。`db` 服务也会自动启动，因为它列在 `depends_on` 中。

如果目标服务具有也受配置文件限制的依赖项，则必须确保这些依赖项：
 - 位于同一配置文件中
 - 单独启动
 - 未分配给任何配置文件，因此始终启用

> [!TIP]
>
> 仅使用 `docker compose run` 启动的配置文件服务，例如上面的 `db-migrations`，通常更好地表示为[作业](/compose/how-tos/jobs)。Compose 不会记录该工作在其容器被移除后是否成功，并且没有任何东西按计划运行它。作业保留带有退出代码的运行记录，Docker Engine 可以按 cron 计划触发它。作业是实验性功能。

## 停止应用程序和具有特定配置文件的服务

与启动特定配置文件一样，您可以使用 `--profile` [命令行选项](/reference/cli/docker/compose/#use--p-to-specify-a-project-name)或使用 [`COMPOSE_PROFILES` 环境变量](/compose/how-tos/environment-variables/envvars#compose_profiles)：

```console
$ docker compose --profile debug down
```
```console
$ COMPOSE_PROFILES=debug docker compose down
```

这两个命令都会停止并删除具有 `debug` 配置文件的服务和没有配置文件的服务。在以下 `compose.yaml` 文件中，这会停止服务 `db`、`backend` 和 `phpmyadmin`。

```yaml
services:
  frontend:
    image: frontend
    profiles: [frontend]

  phpmyadmin:
    image: phpmyadmin
    depends_on: [db]
    profiles: [debug]

  backend:
    image: backend

  db:
    image: mysql
```

如果您只想停止 `phpmyadmin` 服务，可以运行

```console
$ docker compose down phpmyadmin
``` 
或
```console
$ docker compose stop phpmyadmin
```

> [!NOTE]
>
> 运行 `docker compose down` 仅停止 `backend` 和 `db`。

## 参考信息

[`profiles`](/reference/compose-file/services#profiles)
