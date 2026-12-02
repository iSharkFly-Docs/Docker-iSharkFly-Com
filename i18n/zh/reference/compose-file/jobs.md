---
title: Jobs
description: 探索 jobs 顶级元素可以具有的所有属性,包括触发器和调度。
---

# Jobs

> **可用性:** 实验性功能  
> **要求:** Docker Compose 5.8.0 及更高版本,以及 Docker Engine [29.10.0](/engine/release-notes/29#29100) 及更高版本并开启 [jobs 扩展](/engine/daemon/jobs#turn-on-the-jobs-extension)

顶级 `jobs` 元素声明运行到完成的容器,例如数据库迁移和备份。作业在您使用 `docker compose run` 启动时运行,按 cron 计划运行,或两者兼有。Docker Engine 记录作业的每次执行及其状态和退出代码。

`jobs` 是一个映射,其键是作业名称,其值是作业定义。作业名称可以包含字母、数字、`.`、`_` 和 `-`。

作业定义支持[容器规范](/reference/compose-file/container-spec)和[工作负载规范](/reference/compose-file/workload-spec)中定义的所有属性,以及以下作业特定属性。

作业可以使用 `depends_on` 依赖于服务或其他作业,但服务不能依赖于作业:"在我的服务启动前运行此作业"的模式不是作业的用途。

作业和服务共享一个命名空间。一个名称不能同时属于服务和作业,因此名称始终引用单个元素,例如作为 `depends_on` 条目的目标或 `docker compose run` 的目标。当服务和作业具有相同名称时,Compose 返回错误。

> [!IMPORTANT]
>
> 作业是实验性功能,需要在 Docker Engine 中开启 [jobs 扩展](/engine/daemon/jobs#turn-on-the-jobs-extension)。

## 示例

以下示例声明一个手动作业和一个调度作业。Docker Engine 每 5 分钟运行一次 `sync`,在开始下一次运行前等待正在进行的运行完成,并跳过它停止时错过的运行:

```yaml
jobs:
  migrate:
    image: example/migrations
    triggers:
      manual: true

  sync:
    image: example/sync
    triggers:
      schedule:
        - cron: "*/5 * * * *"
          concurrency: queue
          missed_fires: skip
```

## 属性

作业定义接受以下属性。

### 容器和工作负载属性

作业接受[容器规范](/reference/compose-file/container-spec)和[工作负载规范](/reference/compose-file/workload-spec)的每个属性,这些属性与服务共享,以及 [`extends`](#extends)。它不接受其他[服务特定属性](/reference/compose-file/services),这些属性管理长期运行服务的生命周期:

| 属性                                   | 为什么不适用                                      |
| -------------------------------------- | ------------------------------------------------ |
| `deploy`, `scale`                      | 运行是单个容器;作业没有副本                      |
| `restart`                              | 作业运行到完成;请参阅 `concurrency`              |
| `post_start`, `pre_start`, `pre_stop`  | 长期运行服务的生命周期钩子                        |
| `container_name`                       | 每次运行创建自己的容器                            |
| `attach`                               | `docker compose run` 流式输出                     |
| `develop`, `provider`, `links`, `external_links` | 作业不支持                       |

作业可以将 [`depends_on`](/reference/compose-file/workload-spec#depends_on) 设置为服务和其他作业。`docker compose run` 首先启动服务并运行作业依赖的作业。另一个作业依赖的作业作为常规容器运行,没有运行记录。Docker Engine 在启动调度作业时不评估 `depends_on`。服务不能将 `depends_on` 设置为作业。

### `profiles`

`profiles` 为作业定义一个命名配置文件列表。具有 `profiles` 的作业仅在其配置文件之一处于活动状态时才处于活动状态,除非您使用 `docker compose run` 定位它。在这种情况下,Compose 激活其配置文件。请参阅[配置文件](/reference/compose-file/profiles)。

### `extends`

`extends` 允许作业与另一个作业共享通用配置。它使用与[服务的 `extends` 属性](/reference/compose-file/services#extends)相同的语法和合并规则。该值是一个具有必需 `service` 键和可选 `file` 键的映射。扩展作业声明的属性覆盖或补充基础作业的属性。

服务和作业是分开扩展的。作业只能扩展另一个作业,服务只能扩展另一个服务。在 `extends` 映射中,`service` 因此保存您引用的作业名称,`file` 是在其 `jobs` 顶级元素下声明此作业的 Compose 文件。当未设置 `file` 时,引用的作业在同一 Compose 文件中声明。

```yaml
jobs:
  base-task:
    image: myapp:latest
    environment:
      LOG_LEVEL: info
    triggers:
      manual: true

  nightly-report:
    extends:
      service: base-task
    command: ./generate-report.sh
    triggers:
      schedule:
        - "0 3 * * *"
```

适用于[服务](/reference/compose-file/services#extends)的限制、引用元素的查找和循环引用的处理也适用于作业。

### `triggers`

`triggers` 定义作业何时运行。它是必需的,并且必须设置 `manual` 或 `schedule`。

#### `manual`

`triggers.manual` 设置是否可以使用 `docker compose run` 启动作业。它是一个布尔值:

- 未设置: 您可以手动启动作业。这是默认值。
- `true`: 手动调用是作业的触发器。用于没有调度的作业。Compose 拒绝 `manual: true` 与 `schedule` 一起使用,因为作业将声明两个触发器。
- `false`: 您不能手动启动作业。`docker compose run` 失败,包括当另一个作业依赖于此作业时。将其与 `schedule` 配对,否则作业永远不会运行。

```yaml
jobs:
  rotate-logs:
    image: example/rotate
    triggers:
      manual: false
      schedule:
        - cron: "0 0 1 * *"
```

#### `schedule`

`triggers.schedule` 是 Docker Engine 运行作业的调度列表。Compose 支持每个作业一个条目。条目可以是作为字符串编写的 cron 表达式,也可以是具有以下属性的映射。

以下两个作业具有相同的调度:

```yaml
jobs:
  short-syntax:
    image: example/job
    triggers:
      schedule:
        - "*/10 * * * *"

  long-syntax:
    image: example/job
    triggers:
      schedule:
        - cron: "*/10 * * * *"
```

调度作业的手动运行是额外运行。它不会更改下一次调度运行的时间。

Docker Engine 在 `docker compose up` 注册作业时解析 cron 表达式,因此无效表达式在那时失败,而不是在 Compose 加载文件时。第二个条目在同一时刻失败。

##### `cron`

`cron` 是必需的。它是一个包含五个由空格分隔的字段的 crontab 表达式: 分钟、小时、月份中的日期、月份和星期几。

| 字段         | 接受的值                      |
| ------------ | ----------------------------- |
| 分钟         | 0-59                          |
| 小时         | 0-23                          |
| 月份中的日期 | 1-31                          |
| 月份         | 1-12                          |
| 星期几       | 0-7,其中 0 和 7 是星期日      |

每个字段接受数字、如 `1,15` 的列表、如 `1-5` 的范围和如 `*/10` 或 `0-30/10` 的步长。不支持如 `mon` 或 `jan` 的名称和如 `@daily` 的快捷方式。当月份中的日期和星期几都受限制时,作业在匹配任一字段的日期运行。

##### `timezone`

`timezone` 是 Docker Engine 用于评估 `cron` 的 IANA 时区名称,例如 `Europe/Paris`。未设置时,Docker Engine 使用 UTC。

##### `concurrency`

`concurrency` 设置当作业的前一次运行仍在进行时调度触发时会发生什么。值是以下之一:

- `forbid` 跳过新运行。这是默认值。
- `queue` 等待当前运行完成,然后启动单个新运行。

##### `missed_fires`

`missed_fires` 设置 Docker Engine 停止时应到期的运行会发生什么。值是以下之一:

- `one` 在 Docker Engine 再次启动时启动单个补充运行。这是默认值。
- `skip` 丢弃错过的运行。

## 其他资源

- 有关演练,请参阅[在 Compose 中运行作业](/compose/how-tos/jobs)。
- 要在 Docker Engine 中开启作业,请参阅[在 Docker Engine 中管理作业](/engine/daemon/jobs)。
- 有关作业如何与配置文件交互,请参阅[配置文件](/reference/compose-file/profiles)。
