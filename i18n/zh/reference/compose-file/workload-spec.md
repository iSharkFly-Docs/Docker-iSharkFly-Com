---
title: 工作负载规范
description: 探索服务和作业共享的所有工作负载属性。
---

# 工作负载规范

工作负载规范定义编排工作负载的属性,工作负载可以是[服务](/reference/compose-file/services)或[作业](/reference/compose-file/jobs)。这些属性超出了工作负载容器的配置,容器配置由[容器规范](/reference/compose-file/container-spec)定义。它们涵盖了 Compose 如何构建镜像、工作负载如何连接到其他工作负载,以及平台如何检查和公开它。

这些属性适用于服务和作业,但不适用于其他基于容器的元素,如 [`pre_start` 初始化容器](/reference/compose-file/services#pre_start)。

## 属性

<!-- vale off(Docker.HeadingSentenceCase.yml) -->

### `build`

`build` 指定从源创建容器镜像的构建配置,如 [Compose Build 规范](/reference/compose-file/build)中定义。

### `depends_on`

使用 `depends_on` 属性,您可以控制服务启动和关闭的顺序。如果服务紧密耦合,且启动顺序影响应用程序的功能,这很有用。

服务只能依赖于其他服务。它不能依赖于[作业](/reference/compose-file/jobs)。

#### 简短语法

简短语法变体仅指定依赖项的服务名称。
服务依赖项导致以下行为:

- Compose 按依赖顺序创建服务。在以下示例中,`db` 和 `redis` 在 `web` 之前创建。

- Compose 按依赖顺序删除服务。在以下示例中,`web` 在 `db` 和 `redis` 之前删除。

简单示例:

```yml
services:
  web:
    build: .
    depends_on:
      - db
      - redis
  redis:
    image: redis
  db:
    image: postgres:18
```

Compose 保证在启动依赖服务之前已启动依赖项服务。
使用简短语法,Compose 不会等待依赖项服务"健康"后才启动依赖服务。

#### 完整语法

完整语法允许配置在简短形式中无法表达的其他字段。

- `restart`: 设置为 `true` 时,Compose 在更新依赖项服务后重启此服务。这适用于由 Compose 操作控制的显式重启,不包括容器死亡后容器运行时的自动重启。在 Docker Compose 版本 [2.17.0](https://github.com/docker/compose/releases/tag/v2.17.0) 中引入。

- `condition`: 设置依赖项被视为满足的条件
  - `service_started`: 相当于前面描述的简短语法
  - `service_healthy`: 指定在启动依赖服务之前,依赖项应该是"健康"的(如 [`healthcheck`](#healthcheck) 所示)。
  - `service_completed_successfully`: 指定在启动依赖服务之前,依赖项应该运行完成。
- `required`: 设置为 `false` 时,Compose 仅在依赖项服务未启动或不可用时警告您。如果未定义,`required` 的默认值为 `true`。在 Docker Compose 版本 [2.20.0](https://github.com/docker/compose/releases/tag/v2.20.0) 中引入。

服务依赖项导致以下行为:

- Compose 按依赖顺序创建服务。在以下示例中,`db` 和 `redis` 在 `web` 之前创建。

- Compose 等待标记为 `service_healthy` 的依赖项通过健康检查。在以下示例中,`db` 应该在创建 `web` 之前是"健康"的。

- Compose 按依赖顺序删除服务。在以下示例中,`web` 在 `db` 和 `redis` 之前删除。

```yml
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
```

Compose 保证在启动依赖服务之前已启动依赖项服务。
Compose 保证标记为 `service_healthy` 的依赖项服务在启动依赖服务之前是"健康"的。

### `expose`

`expose` 定义 Compose 从容器公开的(传入)端口或端口范围。这些端口必须可供链接的服务访问,不应发布到主机机器。只能指定内部容器端口。

语法是 `<portnum>/[<proto>]` 或 `<startport-endport>/[<proto>]` 表示端口范围。
当未显式设置时,使用 `tcp` 协议。

```yml
expose:
  - "3000"
  - "8000"
  - "8080-8085/tcp"
```

> [!NOTE]
>
> 如果镜像的 Dockerfile 已经公开端口,即使 Compose 文件中未设置 `expose`,它对网络上的其他容器也是可见的。

### `healthcheck`

`healthcheck` 属性声明一个检查,用于确定服务容器是否"健康"。它的工作方式相同,并具有与服务 Docker 镜像设置的 HEALTHCHECK Dockerfile 指令相同的默认值。您的 Compose 文件可以覆盖 Dockerfile 中设置的值。

有关 `HEALTHCHECK` 的更多信息,请参阅 [Dockerfile 参考](/reference/dockerfile#healthcheck)。

```yml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost"]
  interval: 1m30s
  timeout: 10s
  retries: 3
  start_period: 40s
  start_interval: 5s
```

`interval`、`timeout`、`start_period` 和 `start_interval` [指定为持续时间](/reference/compose-file/extension#specifying-durations)。在 Docker Compose 版本 [2.20.2](https://github.com/docker/compose/releases/tag/v2.20.2) 中引入

`test` 定义 Compose 运行以检查容器健康状况的命令。它可以是字符串或列表。如果是列表,第一项必须是 `NONE`、`CMD` 或 `CMD-SHELL`。
如果是字符串,则相当于指定 `CMD-SHELL` 后跟该字符串。

```yml
# 访问本地 Web 应用程序
test: ["CMD", "curl", "-f", "http://localhost"]
```

使用 `CMD-SHELL` 使用容器的默认 shell(Linux 为 `/bin/sh`)将配置的命令作为字符串运行。以下两种形式是等效的:

```yml
test: ["CMD-SHELL", "curl -f http://localhost || exit 1"]
```

```yml
test: curl -f https://localhost || exit 1
```

`NONE` 禁用健康检查,主要用于禁用服务 Docker 镜像设置的 Healthcheck Dockerfile 指令。或者,可以通过设置 `disable: true` 来禁用镜像设置的健康检查:

```yml
healthcheck:
  disable: true
```

### `ports`

`ports` 用于定义主机机器和容器之间的端口映射。这对于允许外部访问在容器内运行的服务至关重要。可以使用简短语法进行简单的端口映射,或使用完整语法,其中包括协议类型和网络模式等附加选项。

> [!NOTE]
>
> 端口映射不能与 `network_mode: host` 一起使用。这样做会导致运行时错误,因为 `network_mode: host` 已经直接将容器端口公开到主机网络,因此不需要端口映射。

#### 简短语法

简短语法是一个以冒号分隔的字符串,用于设置主机 IP、主机端口和容器端口,格式为:

`[HOST:]CONTAINER[/PROTOCOL]` 其中:

- `HOST` 是 `[IP:](port | range)`(可选)。如果未设置,它绑定到所有网络接口(`0.0.0.0`)。
- `CONTAINER` 是 `port | range`。
- `PROTOCOL` 将端口限制为指定的协议,`tcp` 或 `udp`(可选)。默认为 `tcp`。

> [!WARNING]
>
> 如果您不指定主机 IP(如 `127.0.0.1`),Docker 绑定到所有接口(`0.0.0.0`),绕过主机防火墙规则。如果主机有公共 IP 地址,这可能会将容器直接暴露到互联网。有关更多信息,请参阅[端口发布和映射](/engine/network/port-publishing)。

端口可以是单个值或范围。`HOST` 和 `CONTAINER` 必须使用等效范围。

您可以指定两个端口(`HOST:CONTAINER`),或仅指定容器端口。在后一种情况下,容器运行时自动分配主机的任何未分配端口。

`HOST:CONTAINER` 应始终指定为(引号)字符串,以避免与 [YAML base-60 浮点数](https://yaml.org/type/float.html)冲突。

IPv6 地址可以用方括号括起来。

示例:

```yml
ports:
  - "3000"
  - "3000-3005"
  - "8000:8000"
  - "9090-9091:8080-8081"
  - "49100:22"
  - "8000-9000:80"
  - "127.0.0.1:8001:8001"
  - "127.0.0.1:5000-5010:5000-5010"
  - "::1:6000:6000"
  - "[::1]:6001:6001"
  - "6060:6060/udp"
```

> [!NOTE]
>
> 如果容器引擎不支持主机 IP 映射,Compose 会拒绝 Compose 文件并忽略指定的主机 IP。

#### 完整语法

完整语法允许配置在简短形式中无法表达的附加字段。

- `target`: 容器端口。
- `published`: 公开暴露的端口。它定义为字符串,可以使用语法 `start-end` 设置为范围。这意味着实际端口在设置范围内分配一个剩余可用端口。
- `host_ip`: 主机 IP 映射。如果未设置,它绑定到所有网络接口(`0.0.0.0`)。
- `protocol`: 端口协议(`tcp` 或 `udp`)。默认为 `tcp`。
- `app_protocol`: 此端口使用的应用程序协议(TCP/IP 第 4 层 / OSI 第 7 层)。这是可选的,可以用作 Compose 为其理解的协议提供更丰富行为的提示。在 Docker Compose 版本 [2.26.0](https://github.com/docker/compose/releases/tag/v2.26.0) 中引入。
- `mode`: 指定在 Swarm 设置中如何发布端口。如果设置为 `host`,它在 Swarm 中的每个节点上发布端口。如果设置为 `ingress`,它允许跨 Swarm 中的节点进行负载均衡。默认为 `ingress`。
- `name`: 端口的人类可读名称,用于记录其在服务中的用途。

```yml
ports:
  - name: web
    target: 80
    host_ip: 127.0.0.1
    published: "8080"
    protocol: tcp
    app_protocol: http
    mode: host

  - name: web-secured
    target: 443
    host_ip: 127.0.0.1
    published: "8083-9000"
    protocol: tcp
    app_protocol: https
    mode: host
```

### `stdin_open`

`stdin_open` 配置服务的容器以分配的 stdin 运行。这与使用 `-i` 标志运行容器相同。有关更多信息,请参阅[保持 stdin 打开](/reference/cli/docker/container/run#interactive)。

支持的值为 `true` 或 `false`。

### `tty`

`tty` 配置服务的容器以 TTY 运行。这与使用 `-t` 或 `--tty` 标志运行容器相同。有关更多信息,请参阅[分配伪 TTY](/reference/cli/docker/container/run#tty)。

支持的值为 `true` 或 `false`。
