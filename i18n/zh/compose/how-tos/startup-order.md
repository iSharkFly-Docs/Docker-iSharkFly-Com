---
title: 在 Compose 中控制启动和关闭顺序
description: 了解如何使用 depends_on 和 healthchecks 管理 Docker Compose 中的服务启动和关闭顺序。
---

# 在 Compose 中控制启动和关闭顺序

您可以使用 [depends_on](/reference/compose-file/workload-spec#depends_on) 属性控制服务启动和关闭的顺序。Compose 始终按依赖顺序启动和停止容器，其中依赖关系由 `depends_on`、`links`、`volumes_from` 和 `network_mode: "service:..."` 确定。

例如，如果您的应用程序需要访问数据库，并且两个服务都使用 `docker compose up` 启动，则有可能会失败，因为应用程序服务可能在数据库服务之前启动，并且找不到能够处理其 SQL 语句的数据库。

## 控制启动

在启动时，Compose 不会等到容器"就绪"，只会等到它正在运行。如果例如您有一个关系数据库系统需要在能够处理传入连接之前启动其自己的服务，这可能会导致问题。

检测服务就绪状态的解决方案是使用 `condition` 属性，并配合以下选项之一：

- `service_started`
- `service_healthy`。这指定在启动依赖服务之前，依赖项预期为"健康"状态，该状态通过 `healthcheck` 定义。
- `service_completed_successfully`。这指定在启动依赖服务之前，依赖项预期运行到成功完成。

## 示例

```yaml
services:
  web:
    build: .
    depends_on:
      db:
        condition: service_healthy
        restart: true
      redis:
        condition: service_started
  redis:
    image: redis
  db:
    image: postgres:18
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 10s
      retries: 5
      start_period: 30s
      timeout: 10s
```

Compose 按依赖顺序创建服务。在 `web` 之前创建 `db` 和 `redis`。

Compose 等待标记为 `service_healthy` 的依赖项上的健康检查通过。在创建 `web` 之前，`db` 预期为"健康"（如 `healthcheck` 所示）。

`restart: true` 确保如果 `db` 由于显式 Compose 操作（例如 `docker compose restart`）而更新或重新启动，`web` 服务也会自动重新启动，确保它正确地重新建立连接或依赖关系。

`db` 服务的健康检查使用 `pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}` 命令检查 PostgreSQL 数据库是否就绪。该服务每 10 秒重试一次，最多重试 5 次。

Compose 也按依赖顺序删除服务。`web` 在 `db` 和 `redis` 之前删除。

## 参考信息

- [`depends_on`](/reference/compose-file/workload-spec#depends_on)
- [`healthcheck`](/reference/compose-file/workload-spec#healthcheck)
