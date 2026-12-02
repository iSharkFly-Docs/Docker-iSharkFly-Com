---
title: 在 Docker Compose 中定义服务
description: 探索 services 顶级元素可以拥有的所有属性。
---

# 在 Docker Compose 中定义服务

服务是应用程序内计算资源的抽象定义，可以独立于其他组件进行扩展或替换。服务由一组容器支持，由平台根据复制需求和部署约束来运行。由于服务由容器支持，因此它们由 Docker 镜像和一组运行时参数定义。服务内的所有容器都使用这些参数以相同的方式创建。

Compose 文件必须声明一个 `services` 顶级元素作为映射，其键是服务名称的字符串表示，其值是服务定义。服务定义包含应用于每个服务容器的配置。

每个服务还可以包含一个 `build` 部分，定义如何为服务创建 Docker 镜像。Compose 支持使用此服务定义构建 Docker 镜像。如果不使用，则忽略 `build` 部分，Compose 文件仍被认为是有效的。构建支持是 Compose 规范的可选方面，在 [Compose 构建规范](/reference/compose-file/build) 文档中有详细描述。

每个服务定义运行其容器的运行时约束和需求。`deploy` 部分对这些约束进行分组，让平台调整部署策略以最佳地匹配容器需求与可用资源。部署支持是 Compose 规范的可选方面，在 [Compose 部署规范](/reference/compose-file/deploy) 文档中有详细描述。如果未实现，`deploy` 部分将被忽略，Compose 文件仍被认为是有效的。

服务定义支持[容器规范](/reference/compose-file/container-spec)和[工作负载规范](/reference/compose-file/workload-spec)中定义的所有属性，以及本页面上的服务特定属性。

## 属性定义位置

服务是长期运行的进程，但 Compose 还需要描述运行一次就退出的任务，例如数据库迁移、批处理和计划清理。[`jobs`](/reference/compose-file/jobs) 顶级元素声明这些任务。为了避免为每种元素类型重复完整的容器配置，Compose 将共享属性定义一次，分层定义，并拆分引用以匹配：

