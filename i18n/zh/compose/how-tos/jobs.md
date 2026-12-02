---
title: 在 Compose 中运行作业
description: 在 Compose 文件中声明一次性和计划工作负载作为作业,按需运行或按 cron 计划运行,并检查每次运行的结果。
---

# 在 Compose 中运行作业

> **可用性:** 实验性功能  
> **需要:** Docker Compose 5.8.0 及更高版本,以及 Docker Engine [29.10.0](/engine/release-notes/29#29100) 及更高版本,并启用[作业扩展](/engine/daemon/jobs#turn-on-the-jobs-extension)

作业允许你在 Compose 文件中与服务一起声明一次性工作任务,例如数据库迁移和备份。你可以使用 `docker compose run` 按需运行作业,或者给它一个 cron 计划,让 Docker Engine 为你运行。Docker Engine 记录每次执行及其状态和退出代码。

> [!IMPORTANT]
>
> 作业是实验性功能。Compose 文件语法和作业的行为可能会在版本之间发生变化。
>
> Docker Engine 将作业作为默认关闭的扩展提供。在 Compose 文件中声明计划作业之前,你必须[启用作业扩展](/engine/daemon/jobs#turn-on-the-jobs-extension)。当扩展关闭时,`docker compose up`、`create` 和 `start` 会拒绝声明计划作业的项目。对作业执行 `docker compose run` 会回退到一次性服务并打印警告,因此 Docker Engine 不保留运行记录。

## 何时使用作业

作业是运行到完成的容器。你使用顶级 [`jobs`](/reference/compose-file/jobs) 元素定义它,具有服务的属性,加上一个 `triggers` 块来说明作业何时运行。

没有作业时,一次性工作最终会作为配置文件中的服务,你使用 `docker compose run` 启动。这种方法有两个限制:一旦容器被移除,Docker Engine 就会丢弃结果,并且工作只在你运行命令时才会运行。

作业解决了这两个问题。Docker Engine 为每次执行保留运行记录,包括退出代码,并自己评估每个计划。每夜备份在 `docker compose` 命令退出后继续触发,当你的 Compose 项目针对远程引擎时它也会继续触发。

| 功能 | 服务 | `docker compose run` | 作业 |
| ------------------------------ | ------------------- | -------------------- | ------------------------- |
| 生命周期 | 运行直到停止 | 运行到完成 | 运行到完成 |
| 容器移除后的结果 | 无 | 无 | 带退出代码的运行记录 |
| 触发方式 | `docker compose up` | 你 | 你,或 cron 计划 |

作业并不适合所有用例:

- 必须在服务启动前完成的工作,例如应用程序等待的迁移。请改用[初始化容器](/compose/how-tos/init-containers):服务的 `depends_on` 只接受其他服务,因此服务永远不能等待作业。
- 运行直到你停止它们的进程。请改用服务。

## 先决条件

- Docker Compose 5.8.0 或更高版本
- Docker Engine 29.10.0 或更高版本
- [Docker Engine 中的作业扩展](/engine/daemon/jobs#turn-on-the-jobs-extension)

要在 Docker Engine 中启用作业扩展,请将以下内容添加到 `daemon.json` 文件,然后重启守护进程:

```json
{
  "extensions": {
    "enable": ["org.mobyproject.jobs.v0"]
  }
}
```

要检查扩展是否已启用,在声明了计划作业的项目中运行 `docker compose up`。如果扩展关闭,命令会失败并显示错误,告诉你使用 `--extension-enable` 启动 `dockerd`。

## 快速入门

本快速入门将指导你运行一个 PostgreSQL 数据库和三个作业:

- `migrate` 创建并填充一个表。你按需运行它。
- `backup` 每分钟转储数据库。
- `report` 故意失败,这样你可以看到失败的运行是什么样子。

1. 创建一个带有 `backups` 目录的项目目录:

   ```console
   $ mkdir -p jobs-demo/backups
   $ cd jobs-demo
   ```

1. 创建一个 `compose.yaml` 文件:

   ```yaml
   name: jobs-demo

   x-db-env: &db-env
     DB_URL: postgresql://postgres:demo@db/shop

   services:
     db:
       image: postgres:16-alpine
       environment:
         POSTGRES_PASSWORD: demo
         POSTGRES_DB: shop
       healthcheck:
         test: ["CMD-SHELL", "pg_isready -U postgres -d shop"]
         interval: 2s
         timeout: 3s
         retries: 15

   jobs:
     # 手动:第一次运行时创建一个表并填充它。
     migrate:
       image: postgres:16-alpine
       environment: *db-env
       command:
         - sh
         - -c
         - |
           set -e
           psql "$$DB_URL" -q -v ON_ERROR_STOP=1 \
             -c "CREATE TABLE IF NOT EXISTS orders (id serial PRIMARY KEY, amount numeric(10, 2) NOT NULL)" \
             -c "INSERT INTO orders (amount) SELECT round((random() * 200)::numeric, 2) FROM generate_series(1, 100) WHERE NOT EXISTS (SELECT 1 FROM orders)"
           echo "migration applied"
           psql "$$DB_URL" -c "SELECT count(*) AS orders FROM orders"
       triggers:
         manual: true
       depends_on:
         db:
           condition: service_healthy

     # 计划:等待数据库,然后每分钟将带时间戳的转储写入 ./backups。
     backup:
       image: postgres:16-alpine
       environment: *db-env
       volumes:
         - ./backups:/backups
       command:
         - sh
         - -c
         - |
           until pg_isready -q -d "$$DB_URL"; do sleep 1; done
           pg_dump --no-owner -f /backups/shop-$$(date +%H%M%S).sql "$$DB_URL"
       triggers:
         schedule:
           - cron: "* * * * *"

     # 手动:故意失败,因为 invoices 表不存在。
     report:
       image: postgres:16-alpine
       environment: *db-env
       command: sh -c 'psql "$$DB_URL" -v ON_ERROR_STOP=1 -c "SELECT sum(amount) FROM invoices"'
       triggers:
         manual: true
       depends_on:
         db:
           condition: service_healthy
   ```

1. 启动项目:

   ```console
   $ docker compose up -d
   ```

   Compose 启动 `db` 服务并向 Docker Engine 注册 `backup`。它还会打印一个警告,列出 `migrate` 和 `report`,因为 `up` 不运行手动作业。

1. 运行迁移:

   ```console
   $ docker compose run migrate
   migration applied
    orders
   --------
       100
   (1 row)
   ```

   Compose 在等待 `db` 健康时打印进度消息,然后流式传输运行的输出。

1. 等待一分钟,然后列出 `backup` 自己写入的转储:

   ```console
   $ ls backups
   shop-133000.sql
   ```

   每分钟会出现一个新的转储。文件名包含 UTC 时间。

1. 运行报告并检查其退出代码:

   ```console
   $ docker compose run report
   ERROR:  relation "invoices" does not exist
   LINE 1: SELECT sum(amount) FROM invoices
                                   ^
   $ echo $?
   1
   ```

   `docker compose run` 返回作业的退出代码。

1. 查找失败运行的容器:

   ```console
   $ docker compose ps -a
   ```

   Compose 保留失败运行的容器,因此 `report` 会出现在列表中,状态为 `Exited (1)`。使用 `docker logs` 和列表中的容器名称读取其输出:

   ```console
   $ docker logs <CONTAINER>
   ```

   `migrate` 和 `backup` 运行成功,所以它们的容器已经消失了。

1. 移除作业、服务和失败的容器:

   ```console
   $ docker compose down --remove-orphans
   ```

   `backup` 作业停止触发。转储文件保留在 `backups` 目录中。

## 按需运行作业

`docker compose run JOB` 启动一次运行。Compose:

- 启动作业的 `depends_on` 中列出的服务,等待它们的条件,并运行它依赖的任何作业直到完成。
- 启动运行并将容器输出流式传输到你的终端。
- 以运行的退出代码退出。

| 运行结果 | `docker compose run` 的退出代码 |
| ----------------------------------- | --------------------------------- |
| 成功 | `0` |
| 失败 | 容器的退出代码 |
| 未启动容器就失败 | `1` |
| 超时 | `124` |
| 取消 | `130` |

每个作业都接受 `docker compose run`,包括计划作业。要防止手动运行作业,请设置 [`manual: false`](/reference/compose-file/jobs#manual)。

手动作业不会向 Docker Engine 保持注册。Compose 在你运行 `docker compose run` 时创建它,并在运行后从引擎中移除它。Docker Engine 保留运行记录,Compose 保留失败运行的容器。

计划作业必须已经注册,因此首先运行 `docker compose up` 或 `docker compose create`。`docker compose run` 完全按照 `up` 注册的方式运行计划作业,因此它拒绝更改作业的选项,例如 `-e`、`-v`、`--user`、`--entrypoint`、`--workdir`、`--label` 和命令覆盖。要更改作业,请编辑 Compose 文件并再次运行 `up`。

接受服务名称的命令,如 `up JOB`、`start`、`stop` 和 `create`,会拒绝作业名称并告诉你使用 `docker compose run`。

## 按计划运行作业

`docker compose up` 向 Docker Engine 注册每个具有 `schedule` 的活动作业。`docker compose up --no-start` 在不启动任何服务的情况下注册计划作业。

以下作业在欧洲/巴黎时区每晚 03:00 进行备份。`missed_fires: one` 涵盖停机时间:如果 Docker Engine 在 03:00 停止,作业会在引擎再次启动后立即运行一次,因此当晚仍然会得到备份:

```yaml
jobs:
  backup:
    image: example/backup
    triggers:
      schedule:
        - cron: "0 3 * * *"
          timezone: Europe/Paris
          missed_fires: one
```

cron 表达式有五个字段:分钟、小时、日期、月份和星期几。一些常见的表达式:

| 表达式 | 运行时间 |
| -------------- | ---------------------------------- |
| `*/15 * * * *` | 每 15 分钟 |
| `0 3 * * *` | 每天 03:00 |
| `0 6 * * 1-5` | 周一至周五 06:00 |
| `30 2 1 * *` | 每月 1 日 02:30 |

没有 `timezone` 时,Docker Engine 在 UTC 中评估表达式。有关接受的 cron 语法以及 `concurrency` 和 `missed_fires` 设置,请参见[计划参考](/reference/compose-file/jobs#schedule)。

当触发计划作业时,Docker Engine 不会启动或等待 `depends_on` 中的服务,因此请确保这些服务正在运行。

## 更改已注册的作业

已注册的作业是不可变的。要更改作业,请移除它并再次注册。

当你编辑计划作业的定义,或当它使用的镜像发生变化时,`docker compose up` 会失败并显示 `job ... has changed` 错误。`docker compose run` 不比较定义:它按注册时的方式运行计划作业,因此它会继续运行旧定义,直到你注册新定义。要注册新定义:

1. 运行 `docker compose down`。
1. 再次运行 `docker compose up`。

手动作业在运行之间不保持注册,因此编辑会应用于下一次 `docker compose run`。

## 移除作业和失败的容器

`docker compose down` 从 Docker Engine 中移除项目的计划作业,以及它已经移除的容器和网络。计划停止触发,Docker Engine 保留已移除作业的运行历史记录。

`down` 保留失败运行的容器。要同时移除它们,请运行 `docker compose down --remove-orphans`。

如果你从 Compose 文件中移除一个计划作业,Docker Engine 会保留已注册的作业并继续触发。当项目声明计划作业时,`docker compose up` 会警告 Compose 文件不再声明的已注册作业。运行 `docker compose up --remove-orphans` 来移除它们。

## 故障排除

### 找出作业失败的原因

Docker Engine 保留失败运行的容器,并移除计划作业成功运行的容器,因此你只能检查失败的运行。它们的容器带有项目的 Compose 标签,因此 `docker compose ps -a` 会列出它们:

1. 运行 `docker compose ps -a` 并查找作业的容器。失败的运行具有非 `0` 的退出状态。
1. 运行 `docker compose logs <CONTAINER>` 来读取其输出。

计划作业的成功运行不会留下容器。请改为检查其效果,例如快速入门写入 `./backups` 的转储文件。

Compose 将每个作业的运行历史记录限制为最近的五次运行,而不是 Docker Engine 默认的 10,000 次。

### 找出计划不触发的原因

检查以下内容:

- 作业扩展已启用,并且守护进程在之后重新启动。
- 你运行了 `docker compose up` 或 `docker compose create`,以便 Compose 注册作业。
- cron 表达式位于你期望的时区。没有 `timezone` 时,Docker Engine 使用 UTC。
- 使用默认的 `concurrency: forbid` 时,在前一次运行仍在进行时触发的计划会跳过新运行。

## 参考信息

- [`jobs`](/reference/compose-file/jobs)
- [在 Docker Engine 中管理作业](/engine/daemon/jobs)
