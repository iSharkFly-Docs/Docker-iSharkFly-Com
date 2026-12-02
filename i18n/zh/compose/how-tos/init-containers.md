---
title: 在 Compose 中使用初始化容器
description: 使用 pre_start 初始化容器在 Docker Compose 中的服务启动前运行设置任务。
---

# 在 Compose 中使用初始化容器

> **要求：** Docker Compose [5.3.0](https://github.com/docker/compose/releases/tag/v5.3.0) 及更高版本

初始化容器是在服务主容器启动前运行的短生命周期容器。它们按顺序执行,每个都运行完成后才开始下一个。如果任何步骤以非零代码退出,服务将不会启动。

在应用程序启动前使用它们来完成必须完成的设置工作:运行数据库迁移、修复卷权限、生成动态配置,或执行任何有序的前置条件序列。

Compose 将初始化容器建模为 [`pre_start`](/reference/compose-file/services#pre_start) 生命周期钩子。与 [`post_start`](/reference/compose-file/services#post_start) 和 [`pre_stop`](/reference/compose-file/services#pre_stop) 不同,它们在运行的服务容器内运行命令,而每个 `pre_start` 步骤在创建服务容器后但在启动前,在自己的临时容器中运行。

## 何时不使用初始化容器

对于静态文件和密钥,请使用原生的 [`configs`](/reference/compose-file/configs) 和 [`secrets`](/reference/compose-file/secrets) 顶级元素。Compose 使用可配置的目标路径、模式、UID 和 GID 将它们直接挂载到容器中。无需初始化容器。

对于具有自己生命周期的后台任务——定期备份、退出后清理、定期维护——初始化容器是错误的工具。这些任务独立于服务启动运行,而不是在服务启动之前运行。要运行它们,请使用 [jobs](/compose/how-tos/jobs)。

## `pre_start` 容器如何运行

服务 `pre_start` 列表中的每个步骤:

- 在自己的临时容器中运行,在创建服务容器后但在启动前创建。
- 默认继承服务的镜像。设置 `image` 以覆盖。钩子镜像遵循父服务的 `pull_policy`,包括刷新间隔(`daily`、`weekly`、`every_<duration>`)。这在启动服务和运行 `docker compose pull` 时都适用。
- 加入与服务相同的网络,因此可以访问在 [`depends_on`](/reference/compose-file/workload-spec#depends_on) 中声明的服务。
- 共享服务的卷挂载,因此写入共享卷的文件立即对服务可见。
- 必须退出 `0` 才能启动下一步和服务本身。非零退出会中止服务和依赖它的任何内容的启动。

如果 `pre_start` 步骤之前成功、其定义未更改,或者当服务容器在其 `restart` 策略下重启时,则在后续 `docker compose up` 运行时会跳过该步骤。如果定义更改、之前的运行失败,或者使用 `--force-recreate` 重新创建服务,它将重新运行。

## 示例

### 在应用启动前运行数据库迁移

在以下示例中,`app` 等待 `db` 健康,然后在重用应用镜像的临时容器中运行 `./manage.py migrate`。服务容器仅在迁移退出 `0` 后启动。

```yaml
services:
  app:
    image: myapp:latest
    depends_on:
      db:
        condition: service_healthy
    pre_start:
      - command: ["./manage.py", "migrate"]

  db:
    image: postgres:18
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 10s
      retries: 5
      start_period: 30s
      timeout: 10s
```

如果迁移失败,`app` 不会启动,并且失败会在 `docker compose up` 输出中报告。

### 在非 root 服务启动前修复卷所有权

命名卷使用 root 所有权创建。当服务以非 root 用户运行时,您可以使用 `pre_start` 步骤在服务挂载卷之前调整所有权。

```yaml
services:
  app:
    image: myapp:latest
    user: "1000:1000"
    volumes:
      - data:/data
    pre_start:
      - image: busybox
        user: root
        command: sh -c 'chown -R 1000:1000 /data'

volumes:
  data:
```

`pre_start` 步骤使用不同的镜像(`busybox`)并以 `root` 身份运行,即使服务本身以用户 `1000` 运行。

### 链接多个设置步骤

`pre_start` 步骤按声明顺序运行。只有前一步退出 `0` 后,下一步才会开始。在以下示例中,应用程序在启动前等待迁移完成,然后等待种子数据加载。

```yaml
services:
  app:
    image: myapp:latest
    depends_on:
      db:
        condition: service_healthy
    pre_start:
      - command: ["./manage.py", "migrate"]
      - command: ["./manage.py", "loaddata", "fixtures.json"]

  db:
    image: postgres:18
```

每个步骤都在自己的临时容器中运行。如果第二步失败,第一步不会回滚,但 `app` 不会启动。

### 替换一次性服务模式

在 `pre_start` 之前,表达"在 Y 启动之前运行 X"的常见方法是将设置工作建模为具有 `restart: "no"` 的服务,并让主服务使用 `condition: service_completed_successfully` 的 `depends_on` 依赖它:

```yaml
services:
  migrate:
    image: myapp:latest
    command: ["./manage.py", "migrate"]
    restart: "no"

  app:
    image: myapp:latest
    depends_on:
      migrate:
        condition: service_completed_successfully
```

使用 `pre_start` 表达的等效:

```yaml
services:
  app:
    image: myapp:latest
    pre_start:
      - command: ["./manage.py", "migrate"]
```

`pre_start` 更可取,因为:

- 设置工作被建模为服务的从属步骤,而不是立即退出的对等服务。
- 完成的步骤不会在 `docker compose ps` 中显示为已退出的服务。
- 链接多个设置步骤不需要一次性服务之间的 `depends_on` 边缘网。
- 临时容器默认继承服务的镜像,因此不需要重复的 `image:` 声明。

当设置工作是多个服务依赖的共享关注点,或者需要独立于任何单个服务进行寻址时,一次性服务模式仍有其用武之地。

## 限制

- `pre_start` 对整个服务运行一次,而不是每个副本运行一次(`per_replica: false`)。尚不支持每个副本执行(`per_replica: true`)。
- 跨副本共享的卷挂载(命名卷、绑定挂载)可从 `pre_start` 步骤访问。每个实例的挂载(如 `tmpfs` 或匿名卷)无法通过单个共享运行寻址。
- 当您扩展服务时,`pre_start` 不会重新触发。步骤仅在定义更改、先前失败或 `--force-recreate` 时再次运行。

## 参考和其他信息

- [`pre_start`](/reference/compose-file/services#pre_start)
- [`post_start`](/reference/compose-file/services#post_start)
- [`pre_stop`](/reference/compose-file/services#pre_stop)
- [`depends_on`](/reference/compose-file/workload-spec#depends_on)
- [使用生命周期钩子](/compose/how-tos/lifecycle)
- [控制启动顺序](/compose/how-tos/startup-order)