- [容器规范](/reference/compose-file/container-spec)涵盖单个容器的属性。服务、作业和 [`pre_start`](#pre_start) 声明的初始化容器都共享它。
- [工作负载规范](/reference/compose-file/workload-spec)涵盖编排工作负载的属性：Compose 如何构建、连接、检查和暴露它。服务和作业共享它，但 `pre_start` 初始化容器不共享。
- 本页涵盖仅适用于服务的属性。

服务接受所有三个页面的属性。使用以下表格查找记录属性的页面。

| 页面 | 使用者 | 属性 |
| ---- | ------- | ---------- |
| [容器规范](/reference/compose-file/container-spec) | 服务、作业、`pre_start` 初始化容器 | [`annotations`](/reference/compose-file/container-spec#annotations) [`blkio_config`](/reference/compose-file/container-spec#blkio_config) [`cpu_count`](/reference/compose-file/container-spec#cpu_count) [`cpu_percent`](/reference/compose-file/container-spec#cpu_percent) [`cpu_shares`](/reference/compose-file/container-spec#cpu_shares) [`cpu_period`](/reference/compose-file/container-spec#cpu_period) [`cpu_quota`](/reference/compose-file/container-spec#cpu_quota) [`cpu_rt_runtime`](/reference/compose-file/container-spec#cpu_rt_runtime) [`cpu_rt_period`](/reference/compose-file/container-spec#cpu_rt_period) [`cpus`](/reference/compose-file/container-spec#cpus) [`cpuset`](/reference/compose-file/container-spec#cpuset) [`cap_add`](/reference/compose-file/container-spec#cap_add) [`cap_drop`](/reference/compose-file/container-spec#cap_drop) [`cgroup`](/reference/compose-file/container-spec#cgroup) [`cgroup_parent`](/reference/compose-file/container-spec#cgroup_parent) [`command`](/reference/compose-file/container-spec#command) [`configs`](/reference/compose-file/container-spec#configs) [`credential_spec`](/reference/compose-file/container-spec#credential_spec) [`device_cgroup_rules`](/reference/compose-file/container-spec#device_cgroup_rules) [`devices`](/reference/compose-file/container-spec#devices) [`dns`](/reference/compose-file/container-spec#dns) [`dns_opt`](/reference/compose-file/container-spec#dns_opt) [`dns_search`](/reference/compose-file/container-spec#dns_search) [`domainname`](/reference/compose-file/container-spec#domainname) [`driver_opts`](/reference/compose-file/container-spec#driver_opts) [`entrypoint`](/reference/compose-file/container-spec#entrypoint) [`env_file`](/reference/compose-file/container-spec#env_file) [`environment`](/reference/compose-file/container-spec#environment) [`extra_hosts`](/reference/compose-file/container-spec#extra_hosts) [`gpus`](/reference/compose-file/container-spec#gpus) [`group_add`](/reference/compose-file/container-spec#group_add) [`hostname`](/reference/compose-file/container-spec#hostname) [`image`](/reference/compose-file/container-spec#image) [`init`](/reference/compose-file/container-spec#init) [`ipc`](/reference/compose-file/container-spec#ipc) [`isolation`](/reference/compose-file/container-spec#isolation) [`labels`](/reference/compose-file/container-spec#labels) [`label_file`](/reference/compose-file/container-spec#label_file) [`logging`](/reference/compose-file/container-spec#logging) [`mac_address`](/reference/compose-file/container-spec#mac_address) [`mem_limit`](/reference/compose-file/container-spec#mem_limit) [`mem_reservation`](/reference/compose-file/container-spec#mem_reservation) [`mem_swappiness`](/reference/compose-file/container-spec#mem_swappiness) [`memswap_limit`](/reference/compose-file/container-spec#memswap_limit) [`models`](/reference/compose-file/container-spec#models) [`network_mode`](/reference/compose-file/container-spec#network_mode) [`networks`](/reference/compose-file/container-spec#networks) [`oom_kill_disable`](/reference/compose-file/container-spec#oom_kill_disable) [`oom_score_adj`](/reference/compose-file/container-spec#oom_score_adj) [`pid`](/reference/compose-file/container-spec#pid) [`pids_limit`](/reference/compose-file/container-spec#pids_limit) [`platform`](/reference/compose-file/container-spec#platform) [`privileged`](/reference/compose-file/container-spec#privileged) [`pull_policy`](/reference/compose-file/container-spec#pull_policy) [`read_only`](/reference/compose-file/container-spec#read_only) [`runtime`](/reference/compose-file/container-spec#runtime) [`secrets`](/reference/compose-file/container-spec#secrets) [`security_opt`](/reference/compose-file/container-spec#security_opt) [`shm_size`](/reference/compose-file/container-spec#shm_size) [`stop_grace_period`](/reference/compose-file/container-spec#stop_grace_period) [`stop_signal`](/reference/compose-file/container-spec#stop_signal) [`storage_opt`](/reference/compose-file/container-spec#storage_opt) [`sysctls`](/reference/compose-file/container-spec#sysctls) [`tmpfs`](/reference/compose-file/container-spec#tmpfs) [`ulimits`](/reference/compose-file/container-spec#ulimits) [`use_api_socket`](/reference/compose-file/container-spec#use_api_socket) [`user`](/reference/compose-file/container-spec#user) [`userns_mode`](/reference/compose-file/container-spec#userns_mode) [`uts`](/reference/compose-file/container-spec#uts) [`volumes`](/reference/compose-file/container-spec#volumes) [`volumes_from`](/reference/compose-file/container-spec#volumes_from) [`working_dir`](/reference/compose-file/container-spec#working_dir) |
| [工作负载规范](/reference/compose-file/workload-spec) | 服务、作业 | [`build`](/reference/compose-file/workload-spec#build) [`depends_on`](/reference/compose-file/workload-spec#depends_on) [`expose`](/reference/compose-file/workload-spec#expose) [`healthcheck`](/reference/compose-file/workload-spec#healthcheck) [`ports`](/reference/compose-file/workload-spec#ports) [`stdin_open`](/reference/compose-file/workload-spec#stdin_open) [`tty`](/reference/compose-file/workload-spec#tty) |
| 服务（本页） | 服务 | [`attach`](#attach) [`container_name`](#container_name) [`deploy`](#deploy) [`develop`](#develop) [`extends`](#extends) [`external_links`](#external_links) [`links`](#links) [`post_start`](#post_start) [`pre_start`](#pre_start) [`pre_stop`](#pre_stop) [`profiles`](#profiles) [`provider`](#provider) [`restart`](#restart) [`scale`](#scale) |

## 示例

### 简单示例

以下示例演示如何使用 Docker Compose 定义两个简单的服务，设置它们的镜像，映射端口并配置基本的环境变量。

```yaml
services:
  web:
    image: nginx:latest
    ports:
      - "8080:80"

  db:
    image: postgres:18
    environment:
      POSTGRES_USER: example
      POSTGRES_DB: exampledb
```

### 高级示例

在以下示例中，`proxy` 服务使用 Nginx 镜像，将本地 Nginx 配置文件挂载到容器中，暴露端口 `80` 并依赖于 `backend` 服务。

`backend` 服务从位于 `backend` 目录中的 Dockerfile 构建镜像，该镜像设置为在 `builder` 阶段构建。

```yaml
services:
  proxy:
    image: nginx
    volumes:
      - type: bind
        source: ./proxy/nginx.conf
        target: /etc/nginx/conf.d/default.conf
        read_only: true
    ports:
      - 80:80
    depends_on:
      - backend

  backend:
    build:
      context: backend
      target: builder
```

有关更多 Compose 文件示例，请浏览 [Awesome Compose 示例](https://github.com/docker/awesome-compose)。

## 属性

<!-- vale off(Docker.HeadingSentenceCase.yml) -->

### `attach`

> **需要：** Docker Compose [2.20.0](https://github.com/docker/compose/releases/tag/v2.20.0) 及更高版本

当 `attach` 被定义并设置为 `false` 时，Compose 不会收集服务日志，直到您明确请求它这样做。

默认的服务配置是 `attach: true`。

### `container_name`

`container_name` 是一个字符串，用于指定自定义容器名称，而不是默认生成的名称。

```yml
container_name: my-web-container
```

如果 Compose 文件指定了 `container_name`，则 Compose 不会将服务扩展到超过一个容器。尝试这样做会导致错误。

`container_name` 遵循正则表达式格式 `[a-zA-Z0-9][a-zA-Z0-9_.-]+`

### `deploy`

`deploy` 指定服务的部署和生命周期配置，如 [Compose 部署规范](/reference/compose-file/deploy) 中所定义。

### `develop`

> **需要：** Docker Compose [2.22.0](https://github.com/docker/compose/releases/tag/v2.22.0) 及更高版本

`develop` 指定用于保持容器与源代码同步的开发配置，如 [开发部分](/reference/compose-file/develop) 中所定义。

### `extends`

`extends` 允许您在不同的文件之间甚至完全不同的项目之间共享通用配置。使用 `extends` 可以在一个地方定义一组通用的服务选项，并从任何地方引用它。您可以引用另一个 Compose 文件并选择您想在自己的应用程序中使用的服务，并能够为自己的需要覆盖某些属性。

您可以在任何服务上与其他配置键一起使用 `extends`。`extends` 值必须是一个映射，定义有必需的 `service` 键和可选的 `file` 键。

```yaml
extends:
  file: common.yml
  service: webapp
```

- `service`：定义作为基础引用的服务名称，例如 `web` 或 `database`。
- `file`：定义该服务的 Compose 配置文件的位置。

在使用 `docker stack deploy` 部署时不支持 `extends`。

#### 限制

当使用 `extends` 引用服务时，它可以声明对其他资源的依赖关系。这些依赖关系可以通过 `volumes`、`networks`、`configs`、`secrets`、`links`、`volumes_from` 或 `depends_on` 等属性显式定义。或者，依赖关系可以在命名空间声明（如 `ipc`、`pid` 或 `network_mode`）中使用 `service:{name}` 语法引用另一个服务。

Compose 不会自动将这些引用的资源导入到扩展模型中。您有责任确保依赖于 extends 的模型中显式声明所有必需的资源。

不支持 `extends` 的循环引用，Compose 在检测到循环引用时会返回错误。

#### 查找引用的服务

`file` 值可以是：

- 不存在。
  这表示正在引用同一 Compose 文件中的另一个服务。
- 文件路径，可以是：
  - 相对路径。此路径被认为是相对于主 Compose 文件的位置。
  - 绝对路径。

由 `service` 表示的服务必须存在于标识的引用 Compose 文件中。
如果出现以下情况，Compose 会返回错误：

- 找不到由 `service` 表示的服务。
- 找不到由 `file` 表示的 Compose 文件。

#### 合并服务定义

两个服务定义，当前 Compose 文件中的主服务定义和由 `extends` 指定的引用服务定义，按以下方式合并：

- 映射：主服务定义的映射中的键会覆盖引用服务定义的映射中的键。未被覆盖的键将按原样包含。
- 序列：项目组合在一起形成新序列。元素的顺序被保留，引用的项目排在前面，主项目排在后面。
- 标量：主服务定义中的键优先于引用服务定义中的键。

##### 映射

以下键应被视为映射：`annotations`、`build.args`、`build.labels`、`build.extra_hosts`、`deploy.labels`、`deploy.update_config`、`deploy.rollback_config`、`deploy.restart_policy`、`deploy.resources.limits`、`environment`、`healthcheck`、`labels`、`logging.options`、`sysctls`、`storage_opt`、`extra_hosts`、`ulimits`。

适用于 `healthcheck` 的一个例外是，除非引用的映射也指定 `disable: true`，否则主映射不能指定 `disable: true`。在这种情况下，Compose 会返回错误。
例如，以下输入：

```yaml
services:
  common:
    image: busybox
    environment:
      TZ: utc
      PORT: 80
  cli:
    extends:
      service: common
    environment:
      PORT: 8080
```

为 `cli` 服务生成以下配置。如果使用数组语法，则会产生相同的输出。

```yaml
environment:
  PORT: 8080
  TZ: utc
image: busybox
```

`blkio_config.device_read_bps`、`blkio_config.device_read_iops`、`blkio_config.device_write_bps`、`blkio_config.device_write_iops`、`devices` 和 `volumes` 下的项也被视为映射，其中键是容器内的目标路径。

例如，以下输入：

```yaml
services:
  common:
    image: busybox
    volumes:
      - common-volume:/var/lib/backup/data:rw
  cli:
    extends:
      service: common
    volumes:
      - cli-volume:/var/lib/backup/data:ro
```

为 `cli` 服务生成以下配置。请注意，挂载路径现在指向新卷名称，并应用了 `ro` 标志。

```yaml
image: busybox
volumes:
- cli-volume:/var/lib/backup/data:ro
```

如果引用的服务定义包含 `extends` 映射，则其下的项目只是简单地复制到新的合并定义中。然后再次启动合并过程，直到不再剩余 `extends` 键。

例如，以下输入：

```yaml
services:
  base:
    image: busybox
    user: root
  common:
    image: busybox
    extends:
      service: base
  cli:
    extends:
      service: common
```

为 `cli` 服务生成以下配置。这里，`cli` 服务从 `common` 服务获取 `user` 键，而 `common` 服务又从 `base` 服务获取此键。

```yaml
image: busybox
user: root
```

##### 序列

以下键应被视为序列：`cap_add`、`cap_drop`、`configs`、`deploy.placement.constraints`、`deploy.placement.preferences`、`deploy.reservations.generic_resources`、`device_cgroup_rules`、`expose`、`external_links`、`ports`、`secrets`、`security_opt`。
合并产生的任何重复项都会被删除，以便序列只包含唯一元素。

例如，以下输入：

```yaml
services:
  common:
    image: busybox
    security_opt:
      - label=role:ROLE
  cli:
    extends:
      service: common
    security_opt:
      - label=user:USER
```

为 `cli` 服务生成以下配置。

```yaml
image: busybox
security_opt:
- label=role:ROLE
- label=user:USER
```

如果使用列表语法，以下键也应被视为序列：`dns`、`dns_search`、`env_file`、`tmpfs`。与前面提到的序列字段不同，合并产生的重复项不会被删除。

##### 标量

服务定义中的任何其他允许的键都应被视为标量。

### `external_links`

`external_links` 将服务容器链接到在 Compose 应用程序之外管理的服务。
`external_links` 定义要使用平台查找机制检索的现有服务的名称。
可以指定形式为 `SERVICE:ALIAS` 的别名。

```yml
external_links:
  - redis
  - database:mysql
  - database:postgresql
```

### `links`

`links` 定义到另一个服务中容器的网络链接。指定服务名称和链接别名（`SERVICE:ALIAS`），或仅指定服务名称。

```yml
web:
  links:
    - db
    - db:database
    - redis
```

链接服务的容器可以通过与别名相同的主机名访问，如果未指定别名，则使用服务名称。

不需要链接即可使服务进行通信。当未设置特定的网络配置时，任何服务都能够在 `default` 网络上通过该服务的名称访问任何其他服务。
如果服务指定了它们所连接的网络，`links` 不会覆盖网络配置。未连接到共享网络的服务将无法相互通信。Compose 不会警告您有关配置不匹配的情况。

链接还以与 [`depends_on`](/reference/compose-file/workload-spec#depends_on) 相同的方式表达服务之间的隐式依赖关系，因此它们决定服务启动的顺序。

### `post_start`

> **需要：** Docker Compose [2.30.0](https://github.com/docker/compose/releases/tag/v2.30.0) 及更高版本

`post_start` 定义在容器启动后运行的一系列生命周期钩子。命令运行的确切时间不保证。

- `command`：指定容器启动后要运行的命令。此属性是必需的，您可以选择使用 shell 形式或 exec 形式。
- `user`：运行命令的用户。如果未设置，则使用与主服务命令相同的用户运行命令。
- `privileged`：允许 `post_start` 命令以特权访问运行。
- `working_dir`：运行命令的工作目录。如果未设置，则在与主服务命令相同的工作目录中运行。
- `environment`：专门为 `post_start` 命令设置环境变量。虽然命令继承为服务的主命令定义的环境变量，但此部分允许您添加新变量或覆盖现有变量。

```yaml
services:
  test:
    post_start:
      - command: ./do_something_on_startup.sh
        user: root
        privileged: true
        environment:
          - FOO=BAR
```

有关更多信息，请参阅[使用生命周期钩子](/compose/how-tos/lifecycle)。

### pre_start

> **需要：** Docker Compose [5.3.0](https://github.com/docker/compose/releases/tag/v5.3.0) 及更高版本

`pre_start` 定义在服务容器启动之前运行的一系列初始化容器。每个步骤按声明顺序运行至完成，服务容器仅在每个步骤都退出 `0` 后才启动。非零退出会导致服务及其依赖项的启动失败。

与在运行的服务容器内运行命令的 `post_start` 和 `pre_stop` 不同，每个 `pre_start` 步骤都在其自己的临时容器中运行，该容器在服务容器创建之后但在其启动之前创建。

`pre_start` 步骤是完整的[容器规范](/reference/compose-file/container-spec)，因此您可以在步骤上声明任何容器属性。该步骤从服务继承它未声明的每个属性。`pre_start` 容器是服务容器，其中镜像、命令和步骤声明的任何其他内容都被替换。特别是：

- `image`：如果省略，则使用父服务的镜像。
- `command`：当所选镜像的入口点已运行预期命令时为可选。
- `environment`：步骤继承服务主命令的环境。声明的值会附加到继承的值或覆盖它们。
- `volumes`：如果省略，步骤共享服务的声明卷挂载。重新声明挂载会覆盖步骤挂载它的方式，例如在服务以只读方式挂载的位置以读写方式挂载。

重新声明继承的属性遵循与[合并 Compose 文件](/reference/compose-file/merge)相同的规则：映射合并，标量替换，序列追加，并且 `!reset` 和 `!override` 标签可用。

仅适用于编排工作负载的属性不是容器规范的一部分，因此您不能在步骤上声明它们。这些包括 `ports`、`healthcheck`、`depends_on` 和 `build`。[工作负载规范](/reference/compose-file/workload-spec)定义了它们。

除了容器属性外，步骤还支持：

- `per_replica`：步骤是每个服务副本运行一次（`true`），还是在任何副本启动之前为整个服务运行一次（`false`，默认值）。将其设置为 `true` 用于按实例工作，例如初始化副本的匿名卷或注册每个副本的网络身份。

`pre_start` 步骤仅在满足服务的 `depends_on` 条件后运行，因此步骤可以像主服务命令一样依赖这些依赖项。`pre_start` 容器加入与服务相同的网络，因此它可以访问 `depends_on` 中声明的服务，并共享服务的声明卷挂载，以便它在共享卷中生成的文件对服务可见。

使用 `per_replica: false` 和扩展服务时，只有跨副本共享的挂载（命名卷、绑定挂载）可用。按实例挂载（`tmpfs`、匿名卷）无法通过单次运行寻址。这不是错误。步骤在没有访问按实例挂载的情况下运行。`per_replica: false` 步骤必须与服务共享的数据属于命名卷或绑定挂载。

已为其当前定义成功的 `pre_start` 步骤不会在后续的 `up` 中重新运行，也不会在服务容器根据其 `restart` 策略重新启动时重新运行。当其定义更改、先前运行未成功或服务被重新创建时，步骤会再次运行。例如，在服务配置更改或显式强制重新创建之后。

```yaml
services:
  app:
    image: myapp:latest
    depends_on:
      db:
        condition: service_healthy
    pre_start:
      - command: ["./manage.py", "migrate"]
      - image: busybox
        command: sh -c 'chown -R 1000:1000 /data'
    volumes:
      - data:/data

  db:
    image: postgres:16

volumes:
  data:
```

### `pre_stop`

> **需要：** Docker Compose [2.30.0](https://github.com/docker/compose/releases/tag/v2.30.0) 及更高版本

`pre_stop` 定义在容器停止之前运行的一系列生命周期钩子。如果容器自行停止或突然终止，这些钩子将不会运行。

配置等同于 [`post_start`](#post_start)。

### `profiles`

`profiles` 定义服务在其下启用的命名配置文件列表。如果未分配，则服务始终启动，但如果已分配，则仅在激活配置文件时才启动。

如果存在，`profiles` 遵循正则表达式格式 `[a-zA-Z0-9][a-zA-Z0-9_.-]+`。

```yaml
services:
  frontend:
    image: frontend
    profiles: ["frontend"]

  phpmyadmin:
    image: phpmyadmin
    depends_on:
      - db
    profiles:
      - debug
```

### `provider`

> **需要：** Docker Compose [2.36.0](https://github.com/docker/compose/releases/tag/v2.36.0) 及更高版本

`provider` 可用于定义 Compose 不会直接管理的服务。Compose 将服务生命周期委托给专用或第三方组件。

```yaml
  database:
    provider:
      type: awesomecloud
      options:
        type: mysql
        foo: bar
  app:
    image: myapp
    depends_on:
       - database
```

当 Compose 运行应用程序时，使用 `awesomecloud` 二进制文件来管理 `database` 服务设置。
依赖服务 `app` 接收以服务名称为前缀的附加环境变量，以便它可以访问资源。

为了说明，假设 `awesomecloud` 执行产生了变量 `URL` 和 `API_KEY`，`app` 服务将使用环境变量 `DATABASE_URL` 和 `DATABASE_API_KEY` 运行。

当 Compose 停止应用程序时，使用 `awesomecloud` 二进制文件来管理 `database` 服务拆除。

Compose 用于将服务生命周期委托给外部二进制文件的机制在 [Compose 可扩展性文档](https://github.com/docker/compose/tree/main/docs/extension.md)中描述。

有关使用 `provider` 属性的更多信息，请参阅[使用提供者服务](/compose/how-tos/provider-services)。

#### `type`

`type` 属性是必需的。它定义 Compose 用于管理设置和拆除生命周期事件的外部组件。

#### `options`

`options` 特定于所选提供者，不由 compose 规范验证

### `restart`

`restart` 定义平台在容器终止时应用的策略。

- `no`：默认重启策略。在任何情况下都不重启容器。
- `always`：策略始终重启容器，直到将其删除。
- `on-failure[:max-retries]`：如果退出代码指示错误，则策略重启容器。可选地，限制 Docker 守护进程尝试的重启重试次数。
- `unless-stopped`：策略无论退出代码如何都重启容器，但在服务停止或删除时停止重启。

```yml
    restart: "no"
    restart: always
    restart: on-failure
    restart: on-failure:3
    restart: unless-stopped
```

您可以在 Docker run 参考页面的[重启策略 (--restart)](/reference/cli/docker/container/run#restart) 部分中找到有关重启策略的更详细信息。

### `scale`

`scale` 指定为此服务部署的默认容器数量。
当两者都设置时，`scale` 必须与 [Deploy 规范](/reference/compose-file/deploy#replicas)中的 `replicas` 属性一致。
