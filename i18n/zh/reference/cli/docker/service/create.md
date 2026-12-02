---
title: docker service create
description: 创建新服务
---

# docker service create

**描述：** 创建新服务

**用法：** `docker service create [OPTIONS] IMAGE [COMMAND] [ARG...]`

**编排器：** Swarm

## 描述

根据指定的参数创建服务。

> [!NOTE]
> 这是一个集群管理命令，必须在集群管理节点上执行。要了解管理节点和工作节点，请参阅文档中的
> [集群模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cap-add` |  | API 1.41+ 添加 Linux 功能 |
| `--cap-drop` |  | API 1.41+ 移除 Linux 功能 |
| `--config` |  | API 1.30+ 指定要公开给服务的配置 |
| `--constraint` |  | 放置约束 |
| `--container-label` |  | 容器标签 |
| `--credential-spec` |  | API 1.29+ 托管服务账户的凭据规范（仅限 Windows） |
| `-d`, `--detach` |  | API 1.29+ 立即退出而不是等待服务收敛 |
| `--dns` |  | API 1.25+ 设置自定义 DNS 服务器 |
| `--dns-option` |  | API 1.25+ 设置 DNS 选项 |
| `--dns-search` |  | API 1.25+ 设置自定义 DNS 搜索域 |
| `--endpoint-mode` | `vip` | 端点模式（vip 或 dnsrr） |
| `--entrypoint` |  | 覆盖镜像的默认 ENTRYPOINT |
| `-e`, `--env` |  | 设置环境变量 |
| `--env-file` |  | 从文件读取环境变量 |
| `--generic-resource` |  | 用户自定义资源 |
| `--group` |  | API 1.25+ 为容器设置一个或多个补充用户组 |
| `--health-cmd` |  | API 1.25+ 运行以检查健康状况的命令 |
| `--health-interval` |  | API 1.25+ 运行检查之间的时间间隔（ms\|s\|m\|h） |
| `--health-retries` |  | API 1.25+ 报告不健康所需的连续失败次数 |
| `--health-start-interval` |  | API 1.44+ 启动期间运行检查之间的时间间隔（ms\|s\|m\|h） |
| `--health-start-period` |  | API 1.29+ 容器初始化的启动期，在此期间不计入不稳定的重试次数（ms\|s\|m\|h） |
| `--health-timeout` |  | API 1.25+ 允许一次检查运行的最大时间（ms\|s\|m\|h） |
| `--host` |  | API 1.25+ 设置一个或多个自定义主机到 IP 的映射（host:ip） |
| `--hostname` |  | API 1.25+ 容器主机名 |
| `--init` |  | API 1.37+ 在每个服务容器内使用 init 来转发信号和回收进程 |
| `--isolation` |  | API 1.35+ 服务容器隔离模式 |
| `-l`, `--label` |  | 服务标签 |
| `--limit-cpu` |  | 限制 CPU |
| `--limit-memory` |  | 限制内存 |
| `--limit-pids` |  | API 1.41+ 限制最大进程数（默认 0 = 无限制） |
| `--log-driver` |  | 服务的日志驱动 |
| `--log-opt` |  | 日志驱动选项 |
| `--max-concurrent` |  | API 1.41+ 并发运行的作业任务数（默认等于 --replicas） |
| `--memory-swap` |  | API 1.52+ 交换字节数（-1 表示无限制） |
| `--memory-swappiness` | `-1` | API 1.52+ 调整内存交换倾向（0-100），-1 重置为默认值 |
| `--mode` | `replicated` | 服务模式（`replicated`、`global`、`replicated-job`、`global-job`） |
| `--mount` |  | 将文件系统挂载附加到服务 |
| `--name` |  | 服务名称 |
| `--network` |  | 网络附件 |
| `--no-healthcheck` |  | API 1.25+ 禁用任何容器指定的 HEALTHCHECK |
| `--no-resolve-image` |  | API 1.30+ 不查询注册表以解析镜像摘要和支持的平台 |
| `--oom-score-adj` |  | API 1.46+ 调整主机的 OOM 偏好（-1000 到 1000） |
| `--placement-pref` |  | API 1.28+ 添加放置偏好 |
| `-p`, `--publish` |  | 将端口作为节点端口发布 |
| `-q`, `--quiet` |  | 抑制进度输出 |
| `--read-only` |  | API 1.28+ 将容器的根文件系统挂载为只读 |
| `--replicas` |  | 任务数量 |
| `--replicas-max-per-node` |  | API 1.40+ 每个节点的最大任务数（默认 0 = 无限制） |
| `--reserve-cpu` |  | 预留 CPU |
| `--reserve-memory` |  | 预留内存 |
| `--restart-condition` |  | 满足条件时重启（`none`、`on-failure`、`any`）（默认 `any`） |
| `--restart-delay` |  | 重启尝试之间的延迟（ns\|us\|ms\|s\|m\|h）（默认 5s） |
| `--restart-max-attempts` |  | 放弃前的最大重启次数 |
| `--restart-window` |  | 用于评估重启策略的时间窗口（ns\|us\|ms\|s\|m\|h） |
| `--rollback-delay` |  | API 1.28+ 任务回滚之间的延迟（ns\|us\|ms\|s\|m\|h）（默认 0s） |
| `--rollback-failure-action` |  | API 1.28+ 回滚失败时的操作（`pause`、`continue`）（默认 `pause`） |
| `--rollback-max-failure-ratio` |  | API 1.28+ 回滚期间容忍的失败率（默认 0） |
| `--rollback-monitor` |  | API 1.28+ 每次任务回滚后监控失败的持续时间（ns\|us\|ms\|s\|m\|h）（默认 5s） |
| `--rollback-order` |  | API 1.29+ 回滚顺序（`start-first`、`stop-first`）（默认 `stop-first`） |
| `--rollback-parallelism` | `1` | API 1.28+ 同时回滚的最大任务数（0 表示一次回滚所有任务） |
| `--secret` |  | API 1.25+ 指定要公开给服务的密钥 |
| `--stop-grace-period` |  | 强制终止容器前等待的时间（ns\|us\|ms\|s\|m\|h）（默认 10s） |
| `--stop-signal` |  | API 1.28+ 停止容器的信号 |
| `--sysctl` |  | API 1.40+ Sysctl 选项 |
| `-t`, `--tty` |  | API 1.25+ 分配伪 TTY |
| `--ulimit` |  | API 1.41+ Ulimit 选项 |
| `--update-delay` |  | 更新之间的延迟（ns\|us\|ms\|s\|m\|h）（默认 0s） |
| `--update-failure-action` |  | 更新失败时的操作（`pause`、`continue`、`rollback`）（默认 `pause`） |
| `--update-max-failure-ratio` |  | API 1.25+ 更新期间容忍的失败率（默认 0） |
| `--update-monitor` |  | API 1.25+ 每次任务更新后监控失败的持续时间（ns\|us\|ms\|s\|m\|h）（默认 5s） |
| `--update-order` |  | API 1.29+ 更新顺序（`start-first`、`stop-first`）（默认 `stop-first`） |
| `--update-parallelism` | `1` | 同时更新的最大任务数（0 表示一次更新所有任务） |
| `-u`, `--user` |  | 用户名或 UID（格式：<name\|uid>[:<group\|gid>]） |
| `--with-registry-auth` |  | 将注册表身份验证详细信息发送给集群代理 |
| `-w`, `--workdir` |  | 容器内的工作目录 |

## 示例

### 创建服务

```console
$ docker service create --name redis redis:7.4.1

dmu1ept4cxcfe8k8lhtux3ro3

$ docker service create --mode global --name redis2 redis:7.4.1

a8q9dasaafudfs8q8w32udass

$ docker service ls

ID            NAME    MODE        REPLICAS  IMAGE
dmu1ept4cxcf  redis   replicated  1/1       redis:7.4.1
a8q9dasaafud  redis2  global      1/1       redis:7.4.1
```

#### 使用私有注册表上的镜像创建服务 (--with-registry-auth) {#with-registry-auth}

如果您的镜像在需要登录的私有注册表上，请在登录后使用 `docker service create` 的 `--with-registry-auth` 标志。如果您的镜像存储在 `registry.example.com`（一个私有注册表）上，请使用如下命令：

```console
$ docker login registry.example.com

$ docker service  create \
  --with-registry-auth \
  --name my_service \
  registry.example.com/acme/my_image:latest
```

这会将登录令牌从本地客户端传递给部署服务的集群节点，使用加密的 WAL 日志。有了这些信息，节点能够登录到注册表并拉取镜像。

### 创建具有 5 个副本任务的服务 (--replicas) {#replicas}

使用 `--replicas` 标志为复制服务设置副本任务的数量。以下命令创建一个具有 `5` 个副本任务的 `redis` 服务：

```console
$ docker service create --name redis --replicas=5 redis:7.4.1

4cdgfyky7ozwh3htjfw0d12qv
```

上述命令设置服务的*期望*任务数量。尽管命令立即返回，但服务的实际扩展可能需要一些时间。`REPLICAS` 列显示服务的实际和期望副本任务数量。

在以下示例中，期望状态是 `5` 个副本，但当前 `RUNNING` 任务数量是 `3`：

```console
$ docker service ls

ID            NAME   MODE        REPLICAS  IMAGE
4cdgfyky7ozw  redis  replicated  3/5       redis:7.4.1
```

一旦所有任务都创建并 `RUNNING`，实际任务数量等于期望数量：

```console
$ docker service ls

ID            NAME   MODE        REPLICAS  IMAGE
4cdgfyky7ozw  redis  replicated  5/5       redis:7.4.1
```

### 创建具有密钥的服务 (--secret) {#secret}

使用 `--secret` 标志让容器访问
[密钥](/reference/cli/docker/secret/create)。

创建指定密钥的服务：

```console
$ docker service create --name redis --secret secret.json redis:7.4.1

4cdgfyky7ozwh3htjfw0d12qv
```

创建指定密钥、目标、用户/组 ID 和模式的服务：

```console
$ docker service create --name redis \
    --secret source=ssh-key,target=ssh \
    --secret source=app-key,target=app,uid=1000,gid=1001,mode=0400 \
    redis:7.4.1

4cdgfyky7ozwh3htjfw0d12qv
```

要授予服务访问多个密钥，请使用多个 `--secret` 标志。

如果未指定目标，密钥位于容器中的 `/run/secrets`。如果未指定目标，密钥的名称将用作容器中内存文件的名称。如果指定了目标，则将其用作文件名。在上面的示例中，为每个指定的密钥目标创建了两个文件：`/run/secrets/ssh` 和 `/run/secrets/app`。

### 创建具有配置的服务 (--config) {#config}

使用 `--config` 标志让容器访问
[配置](/reference/cli/docker/config/create)。

创建具有配置的服务。配置将挂载到 `redis-config`，由在容器内运行命令的用户（通常是 `root`）拥有，并具有文件模式 `0444` 或全局可读。您可以将 `uid` 和 `gid` 指定为数字 ID 或名称。使用名称时，提供的组/用户名称必须预先存在于容器中。`mode` 指定为 4 位数字序列，例如 `0755`。

```console
$ docker service create --name=redis --config redis-conf redis:7.4.1
```

创建具有配置的服务并指定目标位置和文件模式：

```console
$ docker service create --name redis \
  --config source=redis-conf,target=/etc/redis/redis.conf,mode=0400 redis:7.4.1
```

要授予服务访问多个配置，请使用多个 `--config` 标志。

如果未指定目标，配置位于容器中的 `/`。如果未指定目标，配置的名称将用作容器中文件的名称。如果指定了目标，则将其用作文件名。

### 创建具有滚动更新策略的服务 {#update-delay}

```console
$ docker service create \
  --replicas 10 \
  --name redis \
  --update-delay 10s \
  --update-parallelism 2 \
  redis:7.4.1
```

当您运行[服务更新](/reference/cli/docker/service/update)时，调度器一次最多更新 2 个任务，更新之间有 `10s` 的间隔。有关更多信息，请参阅[滚动更新教程](/engine/swarm/swarm-tutorial/rolling-update)。

### 设置环境变量 (-e, --env) {#env}

这为服务中的所有任务设置环境变量。例如：

```console
$ docker service create \
  --name redis_2 \
  --replicas 5 \
  --env MYVAR=foo \
  redis:7.4.1
```

要指定多个环境变量，请指定多个 `--env` 标志，每个标志都有单独的键值对。

```console
$ docker service create \
  --name redis_2 \
  --replicas 5 \
  --env MYVAR=foo \
  --env MYVAR2=bar \
  redis:7.4.1
```

### 创建具有特定主机名的服务 (--hostname) {#hostname}

此选项将 docker 服务容器主机名设置为特定字符串。例如：

```console
$ docker service create --name redis --hostname myredis redis:7.4.1
```

### 在服务上设置元数据 (-l, --label) {#label}

标签是应用于服务的元数据的 `key=value` 对。要使用两个标签标记服务：

```console
$ docker service create \
  --name redis_2 \
  --label com.example.foo="bar" \
  --label bar=baz \
  redis:7.4.1
```

有关标签的更多信息，请参阅[应用自定义元数据](https://docs.docker.com/config/labels-custom-metadata/)。

### 添加绑定挂载、卷或内存文件系统 (--mount) {#mount}

Docker 支持三种不同类型的挂载，它们允许容器从主机操作系统上的文件或目录读取或写入，或者在内存文件系统上读取或写入。这些类型是数据卷（通常简称为卷）、绑定挂载、tmpfs 和命名管道。

**绑定挂载**使主机上的文件或目录对挂载它的容器可用。绑定挂载可以是只读或读写的。例如，容器可能通过绑定挂载主机的 `/etc/resolv.conf` 来共享主机的 DNS 信息，或者容器可能将日志写入主机的 `/var/log/myContainerLogs` 目录。如果您使用绑定挂载，并且主机和容器对权限、访问控制或其他此类详细信息有不同的概念，您将遇到可移植性问题。

**命名卷**是一种将容器所需的持久数据与用于创建容器的镜像和主机机器解耦的机制。命名卷由 Docker 创建和管理，即使当前没有容器使用它，命名卷也会持久存在。命名卷中的数据可以在容器和主机机器之间共享，也可以在多个容器之间共享。Docker 使用*卷驱动*来创建、管理和挂载卷。您可以使用 Docker 命令备份或恢复卷。

**tmpfs** 在容器内挂载 tmpfs 以存储易失性数据。

**npipe** 将命名管道从主机挂载到容器中。

考虑这样一种情况：您的镜像启动一个轻量级 Web 服务器。您可以使用该镜像作为基础镜像，将网站的 HTML 文件复制进去，并将其打包到另一个镜像中。每次网站更改时，您都需要更新新镜像并重新部署所有为您的网站提供服务的容器。更好的解决方案是将网站存储在命名卷中，该卷在每个 Web 服务器容器启动时附加到它们。要更新网站，您只需更新命名卷即可。

有关命名卷的更多信息，请参阅[数据卷](https://docs.docker.com/storage/volumes/)。

下表描述了适用于服务中的绑定挂载和命名卷的选项：

<table>
  <tr>
    <th>选项</th>
    <th>必需</th>
    <th>描述</th>
  </tr>
  <tr>
    <td><b>type</b></td>
    <td></td>
    <td>
      <p>挂载类型，可以是 &lt;tt>volume&lt;/tt>、&lt;tt>bind&lt;/tt>、&lt;tt>tmpfs&lt;/tt> 或 &lt;tt>npipe&lt;/tt>。如果未指定类型，则默认为 &lt;tt>volume&lt;/tt>。</p>
      <ul>
        <li>&lt;tt>volume&lt;/tt>：将<a href="/reference/cli/docker/volume/create">托管卷</a>挂载到容器中。</li> <li>&lt;tt>bind&lt;/tt>：
        将主机上的目录或文件绑定挂载到容器中。</li>
        <li>&lt;tt>tmpfs&lt;/tt>：在容器中挂载 tmpfs</li>
        <li>&lt;tt>npipe&lt;/tt>：将主机上的命名管道挂载到容器中（仅限 Windows 容器）。</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td><b>src</b> 或 <b>source</b></td>
    <td>对于 &lt;tt>type=bind&lt;/tt> 和 &lt;tt>type=npipe&lt;/tt></td>
    <td>
      <ul>
        <li>
         &lt;tt>type=volume&lt;/tt>：&lt;tt>src&lt;/tt> 是指定卷名称的可选方式（例如，&lt;tt>src=my-volume&lt;/tt>）。
          如果命名卷不存在，它将自动创建。如果未指定 &lt;tt>src&lt;/tt>，卷将被分配一个随机名称，该名称在主机上保证唯一，但可能不是集群范围内唯一的。
          随机命名的卷具有与其容器相同的生命周期，并在<i>容器</i>销毁时销毁（即在 &lt;tt>service update&lt;/tt> 时，或者在扩展或重新平衡服务时）
        </li>
        <li>
          &lt;tt>type=bind&lt;/tt>：&lt;tt>src&lt;/tt> 是必需的，并指定要绑定挂载的文件或目录的绝对路径
          （例如，&lt;tt>src=/path/on/host/&lt;/tt>）。如果文件或目录不存在，则会产生错误。
        </li>
        <li>
          &lt;tt>type=tmpfs&lt;/tt>：不支持 &lt;tt>src&lt;/tt>。
        </li>
      </ul>
    </td>
  </tr>
  <tr>
    <td><p><b>dst</b> 或 <b>destination</b> 或 <b>target</b></p></td>
    <td>是</td>
    <td>
      <p>容器内的挂载路径，例如 &lt;tt>/some/path/in/container/&lt;/tt>。
      如果该路径在容器的文件系统中不存在，引擎会在挂载卷或绑定挂载之前在指定位置创建一个目录。</p>
    </td>
  </tr>
  <tr>
    <td><p><b>readonly</b> 或 <b>ro</b></p></td>
    <td></td>
    <td>
      <p>除非在挂载绑定或卷时给出 &lt;tt>readonly&lt;/tt> 选项，否则引擎会将绑定和卷挂载为 &lt;tt>read-write&lt;/tt>。请注意，为绑定挂载设置 &lt;tt>readonly&lt;/tt> 可能不会使其子挂载变为 &lt;tt>readonly&lt;/tt>，具体取决于内核版本。另请参阅 &lt;tt>bind-recursive&lt;/tt>。</p>
      <ul>
        <li>&lt;tt>true&lt;/tt> 或 &lt;tt>1&lt;/tt> 或无值：将绑定或卷挂载为只读。</li>
        <li>&lt;tt>false&lt;/tt> 或 &lt;tt>0&lt;/tt>：将绑定或卷挂载为读写。</li>
      </ul>
    </td>
  </tr>
</table>

#### 绑定挂载选项

以下选项只能用于绑定挂载（`type=bind`）：


<table>
  <tr>
    <th>选项</th>
    <th>描述</th>
  </tr>
  <tr>
    <td><b>bind-propagation</b></td>
    <td>
      <p>请参阅<a href="#bind-propagation">绑定传播部分</a>。</p>
    </td>
  </tr>
  <tr>
    <td><b>consistency</b></td>
    <td>
      <p>挂载的一致性要求；以下之一 </p>
      <ul>
       <li>&lt;tt>default&lt;/tt>：等同于 &lt;tt>consistent&lt;/tt>。</li>
       <li>&lt;tt>consistent&lt;/tt>：完全一致性。容器运行时和主机始终保持挂载的相同视图。</li>
       <li>&lt;tt>cached&lt;/tt>：主机对挂载的视图是权威的。在主机上进行的更新在容器内可见之前可能会有延迟。</li>
       <li>&lt;tt>delegated&lt;/tt>：容器运行时对挂载的视图是权威的。在容器中进行的更新在主机上可见之前可能会有延迟。</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td><b>bind-recursive</b></td>
    <td>
      默认情况下，子挂载也会递归地绑定挂载。但是，当使用 &lt;tt>readonly&lt;/tt> 选项配置绑定挂载时，这种行为可能会令人困惑，因为子挂载可能不会挂载为只读，具体取决于内核版本。
      设置 &lt;tt>bind-recursive&lt;/tt> 以控制递归绑定挂载的行为。<br />
      <br />
      值是以下之一：<br />
      <br />
      <ul>
        <li><&lt;tt>enabled&lt;/tt>：启用递归绑定挂载。
        如果内核是 v5.12 或更高版本，只读挂载会递归地变为只读。
        否则，它们不会递归地变为只读。</li>
        <li><&lt;tt>disabled&lt;/tt>：禁用递归绑定挂载。</li>
        <li><&lt;tt>writable&lt;/tt>：启用递归绑定挂载。
        只读挂载不会递归地变为只读。</li>
        <li><&lt;tt>readonly&lt;/tt>：启用递归绑定挂载。
        如果内核是 v5.12 或更高版本，只读挂载会递归地变为只读。
        否则，引擎会引发错误。</li>
      </ul>
      如果未指定该选项，则默认行为对应于设置 &lt;tt>enabled&lt;/tt>。
    </td>
  </tr>
  <tr>
    <td><b>bind-create-src</b></td>
    <td>
      默认情况下，绑定挂载要求源路径存在于守护进程主机上。这与 &lt;tt>-v&lt;/tt> 标志有很大不同，后者如果源路径不存在则会创建它。<br />
      <br />
      如果源路径在守护进程主机上不存在，则设置 &lt;tt>bind-create-src&lt;/tt> 以在守护进程主机上创建源路径。<br />
      <br />
      值是可选的：<br />
      <br />
      <ul>
        <li>&lt;tt>true&lt;/tt> 或 &lt;tt>1&lt;/tt>：如果源路径在守护进程主机上不存在，则创建它。</li>
        <li>&lt;tt>false&lt;/tt> 或 &lt;tt>0&lt;/tt>：默认行为。如果源路径在守护进程主机上不存在，则产生错误。</li>
      </ul>
    </td>
  </tr>
</table>

##### 绑定传播

绑定传播是指在给定绑定挂载或命名卷内创建的挂载是否可以传播到该挂载的副本。考虑一个挂载点 `/mnt`，它也挂载在 `/tmp` 上。传播设置控制 `/tmp/a` 上的挂载是否也可以在 `/mnt/a` 上可用。每个传播设置都有一个递归对应项。在递归的情况下，考虑 `/tmp/a` 也挂载为 `/foo`。传播设置控制 `/mnt/a` 和/或 `/tmp/a` 是否存在。

对于绑定挂载和卷挂载，`bind-propagation` 选项默认为 `rprivate`，并且仅可配置绑定挂载。换句话说，命名卷不支持绑定传播。

- **`shared`**：原始挂载的子挂载公开给副本挂载，副本挂载的子挂载也传播到原始挂载。
- **`slave`**：类似于共享挂载，但只在一个方向上。如果原始挂载公开子挂载，副本挂载可以看到它。但是，如果副本挂载公开子挂载，原始挂载无法看到它。
- **`private`**：挂载是私有的。其中的子挂载不会公开给副本挂载，副本挂载的子挂载也不会公开给原始挂载。
- **`rshared`**：与 shared 相同，但传播也扩展到嵌套在任何原始或副本挂载点内的挂载点。
- **`rslave`**：与 `slave` 相同，但传播也扩展到嵌套在任何原始或副本挂载点内的挂载点。
- **`rprivate`**：默认值。与 `private` 相同，意味着原始或副本挂载点中的任何挂载点都不会在任一方向上传播。

有关绑定传播的更多信息，请参阅 [Linux 内核共享子树文档](https://www.kernel.org/doc/Documentation/filesystems/sharedsubtree.txt)。

#### 命名卷选项

以下选项只能用于命名卷（`type=volume`）：


<table>
  <tr>
    <th>选项</th>
    <th>描述</th>
  </tr>
  <tr>
    <td><b>volume-driver</b></td>
    <td>
      <p>用于卷的卷驱动插件的名称。默认为
      &lt;tt>"local"&lt;/tt>，以使用本地卷驱动在卷不存在时创建卷。</p>
    </td>
  </tr>
  <tr>
    <td><b>volume-label</b></td>
    <td>
      创建时应用于卷的一个或多个自定义元数据（"标签"）。例如，
      &lt;tt>volume-label=mylabel=hello-world,my-other-label=hello-mars&lt;/tt>。有关标签的更多信息，请参阅
      <a href="https://docs.docker.com/config/labels-custom-metadata/">应用自定义元数据</a>。
    </td>
  </tr>
  <tr>
    <td><b>volume-nocopy</b></td>
    <td>
      默认情况下，如果您将空卷附加到容器，并且文件或目录已存在于容器的挂载路径（&lt;tt>dst&lt;/tt>）中，引擎会将这些文件和目录复制到卷中，允许主机访问它们。设置 &lt;tt>volume-nocopy&lt;/tt> 以禁用从容器的文件系统复制文件到卷并挂载空卷。<br />
      <br />
      值是可选的：<br />
      <br />
      <ul>
        <li>&lt;tt>true&lt;/tt> 或 &lt;tt>1&lt;/tt>：如果您不提供值，则为默认值。禁用复制。</li>
        <li>&lt;tt>false&lt;/tt> 或 &lt;tt>0&lt;/tt>：启用复制。</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td><b>volume-opt</b></td>
    <td>
      特定于给定卷驱动的选项，这些选项将在创建卷时传递给驱动。选项以逗号分隔的键/值对列表提供，例如，
      &lt;tt>volume-opt=some-option=some-value,volume-opt=some-other-option=some-other-value&lt;/tt>。
      有关给定驱动的可用选项，请参阅该驱动的文档。
    </td>
  </tr>
</table>


#### tmpfs 选项

以下选项只能用于 tmpfs 挂载（`type=tmpfs`）：


<table>
  <tr>
    <th>选项</th>
    <th>描述</th>
  </tr>
  <tr>
    <td><b>tmpfs-size</b></td>
    <td>tmpfs 挂载的大小（以字节为单位）。在 Linux 中默认为无限制。</td>
  </tr>
  <tr>
    <td><b>tmpfs-mode</b></td>
    <td>tmpfs 的八进制文件模式。（例如 &lt;tt>"700"&lt;/tt> 或 &lt;tt>"0700"&lt;/tt>。）在 Linux 中默认为 &lt;tt>"1777"&lt;/tt>。</td>
  </tr>
</table>


#### "--mount" 和 "--volume" 之间的区别

`--mount` 标志支持 `docker run` 的 `-v` 或 `--volume` 标志支持的大多数选项，但有一些重要的例外：

- `--mount` 标志允许您为每个卷指定卷驱动和卷驱动选项，而无需提前创建卷。相反，`docker run` 允许您使用 `--volume-driver` 标志指定由所有卷共享的单个卷驱动。

- `--mount` 标志允许您在创建卷之前为卷指定自定义元数据（"标签"）。

- 当您将 `--mount` 与 `type=bind` 一起使用时，host-path 必须引用主机上的*现有*路径。该路径不会为您创建，如果该路径不存在，服务将失败并显示错误。您可以使用 `bind-create-src` 在源路径不存在时创建主机路径。

- `--mount` 标志不允许您使用 `Z` 或 `z` 标志重新标记卷，这些标志用于 `selinux` 标记。

#### 使用命名卷创建服务

以下示例创建使用命名卷的服务：

```console
$ docker service create \
  --name my-service \
  --replicas 3 \
  --mount type=volume,source=my-volume,destination=/path/in/container,volume-label="color=red",volume-label="shape=round" \
  nginx:alpine
```

对于服务的每个副本，引擎从部署任务的默认（"local"）卷驱动请求名为 "my-volume" 的卷。如果卷不存在，引擎会创建一个新卷并应用 "color" 和 "shape" 标签。

当任务启动时，卷挂载在容器内的 `/path/in/container/` 上。

请注意，默认（"local"）卷是本地范围的卷驱动。这意味着根据任务部署的位置，该任务要么获得一个名为 "my-volume" 的*新*卷，要么与同一服务的其他任务共享相同的 "my-volume"。多个容器写入单个共享卷可能会导致数据损坏，如果在容器内运行的软件不是设计为处理并发进程写入同一位置的。还要考虑到容器可以由集群编排器重新调度并部署在不同的节点上。

#### 创建使用匿名卷的服务

以下命令创建一个具有三个副本的服务，在 `/path/in/container` 上具有匿名卷：

```console
$ docker service create \
  --name my-service \
  --replicas 3 \
  --mount type=volume,destination=/path/in/container \
  nginx:alpine
```

在此示例中，没有为卷指定名称（`source`），因此为每个任务创建一个新卷。这保证了每个任务都有自己的卷，并且卷不在任务之间共享。匿名卷在使用它们的任务完成后将被删除。

#### 创建使用绑定挂载的主机目录的服务

以下示例在支持服务的容器中的 `/path/in/container` 处绑定挂载主机目录：

```console
$ docker service create \
  --name my-service \
  --mount type=bind,source=/path/on/host,destination=/path/in/container \
  nginx:alpine
```

### 设置服务模式 (--mode)

服务模式确定这是*复制*服务还是*全局*服务。复制服务运行指定数量的任务，而全局服务在集群中的每个活动节点上运行一个任务。放置 `--constraint` 表达式仍然适用：全局服务仅在匹配的节点上调度该任务，而不是在每个节点上。

以下命令创建全局服务：

```console
$ docker service create \
 --name redis_2 \
 --mode global \
 redis:7.4.1
```

### 指定服务约束 (--constraint) {#constraint}

您可以通过定义约束表达式来限制可以调度任务的节点集。它们适用于复制和全局服务（以及作业）。约束表达式可以使用*匹配*（`==`）或*排除*（`!=`）规则。多个约束查找满足每个表达式（AND 匹配）的节点。约束可以匹配节点或 Docker 引擎标签，如下所示：

| 节点属性             | 匹配                           | 示例                                          |
|----------------------|--------------------------------|-----------------------------------------------|
| `node.id`            | 节点 ID                        | `node.id==2ivku8v2gvtg4`                      |
| `node.hostname`      | 节点主机名                     | `node.hostname!=node-2`                       |
| `node.role`          | 节点角色（`manager`/`worker`） | `node.role==manager`                          |
| `node.platform.os`   | 节点操作系统                   | `node.platform.os==windows`                   |
| `node.platform.arch` | 节点架构                       | `node.platform.arch==x86_64`                  |
| `node.labels`        | 用户自定义节点标签             | `node.labels.security==high`                  |
| `engine.labels`      | Docker 引擎的标签              | `engine.labels.operatingsystem==ubuntu-24.04` |

`engine.labels` 应用于 Docker 引擎标签，如操作系统、驱动等。集群管理员使用 [`docker node update`](/reference/cli/docker/node/update) 命令为操作目的添加 `node.labels`。

例如，以下内容将 redis 服务的任务限制在节点类型标签等于 queue 的节点上：

```console
$ docker service create \
  --name redis_2 \
  --constraint node.platform.os==linux \
  --constraint node.labels.type==queue \
  redis:7.4.1
```

如果服务约束排除集群中的所有节点，则会打印一条消息，指出未找到合适的节点，但调度器将启动协调循环，并在合适的节点可用后部署服务。

在下面的示例中，没有找到满足约束的节点，导致服务无法与期望状态协调：

```console
$ docker service create \
  --name web \
  --constraint node.labels.region==east \
  nginx:alpine

lx1wrhhpmbbu0wuk0ybws30bc
overall progress: 0 out of 1 tasks
1/1: no suitable node (scheduling constraints not satisfied on 5 nodes)

$ docker service ls
ID                  NAME     MODE         REPLICAS   IMAGE               PORTS
b6lww17hrr4e        web      replicated   0/1        nginx:alpine
```

在集群中的节点添加 `region=east` 标签后，服务会协调，并部署期望数量的副本：

```console
$ docker node update --label-add region=east yswe2dm4c5fdgtsrli1e8ya5l
yswe2dm4c5fdgtsrli1e8ya5l

$ docker service ls
ID                  NAME     MODE         REPLICAS   IMAGE               PORTS
b6lww17hrr4e        web      replicated   1/1        nginx:alpine
```

### 指定服务放置偏好 (--placement-pref) {#placement-pref}

您可以设置服务以在不同类别的节点上均匀分配任务。这可能有用的一个示例是在一组数据中心或可用性区域之间平衡任务。下面的示例说明了这一点：

```console
$ docker service create \
  --replicas 9 \
  --name redis_2 \
  --placement-pref spread=node.labels.datacenter \
  redis:7.4.1
```

这使用 `--placement-pref` 和 `spread` 策略（当前唯一支持的策略）在 `datacenter` 节点标签的值上均匀分布任务。在此示例中，我们假设每个节点都附加了 `datacenter` 节点标签。如果集群中的节点之间存在三个不同的此标签值，则三分之一的任务将放置在与每个值关联的节点上。即使具有一个值的节点多于另一个值的节点，这也是正确的。例如，考虑以下节点集：

- 三个具有 `node.labels.datacenter=east` 的节点
- 两个具有 `node.labels.datacenter=south` 的节点
- 一个具有 `node.labels.datacenter=west` 的节点

由于我们在 `datacenter` 标签的值上分布，并且服务有 9 个副本，因此每个数据中心将最终有 3 个副本。有三个与值 `east` 关联的节点，因此每个节点将获得为此值保留的三个副本中的一个。有两个具有值 `south` 的节点，并且此值的三个副本将在它们之间分配，一个接收两个副本，另一个仅接收一个。最后，`west` 有一个节点将获得为 `west` 保留的所有三个副本。

如果一个类别中的节点（例如，那些具有 `node.labels.datacenter=south` 的节点）由于约束或资源限制而无法处理其公平份额的任务，则额外的任务将分配给其他节点（如果可能）。

放置偏好既支持引擎标签，也支持节点标签。上面的示例使用节点标签，因为标签使用 `node.labels.datacenter` 引用。要在引擎标签的值上分布，请使用 `--placement-pref spread=engine.labels.<labelname>`。

可以向服务添加多个放置偏好。这建立了偏好的层次结构，以便首先在一个类别上划分任务，然后进一步在其他类别上划分。这可能有用的一个示例是在数据中心之间公平地划分任务，然后在每个数据中心内在一组机架之间拆分任务。要添加多个放置偏好，请多次指定 `--placement-pref` 标志。顺序很重要，并且在进行调度决策时将按给定顺序应用放置偏好。

以下示例设置具有多个放置偏好的服务。首先在各个数据中心之间分布任务，然后在机架上分布（如相应标签所示）：

```console
$ docker service create \
  --replicas 9 \
  --name redis_2 \
  --placement-pref 'spread=node.labels.datacenter' \
  --placement-pref 'spread=node.labels.rack' \
  redis:7.4.1
```

使用 `docker service update` 更新服务时，`--placement-pref-add` 在所有现有放置偏好之后追加新的放置偏好。`--placement-pref-rm` 删除与参数匹配的现有放置偏好。

### 为服务指定内存需求和约束 (--reserve-memory 和 --limit-memory) {#reserve-memory}

如果您的服务需要最少量的内存才能正确运行，您可以使用 `--reserve-memory` 指定服务只应调度在有这么多内存可供预留的节点上。如果没有符合条件的节点可用，则不会调度任务，但会保持挂起状态。

以下示例要求在将服务调度到该节点上运行之前，给定节点上有 4GB 内存可用并可预留。

```console
$ docker service create --reserve-memory=4GB --name=too-big nginx:alpine
```

管理节点不会在一组容器的总预留超过该节点上可用内存的单个节点上调度这些容器。

在任务被调度并运行后，`--reserve-memory` 不会强制执行内存限制。使用 `--limit-memory` 确保任务在节点上使用不超过给定量的内存。此示例将任务使用的内存量限制为 4GB。即使您的每个节点只有 2GB 内存,任务也会被调度，因为 `--limit-memory` 是上限。

```console
$ docker service create --limit-memory=4GB --name=too-big nginx:alpine
```

使用 `--reserve-memory` 和 `--limit-memory` 不保证 Docker 不会在您的主机上使用超过您想要的内存。例如，您可以创建许多服务，其内存使用总和可能会耗尽可用内存。

您可以通过考虑主机上运行的其他（非容器化）软件来防止这种情况耗尽可用内存。如果 `--reserve-memory` 大于或等于 `--limit-memory`，Docker 不会在没有足够内存的主机上调度服务。`--limit-memory` 将限制服务的内存以保持在该限制内，因此如果每个服务都设置了内存预留和限制，Docker 服务将不太可能使主机饱和。直接在 Docker 主机上运行的其他非服务容器或应用程序仍然可能耗尽内存。

这种方法有一个缺点。预留内存也意味着您可能无法充分利用节点上可用的内存。考虑一个在正常情况下使用 100MB 内存的服务，但根据负载可能"峰值"到 500MB。为该服务预留 500MB（以保证可以为这些"峰值"提供 500MB）会导致大部分时间浪费 400MB 的内存。

简而言之，您可以采取更保守或更灵活的方法：

- **保守**：预留 500MB，并限制为 500MB。基本上，您现在将服务容器视为 VM，您可能会失去容器的一大优势，即每个主机的服务密度更大。

- **灵活**：限制为 500MB，假设如果服务需要超过 500MB，则它出现故障。在 100MB "正常" 需求和 500MB "峰值" 需求之间预留一些东西。这假设当此服务处于"峰值"时，其他服务或非容器工作负载可能不会处于峰值。

您采取的方法在很大程度上取决于工作负载的内存使用模式。在确定方法之前，您应该在正常和峰值条件下进行测试。

在 Linux 上，您还可以使用 `cgroups` 或其他相关操作系统工具在主机操作系统级别限制服务在给定主机上的总体内存占用。

### 指定每个节点的最大副本数 (--replicas-max-per-node) {#replicas-max-per-node}

使用 `--replicas-max-per-node` 标志设置可以在节点上运行的副本任务的最大数量。以下命令创建一个具有 2 个副本任务但每个节点只有一个副本任务的 nginx 服务。

这可能有用的一个示例是将任务与 `--placement-pref` 一起分配到一组数据中心，并让 `--replicas-max-per-node` 设置确保副本在维护或数据中心故障期间不会迁移到另一个数据中心。

下面的示例说明了这一点：

```console
$ docker service create \
  --name nginx \
  --replicas 2 \
  --replicas-max-per-node 1 \
  --placement-pref 'spread=node.labels.datacenter' \
  nginx
```

### 将服务附加到现有网络 (--network) {#network}

您可以使用覆盖网络连接集群内的一个或多个服务。

首先，在管理节点上使用 docker network create 命令创建覆盖网络：

```console
$ docker network create --driver overlay my-network

etjpu59cykrptrgw0z0hk5snf
```

在集群模式下创建覆盖网络后，所有管理节点都可以访问该网络。

当您创建服务并传递 `--network` 标志以将服务附加到覆盖网络时：

```console
$ docker service create \
  --replicas 3 \
  --network my-network \
  --name my-web \
  nginx

716thylsndqma81j6kkkb5aus
```

集群将 my-network 扩展到运行服务的每个节点。

同一网络上的容器可以使用[服务发现](/engine/network/drivers/overlay#container-discovery)相互访问。

`--network` 的长格式语法允许指定别名列表和驱动选项：
`--network name=my-network,alias=web1,driver-opt=field1=value1`

### 在集群外部发布服务端口 (-p, --publish) {#publish}

您可以使用 `--publish` 标志发布服务端口，使其在集群外部可用。`--publish` 标志可以采用两种不同风格的参数。短版本是位置性的，允许您指定由冒号（`:`）分隔的发布端口和目标端口。

```console
$ docker service create --name my_web --replicas 3 --publish 8080:80 nginx
```

还有一种长格式，更易于阅读，并允许您指定更多选项。长格式是首选。使用短格式时，您无法指定服务的模式。这是使用长格式的与上述服务相同的示例：

```console
$ docker service create --name my_web --replicas 3 --publish published=8080,target=80 nginx
```

您可以指定的选项是：

<table>
<thead>
<tr>
  <th>选项</th>
  <th>短语法</th>
  <th>长语法</th>
  <th>描述</th>
</tr>
</thead>
<tr>
  <td>发布端口和目标端口</td>
  <td>&lt;tt>--publish 8080:80&lt;/tt></td>
  <td>&lt;tt>--publish published=8080,target=80&lt;/tt></td>
  <td><p>
    容器内的目标端口和要将其映射到节点上的端口，使用路由网格（&lt;tt>ingress&lt;/tt>）或主机级网络。
    更多选项在此表的后面部分可用。键值语法是首选，因为它在某种程度上是自文档化的。
  </p></td>
</tr>
<tr>
  <td>mode</td>
  <td>使用短语法无法设置。</td>
  <td>&lt;tt>--publish published=8080,target=80,mode=host&lt;/tt></td>
  <td><p>
    用于绑定端口的模式，&lt;tt>ingress&lt;/tt> 或 &lt;tt>host&lt;/tt>。
    默认为 &lt;tt>ingress&lt;/tt> 以使用路由网格。
  </p></td>
</tr>
<tr>
  <td>protocol</td>
  <td>&lt;tt>--publish 8080:80/tcp&lt;/tt></td>
  <td>&lt;tt>--publish published=8080,target=80,protocol=tcp&lt;/tt></td>
  <td><p>
    要使用的协议，&lt;tt>tcp&lt;/tt>、&lt;tt>udp&lt;/tt> 或 &lt;tt>sctp&lt;/tt>。默认为
    &lt;tt>tcp&lt;/tt>。要为两种协议绑定端口，请两次指定 &lt;tt>-p&lt;/tt> 或
    &lt;tt>--publish&lt;/tt> 标志。
  </p></td>
</tr>
</table>

当您使用 `ingress` 模式发布服务端口时，集群路由网格使服务在每个节点的发布端口上可访问，无论节点上是否有该服务的任务正在运行。如果您使用 `host` 模式，端口仅在运行服务的节点上绑定，并且节点上的给定端口只能绑定一次。您只能使用长语法设置发布模式。有关更多信息，请参阅[使用集群模式路由网格](/engine/swarm/ingress)。

### 为托管服务账户提供凭据规范 (--credentials-spec) {#credentials-spec}

此选项仅用于使用 Windows 容器的服务。`--credential-spec` 必须采用 `file://<filename>` 或 `registry://<value-name>` 格式。

使用 `file://<filename>` 格式时，引用的文件必须存在于 docker 数据目录的 `CredentialSpecs` 子目录中，该目录在 Windows 上默认为 `C:\ProgramData\Docker\`。例如，指定 `file://spec.json` 会加载 `C:\ProgramData\Docker\CredentialSpecs\spec.json`。

使用 `registry://<value-name>` 格式时，凭据规范从守护进程主机上的 Windows 注册表中读取。指定的注册表值必须位于：

    HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Virtualization\Containers\CredentialSpecs


### 使用模板创建服务

您可以使用 Go 的 [text/template](https://pkg.go.dev/text/template) 包提供的语法为 `service create` 的某些标志使用模板。

支持的标志如下：

- `--hostname`
- `--mount`
- `--env`

Go 模板的有效占位符如下所示：


<table>
  <tr>
    <th>占位符</th>
    <th>描述</th>
  </tr>
  <tr>
    <td>&lt;tt>.Service.ID&lt;/tt></td>
    <td>服务 ID</td>
  </tr>
  <tr>
    <td>&lt;tt>.Service.Name&lt;/tt></td>
    <td>服务名称</td>
  </tr>
  <tr>
    <td>&lt;tt>.Service.Labels&lt;/tt></td>
    <td>服务标签</td>
  </tr>
  <tr>
    <td>&lt;tt>.Node.ID&lt;/tt></td>
    <td>节点 ID</td>
  </tr>
  <tr>
    <td>&lt;tt>.Node.Hostname&lt;/tt></td>
    <td>节点主机名</td>
  </tr>
  <tr>
    <td>&lt;tt>.Task.ID&lt;/tt></td>
    <td>任务 ID</td>
  </tr>
  <tr>
    <td>&lt;tt>.Task.Name&lt;/tt></td>
    <td>任务名称</td>
  </tr>
  <tr>
    <td>&lt;tt>.Task.Slot&lt;/tt></td>
    <td>任务插槽</td>
  </tr>
</table>


#### 模板示例

在此示例中，我们将根据服务的名称、节点的 ID 以及它所在的主机名来设置创建的容器的模板。

```console
$ docker service create \
    --name hosttempl \
    --hostname="{{.Node.Hostname}}-{{.Node.ID}}-{{.Service.Name}}"\
    busybox top

va8ew30grofhjoychbr6iot8c

$ docker service ps va8ew30grofhjoychbr6iot8c

ID            NAME         IMAGE                                                                                   NODE          DESIRED STATE  CURRENT STATE               ERROR  PORTS
wo41w8hg8qan  hosttempl.1  busybox:latest@sha256:29f5d56d12684887bdfa50dcd29fc31eea4aaf4ad3bec43daf19026a7ce69912  2e7a8a9c4da2  Running        Running about a minute ago

$ docker inspect --format="{{.Config.Hostname}}" 2e7a8a9c4da2-wo41w8hg8qanxwjwsg4kxpprj-hosttempl

x3ti0erg11rjpg64m75kej2mz-hosttempl
```

### 在 Windows 上指定隔离模式 (--isolation) {#isolation}

默认情况下，在 Windows 节点上调度的任务使用为此特定节点配置的默认隔离模式运行。要强制使用特定隔离模式，您可以使用 `--isolation` 标志：

```console
$ docker service create --name myservice --isolation=process microsoft/nanoserver
```

Windows 上支持的隔离模式是：
- `default`：使用运行任务的节点上指定的默认设置
- `process`：使用进程隔离（仅限 Windows 服务器）
- `hyperv`：使用 Hyper-V 隔离

### 创建请求通用资源的服务 (--generic-resources) {#generic-resources}

您可以使用 `--generic-resource` 标志（如果节点通告这些资源）来缩小任务可以落在的节点类型：

```console
$ docker service create \
    --name cuda \
    --generic-resource "NVIDIA-GPU=2" \
    --generic-resource "SSD=1" \
    nvidia/cuda
```

### 作为作业运行

作业是一种特殊类型的服务，旨在运行操作直到完成然后停止，而不是运行长期运行的守护进程。当属于作业的任务成功退出（返回值 0）时，任务被标记为"已完成"，并且不再运行。

作业通过使用两种模式之一启动，`replicated-job` 或 `global-job`

```console
$ docker service create --name myjob \
                        --mode replicated-job \
                        bash "true"
```

此命令将运行一个任务，该任务将使用 `bash` 镜像执行命令 `true`，该命令将返回 0 然后退出。

尽管作业最终是一种不同类型的服务，但与其他服务相比，它们有一些注意事项：

- 更新或回滚配置选项都无效。作业可以更新，但不能推出或回滚，使这些配置选项无效。
- 作业在达到 `Complete` 状态时永远不会重启。这意味着对于作业，将 `--restart-condition` 设置为 `any` 与将其设置为 `on-failure` 相同。

作业在复制和全局模式下都可用。

#### 复制作业

复制作业类似于复制服务。设置 `--replicas` 标志将指定要执行的作业的总迭代次数。

默认情况下，复制作业的所有副本将同时启动。要控制在任何时刻同时执行的副本总数，可以使用 `--max-concurrent` 标志：

```console
$ docker service create \
    --name mythrottledjob \
    --mode replicated-job \
    --replicas 10 \
    --max-concurrent 2 \
    bash "true"
```

上述命令将总共执行 10 个任务，但在任何给定时间只会运行其中 2 个。

#### 全局作业

全局作业类似于全局服务，每个匹配放置约束的节点上执行一次任务。全局作业由模式 `global-job` 表示。

请注意，在创建全局作业后，添加到集群的任何新节点都将在其上启动该作业的任务。全局作业作为一个整体没有"完成"状态，除非满足作业约束的每个节点都有一个已完成的任务。
