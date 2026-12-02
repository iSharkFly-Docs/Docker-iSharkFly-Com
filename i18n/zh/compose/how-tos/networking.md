---
title: Compose 中的网络
description: Docker Compose 如何在容器之间设置网络
---

# Compose 中的网络

Compose 默认为你处理网络,但在你需要时提供细粒度控制。本页解释了默认网络的工作方式以及容器如何通过名称相互发现。它还涵盖了何时以及如何定义自定义网络、跨独立 Compose 项目连接服务、映射自定义主机名以及调试连接问题。

## 默认网络和服务发现

默认情况下,Compose 为你的应用程序设置一个[网络](/reference/cli/docker/network/create)。服务的每个容器都加入默认网络,并且可以被该网络上的其他容器访问,并且可以通过其服务名称被发现。此网络使用 `bridge` 驱动程序。要将服务附加到不同的 Compose 网络或外部网络,请参见[指定自定义网络](#specify-custom-networks)。要更改服务如何使用主机网络堆栈(`network_mode: host`),请参见[更改网络模式](#change-the-network-mode)。

对于大多数开发设置,默认网络就足够了。当你运行 `docker compose up` 时,Compose 会创建一个名为 `<project-name>_default` 的网络并将所有服务附加到它。每个服务都将其名称注册到内部 DNS 服务器,因此容器可以直接使用服务名称相互访问。不需要 IP 地址或手动配置。

例如,假设你的应用程序位于名为 `myapp` 的目录中,你的 `compose.yaml` 如下所示:

```yaml
services:
  web:
    build: .
    ports:
      - "8000:8000"
  db:
    image: postgres:latest
    ports:
      - "8001:5432"
```

Compose 自动将所有服务连接到默认网络,因此你不需要在 Compose 文件中显式定义 `networks`。

当你运行 `docker compose up` 时,会发生以下情况:

1. 创建一个名为 `myapp_default` 的网络。
2. 使用 `web` 的配置创建一个容器。它以名称 `web` 加入 `myapp_default`。
3. 使用 `db` 的配置创建一个容器。它以名称 `db` 加入 `myapp_default`。

现在每个容器都可以查找服务名称 `web` 或 `db` 并获取相应容器的 IP 地址。`web` 服务可以在 `postgres://db:5432` 连接到数据库。如果你的容器在本地运行,从主机机器上,同一个数据库可以在 `postgres://localhost:8001` 访问。

> [!TIP]
>
> Docker 在每次容器启动时从网络的子网动态分配容器 IP 地址,因此它们不会在重启或重新创建时保持不变。这意味着你应该始终通过名称引用服务,而不是 IP 地址。当容器被重新创建时,例如在配置更改后,它们会收到一个新的 IP 地址。服务名称保持稳定。

你的应用程序网络的名称基于"项目名称",该名称取自它所在目录的名称。你可以使用 [`--project-name` 标志](/reference/cli/docker/compose/)或 [`COMPOSE_PROJECT_NAME` 环境变量](/compose/how-tos/environment-variables/envvars#compose_project_name)覆盖项目名称。

`HOST_PORT` 和 `CONTAINER_PORT` 有不同的用途。在上面的示例中,对于 `db`,`HOST_PORT` 是 `8001`,容器端口是 `5432`(Postgres 默认值)。网络化的服务到服务通信使用 `CONTAINER_PORT`。主机端口仅在从网络外部访问服务时使用。

### 更新网络上的容器

如果你对服务进行配置更改并运行 `docker compose up` 来更新它,旧容器将被移除,新容器以不同的 IP 地址但相同的名称加入网络。正在运行的容器可以查找该名称并连接到新地址,但旧地址停止工作。

如果任何容器与旧容器有打开的连接,它们都会被关闭。每个容器都有责任检测这种情况,再次查找名称并重新连接。

## 更改网络模式

默认情况下,每个服务都加入项目的桥接网络。这是最安全的网络模式。如果你不指定 [`network_mode`](/reference/compose-file/container-spec#network_mode),这就是你正在创建的网络类型。

你可以在每个服务的基础上覆盖网络模式。`network_mode` 选项接受以下值:

- `host`:容器共享主机的网络堆栈。不需要或不支持端口映射,服务名称 DNS 解析不起作用。用于需要直接访问主机接口的系统级工具,如网络监视器。使用 `network_mode: host` 的容器可以访问所有主机端口并观察主机上的所有网络流量。仅在真正需要时使用它。
- `none`:关闭所有容器网络。
- `service:{name}`:通过引用其服务名称使容器能够访问指定的容器。
- `container:{name}`:通过引用其容器 ID 使容器能够访问指定的容器。

你可以在单个项目中混合使用模式:

```yaml
services:
  app:
    image: myapp
    networks:
      - isolated
    ports:
      - "3000:3000"

  monitoring:
    image: netdata/netdata
    network_mode: host   # 可以监视主机系统和所有主机端口

networks:
  isolated:
    driver: bridge
```

## 指定自定义网络

你可以使用顶级 `networks` 键指定自己的网络,而不是仅使用默认的应用程序网络。这允许你创建更复杂的拓扑并指定[自定义网络驱动程序](/engine/extend/plugins_network)和选项。你还可以使用它将服务连接到不由 Compose 管理的外部创建的网络。

每个服务可以使用服务级 `networks` 键指定要连接到哪些网络,该键是引用顶级 `networks` 键下条目的名称列表。

以下示例显示了一个定义两个自定义网络的 Compose 文件。`proxy` 服务与 `db` 服务隔离,因为它们不共享一个公共网络。只有 `app` 可以与两者通信。

```yaml
services:
  proxy:
    build: ./proxy
    networks:
      - frontend
  app:
    build: ./app
    networks:
      - frontend
      - backend
  db:
    image: postgres:latest
    networks:
      - backend

networks:
  frontend:
    driver: bridge   # 指定驱动程序选项
    driver_opts:
      com.docker.network.bridge.host_binding_ipv4: "127.0.0.1"
  backend:
    driver: custom-driver  # 使用自定义驱动程序
```

可以通过为每个附加的网络设置 [ipv4_address 和/或 ipv6_address](/reference/compose-file/container-spec#ipv4_address-ipv6_address) 来配置具有静态 IP 地址的网络。

网络还可以被赋予[自定义名称](/reference/compose-file/networks#name):

```yaml
services:
  # ...
networks:
  frontend:
    name: custom_frontend
    driver: custom-driver-1
```

### 内部网络

在网络上设置 `internal: true` 会创建它而不连接到主机的网络接口。它没有用于外部连接的默认网关。这对于应该完全无法从容器网络外部访问的服务(如数据库)很有用:

```yaml
services:
  cache:
    image: redis
    networks:
      - isolated

  worker:
    image: myworker
    networks:
      - isolated
      - public

networks:
  isolated:
    internal: true   # 无外部连接
  public:   # 标准桥接网络,由 Compose 在 docker compose up 时创建
```

请注意,连接到内部和非内部网络的服务(如上面的 `worker`)仍然可以通过非内部网络 `public` 访问互联网。

### 配置默认网络

你还可以通过在 `networks` 下定义一个名为 `default` 的条目来更改应用程序范围的默认网络的设置,而不是或除了指定自己的网络:

```yaml
services:
  web:
    build: .
    ports:
      - "8000:8000"
  db:
    image: postgres:latest

networks:
  default:
    driver: custom-driver-1   # 使用自定义驱动程序
```

## 使用现有的外部网络

如果你使用 `docker network create` 手动创建了桥接网络,则可以通过将网络标记为 [`external`](/reference/compose-file/networks#external) 来将 Compose 服务连接到它:

```yaml
services:
  # ...
networks:
  network1:
    name: my-pre-existing-network
    external: true
```

Compose 不会创建 `<project-name>_default`,而是寻找名为 `my-pre-existing-network` 的网络并将你的容器连接到它。

### 连接多个 Compose 项目

当独立 Compose 项目中的服务需要通信时,外部网络特别有用。创建一个共享网络一次,然后在每个项目中将其引用为外部网络:

```bash
docker network create inter-project
```

backend-compose.yaml:

```yaml
services:
  api:
    image: myapi:latest
    networks:
      - shared
      - default   # 也保留项目的内部网络

networks:
  shared:
    external: true
    name: inter-project
```

frontend-compose.yaml:

```yaml
services:
  web:
    image: myfrontend:latest
    environment:
      API_URL: http://api:8080   # 通过服务名称引用
    networks:
      - shared

networks:
  shared:
    external: true
    name: inter-project
```

在同一外部网络上的服务可以通过服务名称相互访问,就像单个项目中的服务一样。

> [!IMPORTANT]
>
> 外部网络必须在你运行 `docker compose up` 之前存在。如果不存在,Compose 会失败并显示 `Network not found` 错误。始终首先使用 `docker network create` 创建它。

## 混合网络

服务可以同时属于外部共享网络和其自己的项目内部网络。这允许你只公开需要从其他项目访问的服务,同时保持其他所有内容(如数据库)完全隔离:

```yaml
services:
  api:
    image: myapp-api
    networks:
      - shared     # 可从其他项目访问
      - internal   # 也可以访问数据库

  database:
    image: postgres:latest
    networks:
      - internal   # 不在共享网络上公开

networks:
  shared:
    name: inter-project
    external: true
  internal: {}     # 项目特定,隔离
```

## 使用 `extra_hosts` 自定义 DNS

你可以使用 [`extra_hosts`](/reference/compose-file/container-spec#extra_hosts) 将自定义主机名到 IP 的映射添加到容器的 `/etc/hosts` 文件中。当服务需要解析未在 Docker 内部 DNS 中注册的主机名时,这很有用。例如,固定 IP 依赖项或暂存端点:

```yaml
services:
  app:
    image: myapp
    extra_hosts:
      - "api.staging:192.168.1.100"
      - "cache.internal:192.168.1.101"
```

要将主机名动态映射到主机的 IP,请使用特殊的 `host-gateway` 值:

```yaml
services:
  app:
    image: myapp
    extra_hosts:
      - "host.docker.internal:host-gateway"
```

在 Linux 上,`host-gateway` 解析为默认桥接网络上主机的 IP。在 Mac 和 Windows 上,Docker 自动提供此功能,`host-gateway` 解析为与 `host.docker.internal` 相同的内部 IP 地址。

你还可以从环境变量驱动 `extra_hosts`,这使得在每个环境中将服务指向不同的目标变得容易:

```yaml
services:
  app:
    image: myapp
    extra_hosts:
      - "api.service:${API_HOST:-127.0.0.1}"
      - "auth.service:${AUTH_HOST:-127.0.0.1}"
```

其中 `.env.development` 可能设置 `API_HOST=localhost`,生产环境文件可能设置 `API_HOST=10.0.1.50`。

要验证注入了什么,请检查容器内的 hosts 文件:

```bash
$ docker compose exec app cat /etc/hosts
```

## 多主机网络

在启用了 [Swarm 模式](/engine/swarm/)的 Docker Engine 上部署 Compose 应用程序时,你可以使用内置的 `overlay` 驱动程序来启用多主机通信。覆盖网络始终创建为 `attachable`。你可以选择将 [`attachable`](/reference/compose-file/networks#attachable) 属性设置为 `false`。

要了解更多信息,请参见[覆盖网络驱动程序文档](/engine/network/drivers/overlay)。

## 链接容器

链接允许你定义从另一个服务可访问服务的额外别名。对于基本的服务到服务通信,它们不是必需的。默认情况下,任何服务都可以在该服务的名称处访问任何其他服务。在下面的示例中,`db` 可以从 `web` 通过主机名 `db` 和 `database` 访问:

```yaml
services:
  web:
    build: .
    links:
      - "db:database"
  db:
    image: postgres:latest
```

有关更多信息,请参见[链接参考](/reference/compose-file/services#links)。

## 调试

当服务无法访问另一个服务时,请按顺序执行以下步骤:首先确认网络配置看起来正确,然后确认容器实际上已附加,然后测试实时连接。

### 检查端口映射

要找出哪个主机端口映射到容器端口,请使用 `docker compose port`:

```bash
# 哪个主机端口映射到 db 上的容器端口 5432?
$ docker compose port db 5432
# 输出: 0.0.0.0:8001
```

这在使用动态端口映射时特别有用,其中主机端口在每次 `docker compose up` 时都会更改:

```yaml
services:
  web:
    image: nginx
    ports:
      - "80"   # Docker 动态分配主机端口
```

```bash
$ docker compose port web 80
# 输出: 0.0.0.0:55432
```

当你扩展服务时,每个副本都会获得自己的动态端口。使用 `--index` 查询特定副本:

```bash
$ docker compose up -d --scale web=3

$ docker compose port --index=1 web 80   # 输出: 0.0.0.0:55001
$ docker compose port --index=2 web 80   # 输出: 0.0.0.0:55002
$ docker compose port --index=3 web 80   # 输出: 0.0.0.0:55003
```

默认情况下,`docker compose port` 查找 TCP 映射。如果服务在同一端口上同时公开 TCP 和 UDP,请使用 `--protocol`:

```bash
$ docker compose port --protocol=udp myservice 53
```

### 验证网络成员资格

要检查哪些容器附加到网络(在跨外部或自定义网络排查连接问题时很有用):

```bash
$ docker network inspect <network-name>
```

### 检查连接性

如果网络成员资格看起来正确但服务仍然无法相互访问,请使用 `docker compose exec` 从正在运行的容器内部测试连接。

## 进一步参考信息

有关可用网络配置选项的完整详细信息,请参见以下参考:

- [顶级 `networks` 元素](/reference/compose-file/networks)
- [服务级 `networks` 属性](/reference/compose-file/container-spec#networks)
