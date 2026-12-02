---
title: 容器规范
description: 探索服务、作业和 pre_start 初始化容器共享的所有容器属性。
---

# 容器规范

容器规范定义了单个容器的运行时配置。它是运行容器的所有内容共享的通用属性集：[服务](/reference/compose-file/services)、[作业](/reference/compose-file/jobs) 以及 [`pre_start`](/reference/compose-file/services#pre_start) 声明的初始化容器。

仅适用于编排工作负载的属性，例如 `build`、`ports` 和 `healthcheck`，不属于容器规范的一部分。[工作负载规范](/reference/compose-file/workload-spec)定义了这些属性。

## 属性

<!-- vale off(Docker.HeadingSentenceCase.yml) -->

### `annotations`

`annotations` 为容器定义注释。`annotations` 可以使用数组或映射。

```yml
annotations:
  com.example.foo: bar
```

```yml
annotations:
  - com.example.foo=bar
```

### `blkio_config`

`blkio_config` 定义一组配置选项，用于为服务设置块 I/O 限制。

```yml
services:
  foo:
    image: busybox
    blkio_config:
       weight: 300
       weight_device:
         - path: /dev/sda
           weight: 400
       device_read_bps:
         - path: /dev/sdb
           rate: '12mb'
       device_read_iops:
         - path: /dev/sdb
           rate: 120
       device_write_bps:
         - path: /dev/sdb
           rate: '1024k'
       device_write_iops:
         - path: /dev/sdb
           rate: 30
```

#### `device_read_bps`, `device_write_bps`

为给定设备的读/写操作设置每秒字节数限制。
列表中的每一项必须有两个键：

- `path`：定义受影响设备的符号路径。
- `rate`：作为表示字节数的整数值或表示字节值的字符串。

#### `device_read_iops`, `device_write_iops`

为给定设备的读/写操作设置每秒操作数限制。
列表中的每一项必须有两个键：

- `path`：定义受影响设备的符号路径。
- `rate`：作为表示每秒允许操作数的整数值。

#### `weight`

修改相对于其他服务分配给服务的带宽比例。
取 10 到 1000 之间的整数值，默认值为 500。

#### `weight_device`

按设备微调带宽分配。列表中的每一项必须有两个键：

- `path`：定义受影响设备的符号路径。
- `weight`：10 到 1000 之间的整数值。

### `cpu_count`

`cpu_count` 定义服务容器可用的 CPU 数量。

### `cpu_percent`

`cpu_percent` 定义可用 CPU 的可用百分比。

### `cpu_shares`

`cpu_shares` 定义服务容器相对于其他容器的相对 CPU 权重，作为整数值。

### `cpu_period`

`cpu_period` 配置基于 Linux 内核的平台上的 CPU CFS（完全公平调度器）周期。

### `cpu_quota`

`cpu_quota` 配置基于 Linux 内核的平台上的 CPU CFS（完全公平调度器）配额。

### `cpu_rt_runtime`

`cpu_rt_runtime` 为支持实时调度器的平台配置 CPU 分配参数。它可以是使用微秒作为单位的整数值或[持续时间](/reference/compose-file/extension#specifying-durations)。

```yml
 cpu_rt_runtime: '400ms'
 cpu_rt_runtime: '95000'
```

### `cpu_rt_period`

`cpu_rt_period` 为支持实时调度器的平台配置 CPU 分配参数。它可以是使用微秒作为单位的整数值或[持续时间](/reference/compose-file/extension#specifying-durations)。

```yml
 cpu_rt_period: '1400us'
 cpu_rt_period: '11000'
```

### `cpus`

`cpus` 定义要分配给服务容器的（可能是虚拟的）CPU 数量。这是一个分数。
`0.000` 表示没有限制。

设置时，`cpus` 必须与[部署规范](/reference/compose-file/deploy#cpus)中的 `cpus` 属性一致。

### `cpuset`

`cpuset` 定义允许执行的显式 CPU。可以是范围 `0-3` 或列表 `0,1`

### `cap_add`

`cap_add` 指定要添加的容器[能力](https://man7.org/linux/man-pages/man7/capabilities.7.html)（字符串形式）。

```yaml
cap_add:
  - ALL
```

### `cap_drop`

`cap_drop` 指定要删除的容器[能力](https://man7.org/linux/man-pages/man7/capabilities.7.html)（字符串形式）。

```yaml
cap_drop:
  - NET_ADMIN
  - SYS_ADMIN
```

### `cgroup`

> **需要：** Docker Compose [2.15.0](https://github.com/docker/compose/releases/tag/v2.15.0) 及更高版本

`cgroup` 指定要加入的 cgroup 命名空间。如果未设置，则由容器运行时决定使用哪个 cgroup 命名空间（如果支持）。

- `host`：在容器运行时 cgroup 命名空间中运行容器。
- `private`：在其自己的私有 cgroup 命名空间中运行容器。

### `cgroup_parent`

`cgroup_parent` 为容器指定可选的父 [cgroup](https://man7.org/linux/man-pages/man7/cgroups.7.html)。

```yaml
cgroup_parent: m-executor-abcd
```

### `command`

`command` 覆盖容器镜像声明的默认命令，例如 Dockerfile 的 `CMD`。

```yaml
command: bundle exec thin -p 3000
```

如果值为 `null`，则使用镜像中的默认命令。

如果值为 `[]`（空列表）或 `''`（空字符串），则忽略镜像声明的默认命令，或者换句话说，将其覆盖为空。

> [!NOTE]
>
> 与 Dockerfile 中的 `CMD` 指令不同，`command` 字段不会自动在镜像中定义的 [`SHELL`](/reference/dockerfile#shell-form) 指令的上下文中运行。如果您的 `command` 依赖于特定于 shell 的功能（例如环境变量扩展），则需要在 shell 中显式运行它。例如：
>
> ```yaml
> command: /bin/sh -c 'echo "hello $$HOSTNAME"'
> ```

值也可以是列表，类似于 [Dockerfile](/reference/dockerfile#exec-form) 使用的 [exec-form 语法](/reference/dockerfile#exec-form)。

### `configs`

`configs` 让服务在无需重建 Docker 镜像的情况下调整其行为。
只有在 `configs` 属性显式授予时，服务才能访问配置。支持两种不同的语法变体。

如果配置在平台上不存在或未在 Compose 文件的[`configs` 顶级元素](/reference/compose-file/configs)中定义，Compose 会报告错误。

为配置定义了两种语法：短语法和长语法。

您可以授予服务访问多个配置的权限，并且可以混合使用长语法和短语法。

#### 短语法

短语法变体仅指定配置名称。这授予容器访问配置的权限，并将其作为文件挂载到服务容器的文件系统中。挂载点在容器内的位置默认为 Linux 容器中的 `/<config_name>`，以及 Windows 容器中的 `C:\<config-name>`。

以下示例使用短语法授予 `redis` 服务访问 `my_config` 和 `my_other_config` 配置的权限。`my_config` 的值设置为文件 `./my_config.txt` 的内容，而 `my_other_config` 定义为外部资源，这意味着它已经在平台中定义。如果外部配置不存在，则部署失败。

```yml
services:
  redis:
    image: redis:latest
    configs:
      - my_config
      - my_other_config
configs:
  my_config:
    file: ./my_config.txt
  my_other_config:
    external: true
```

#### 长语法

长语法提供了对在服务任务容器中创建配置的更精细控制。

- `source`：平台中存在的配置名称。
- `target`：要在服务任务容器中挂载的文件的路径和名称。如果未指定，则默认为 `/<source>`。
- `uid` 和 `gid`：拥有服务任务容器中挂载的配置文件的数字 uid 或 gid。
- `mode`：服务任务容器中挂载的文件的[权限](https://wintelguy.com/permissions-calc.pl)，以八进制表示法表示。默认值为全局可读（`0444`）。必须忽略可写位。可以设置可执行位。

以下示例将 `my_config` 的名称设置为容器内的 `redis_config`，将模式设置为 `0440`（组可读），并将用户和组设置为 `103`。`redis` 服务无法访问 `my_other_config` 配置。

```yml
services:
  redis:
    image: redis:latest
    configs:
      - source: my_config
        target: /redis_config
        uid: "103"
        gid: "103"
        mode: 0440
configs:
  my_config:
    external: true
  my_other_config:
    external: true
```

### `credential_spec`

`credential_spec` 为托管服务帐户配置凭据规范。

如果您有使用 Windows 容器的服务，可以为 `credential_spec` 使用 `file:` 和 `registry:` 协议。Compose 还支持用于自定义用例的其他协议。

`credential_spec` 必须采用 `file://<filename>` 或 `registry://<value-name>` 格式。

```yml
credential_spec:
  file: my-credential-spec.json
```

使用 `registry:` 时，凭据规范从守护进程主机上的 Windows 注册表中读取。具有给定名称的注册表值必须位于：

```bash
HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Virtualization\Containers\CredentialSpecs
```

以下示例从注册表中名为 `my-credential-spec` 的值加载凭据规范：

```yml
credential_spec:
  registry: my-credential-spec
```

#### gMSA 配置示例

为服务配置 gMSA 凭据规范时，您只需使用 `config` 指定凭据规范，如以下示例所示：

```yml
services:
  myservice:
    image: myimage:latest
    credential_spec:
      config: my_credential_spec

configs:
  my_credentials_spec:
    file: ./my-credential-spec.json
```

### `device_cgroup_rules`

`device_cgroup_rules` 为此容器定义设备 cgroup 规则列表。
格式与 Linux 内核在[控制组设备白名单控制器](https://www.kernel.org/doc/html/latest/admin-guide/cgroup-v1/devices.html)中指定的格式相同。

```yml
device_cgroup_rules:
  - 'c 1:3 mr'
  - 'a 7:* rmw'
```

### `devices`

`devices` 定义以 `HOST_PATH:CONTAINER_PATH[:CGROUP_PERMISSIONS]` 形式为创建的容器定义设备映射列表。

```yml
devices:
  - "/dev/ttyUSB0:/dev/ttyUSB0"
  - "/dev/sda:/dev/xvda:rwm"
```

`devices` 还可以依赖 [CDI](https://github.com/cncf-tags/container-device-interface) 语法让容器运行时选择设备：

```yml
devices:
  - "vendor1.com/device=gpu"
```

### `dns`

`dns` 定义要在容器网络接口配置上设置的自定义 DNS 服务器。它可以是单个值或列表。

```yml
dns: 8.8.8.8
```

```yml
dns:
  - 8.8.8.8
  - 9.9.9.9
```

### `dns_opt`

`dns_opt` 列出要传递给容器 DNS 解析器的自定义 DNS 选项（Linux 上的 `/etc/resolv.conf` 文件）。

```yml
dns_opt:
  - use-vc
  - no-tld-query
```

### `dns_search`

`dns_search` 定义要在容器网络接口配置上设置的自定义 DNS 搜索域。它可以是单个值或列表。

```yml
dns_search: example.com
```

```yml
dns_search:
  - dc1.example.com
  - dc2.example.com
```

### `domainname`

`domainname` 声明用于服务容器的自定义域名。它必须是有效的 RFC 1123 主机名。

### `driver_opts`

> **需要：** Docker Compose [2.27.1](https://github.com/docker/compose/releases/tag/v2.27.1) 及更高版本

`driver_opts` 指定作为键值对传递给驱动程序的选项列表。这些选项依赖于驱动程序。

```yml
services:
  app:
    networks:
      app_net:
        driver_opts:
          com.docker.network.bridge.host_binding_ipv4: "127.0.0.1"
```

有关更多信息，请参阅[网络驱动程序文档](/engine/network/)。

### `entrypoint`

`entrypoint` 声明服务容器的默认入口点。
这将覆盖服务 Dockerfile 中的 `ENTRYPOINT` 指令。

如果 `entrypoint` 非空，Compose 将忽略镜像中的任何默认命令，例如 Dockerfile 中的 `CMD` 指令。

另请参阅 [`command`](#command) 以设置或覆盖入口点进程要执行的默认命令。

在其短格式中，值可以定义为字符串：
```yml
entrypoint: /code/entrypoint.sh
```

或者，值也可以是列表，其方式类似于 [Dockerfile](/reference/dockerfile#cmd)：

```yml
entrypoint:
  - php
  - -d
  - zend_extension=/usr/local/lib/php/extensions/no-debug-non-zts-20100525/xdebug.so
  - -d
  - memory_limit=-1
  - vendor/bin/phpunit
```

如果值为 `null`，则使用镜像中的默认入口点。

如果值为 `[]`（空列表）或 `''`（空字符串），则忽略镜像声明的默认入口点，或者换句话说，将其覆盖为空。

### `env_file`

`env_file` 属性用于指定一个或多个包含要传递给容器的环境变量的文件。

```yml
env_file: .env
```

相对路径从 Compose 文件的父文件夹解析。由于绝对路径会阻止 Compose 文件的可移植性，因此当使用此类路径设置 `env_file` 时，Compose 会向您发出警告。

在 [`environment`](#environment) 部分中声明的环境变量会覆盖这些值。即使这些值为空或未定义，也是如此。

`env_file` 也可以是列表。列表中的文件从上到下处理。对于在两个环境文件中指定的同一变量，列表中最后一个文件的值将保留。

```yml
env_file:
  - ./a.env
  - ./b.env
```

列表元素也可以声明为映射，然后可以设置其他属性。

#### `required`

> **需要：** Docker Compose [2.24.0](https://github.com/docker/compose/releases/tag/v2.24.0) 及更高版本

`required` 属性默认为 `true`。当 `required` 设置为 `false` 且 `.env` 文件缺失时，Compose 会默默忽略该条目。

```yml
env_file:
  - path: ./default.env
    required: true # 默认值
  - path: ./override.env
    required: false
```

#### `format`

> **需要：** Docker Compose [2.30.0](https://github.com/docker/compose/releases/tag/v2.30.0) 及更高版本

`format` 属性允许您对 `env_file` 使用替代文件格式。如果未设置，则根据 [`Env_file` 格式](#env_file-格式)中概述的 Compose 规则解析 `env_file`。

`raw` 格式允许您使用带有 key=value 项的 `env_file`，但不会尝试从 Compose 解析插值的值。
这让您可以按原样传递值，包括引号和 `$` 符号。

```yml
env_file:
  - path: ./default.env
    format: raw
```

#### `Env_file` 格式

`.env` 文件中的每一行必须采用 `VAR[=[VAL]]` 格式。适用以下语法规则：

- 以 `#` 开头的行作为注释处理并忽略。
- 忽略空白行。
- 未加引号和双引号（`"`）值应用了[插值](/reference/compose-file/interpolation)。
- 每一行代表一个键值对。值可以选择加引号。
- 分隔键和值的分隔符可以是 `=` 或 `:`。
- 忽略值前后的空格。
  - `VAR=VAL` -> `VAL`
  - `VAR="VAL"` -> `VAL`
  - `VAR='VAL'` -> `VAL`
  - `VAR: VAL` -> `VAL`
  - `VAR = VAL  ` -> `VAL` <!-- markdownlint-disable-line no-space-in-code -->
- 未加引号值的内联注释必须以空格开头。
  - `VAR=VAL # comment` -> `VAL`
  - `VAR=VAL# not a comment` -> `VAL# not a comment`
- 加引号值的内联注释必须跟在结束引号之后。
  - `VAR="VAL # not a comment"` -> `VAL # not a comment`
  - `VAR="VAL" # comment` -> `VAL`
- 单引号（`'`）值按字面使用。
  - `VAR='$OTHER'` -> `$OTHER`
  - `VAR='${OTHER}'` -> `${OTHER}`
- 可以使用 `\` 转义引号。
  - `VAR='Let\'s go!'` -> `Let's go!`
  - `VAR="{\"hello\": \"json\"}"` -> `{"hello": "json"}`
- 在双引号值中支持常见的 shell 转义序列，包括 `\n`、`\r`、`\t` 和 `\\`。
  - `VAR="some\tvalue"` -> `some  value`
  - `VAR='some\tvalue'` -> `some\tvalue`
  - `VAR=some\tvalue` -> `some\tvalue`

可以省略 `VAL`，在这种情况下，变量值为空字符串。
可以省略 `=VAL`，在这种情况下，变量未设置。

```bash
# 设置 Rails/Rack 环境
RACK_ENV=development
VAR="quoted"
```

### `environment`

`environment` 属性定义容器中设置的环境变量。`environment` 可以使用数组或映射。任何布尔值（true、false、yes、no）都应该用引号括起来，以确保 YAML 解析器不会将它们转换为 True 或 False。

环境变量可以由单个键声明（等号没有值）。在这种情况下，Compose 依靠您来解析该值。如果未解析该值，则该变量未设置，并从服务容器环境中删除。

映射语法：

```yml
environment:
  RACK_ENV: development
  SHOW: "true"
  USER_INPUT:
```

数组语法：

```yml
environment:
  - RACK_ENV=development
  - SHOW=true
  - USER_INPUT
```

当为服务设置 `env_file` 和 `environment` 时，`environment` 设置的值具有优先权。

### `extra_hosts`

`extra_hosts` 将主机名映射添加到容器网络接口配置（Linux 的 `/etc/hosts`）。

#### 短语法

短语法在列表中使用纯字符串。值必须以 `HOSTNAME=IP` 的形式为其他主机设置主机名和 IP 地址。

```yml
extra_hosts:
  - "somehost=162.242.195.82"
  - "otherhost=50.31.209.229"
  - "myhostv6=::1"
```

IPv6 地址可以用方括号括起来，例如：

```yml
extra_hosts:
  - "myhostv6=[::1]"
```

首选分隔符 `=`，但也可以使用 `:`。在 Docker Compose 版本 [2.24.1](https://github.com/docker/compose/releases/tag/v2.24.1) 中引入。例如：

```yml
extra_hosts:
  - "somehost:162.242.195.82"
  - "myhostv6:::1"
```

#### 长语法

或者，`extra_hosts` 可以设置为主机名和 IP 之间的映射

```yml
extra_hosts:
  somehost: "162.242.195.82"
  otherhost: "50.31.209.229"
  myhostv6: "::1"
```

Compose 在容器的网络配置中创建带有 IP 地址和主机名的匹配条目，这意味着对于 Linux，`/etc/hosts` 会获得额外的行：

```console
162.242.195.82  somehost
50.31.209.229   otherhost
::1             myhostv6
```

### `gpus`

> **需要：** Docker Compose [2.30.0](https://github.com/docker/compose/releases/tag/v2.30.0) 及更高版本

`gpus` 指定要为容器使用分配的 GPU 设备。这相当于具有隐式 `gpu` 能力的[设备请求](/reference/compose-file/deploy#devices)。

```yaml
services:
  model:
    gpus:
      - driver: 3dfx
        count: 2
```

`gpus` 也可以设置为字符串 `all` 以将所有可用的 GPU 设备分配给容器。

```yaml
services:
  model:
    gpus: all
```

### `group_add`

`group_add` 指定容器内的用户必须是其成员的附加组（按名称或编号）。

这很有用的一个例子是，当多个容器（以不同用户身份运行）都需要读取或写入共享卷上的同一文件时。该文件可以由所有容器共享的组拥有，并在 `group_add` 中指定。

```yml
services:
  myservice:
    image: alpine
    group_add:
      - mail
```

在创建的容器内运行 `id` 必须显示用户属于 `mail` 组，如果未声明 `group_add`，则不会出现这种情况。

### `hostname`

`hostname` 声明用于服务容器的自定义主机名。它必须是有效的 RFC 1123 主机名。

### `image`

`image` 指定用于启动容器的镜像。`image` 必须遵循开放容器规范[可寻址镜像格式](https://github.com/opencontainers/org/blob/master/docs/docs/introduction/digests.md)，格式为 `[<registry>/][<project>/]<image>[:<tag>|@<digest>]`。

```yml
    image: redis
    image: redis:5
    image: redis@sha256:0ed5d5928d4737458944eb604cc8509e245c3e19d02ad83935398bc4b991aac7
    image: library/redis
    image: docker.io/library/redis
    image: my_private.registry:5000/redis
```

如果镜像在平台上不存在，Compose 会根据 `pull_policy` 尝试拉取它。
如果您还在使用 [Compose 构建规范](/reference/compose-file/build)，则有替代选项来控制从源构建镜像的拉取优先级，但是拉取镜像是默认行为。

只要声明了 `build` 部分，就可以从 Compose 文件中省略 `image`。如果您不使用 Compose 构建规范，并且 Compose 文件中缺少 `image`，Compose 将无法工作。

### `init`

`init` 在容器内运行一个初始化进程（PID 1），该进程转发信号并回收进程。
将此选项设置为 `true` 以为服务启用此功能。

```yml
services:
  web:
    image: alpine:latest
    init: true
```

使用的初始化二进制文件特定于平台。

### `ipc`

`ipc` 配置服务容器设置的 IPC 隔离模式。

- `shareable`：为容器提供自己的私有 IPC 命名空间，并可能与其他容器共享。
- `service:{name}`：使容器加入另一个容器的（`shareable`）IPC 命名空间。

```yml
    ipc: "shareable"
    ipc: "service:[service name]"
```

### `isolation`

`isolation` 指定容器的隔离技术。支持的值特定于平台。

### `labels`

`labels` 向容器添加元数据。您可以使用数组或映射。

建议您使用反向 DNS 表示法来防止您的标签与其他软件使用的标签冲突。

```yml
labels:
  com.example.description: "Accounting webapp"
  com.example.department: "Finance"
  com.example.label-with-empty-value: ""
```

```yml
labels:
  - "com.example.description=Accounting webapp"
  - "com.example.department=Finance"
  - "com.example.label-with-empty-value"
```

Compose 使用规范标签创建容器：

- `com.docker.compose.project` 在 Compose 创建的所有资源上设置为用户项目名称
- `com.docker.compose.service` 在服务容器上设置为 Compose 文件中定义的服务名称

`com.docker.compose` 标签前缀是保留的。在 Compose 文件中使用此前缀指定标签会导致运行时错误。

### `label_file`

> **需要：** Docker Compose [2.32.2](https://github.com/docker/compose/releases/tag/v2.32.2) 及更高版本

`label_file` 属性允许您从外部文件或文件列表加载服务的标签。这提供了一种方便的方式来管理多个标签，而不会使 Compose 文件变得混乱。

该文件使用键值格式，类似于 `env_file`。您可以指定多个文件作为列表。使用多个文件时，它们按照在列表中出现的顺序处理。如果在多个文件中定义了相同的标签，则列表中最后一个文件的值将覆盖较早的文件。

```yaml
services:
  one:
    label_file: ./app.labels

  two:
    label_file:
      - ./app.labels
      - ./additional.labels
```

如果在 `label_file` 和 `labels` 属性中都定义了标签，则 [labels](#labels) 中的值优先。

### `logging`

`logging` 定义服务的日志记录配置。

```yml
logging:
  driver: syslog
  options:
    syslog-address: "tcp://192.168.0.42:123"
```

`driver` 名称为服务的容器指定日志记录驱动程序。默认值和可用值特定于平台。可以使用 `options` 将驱动程序特定选项设置为键值对。

### `mac_address`

> 在 Docker Compose 版本 2.24.0 及更高版本中可用。

`mac_address` 为服务容器设置 Mac 地址。

> [!NOTE]
> 容器运行时可能会拒绝此值，例如 Docker Engine >= v25.0。在这种情况下，您应该改用 [networks.mac_address](#mac_address)。

### `mem_limit`

`mem_limit` 配置容器可以分配的内存量的限制，设置为表示[字节值](/reference/compose-file/extension#specifying-byte-values)的字符串。

设置时，`mem_limit` 必须与[部署规范](/reference/compose-file/deploy#memory)中的 `limits.memory` 属性一致。

### `mem_reservation`

`mem_reservation` 配置容器可以分配的内存量的保留，设置为表示[字节值](/reference/compose-file/extension#specifying-byte-values)的字符串。

设置时，`mem_reservation` 必须与[部署规范](/reference/compose-file/deploy#memory)中的 `reservations.memory` 属性一致。

### `mem_swappiness`

`mem_swappiness` 定义为百分比，值介于 0 到 100 之间，用于主机内核换出容器使用的匿名内存页。

- `0`：关闭匿名页面交换。
- `100`：将所有匿名页面设置为可交换。

默认值特定于平台。

### `memswap_limit`

`memswap_limit` 定义允许容器交换到磁盘的内存量。这是一个修饰符属性，只有在同时设置 [`memory`](/reference/compose-file/deploy#memory) 时才有意义。使用交换可以让容器在已耗尽所有可用内存时将多余的内存需求写入磁盘。
对于经常将内存交换到磁盘的应用程序，会有性能损失。

- 如果 `memswap_limit` 设置为正整数，则必须同时设置 `memory` 和 `memswap_limit`。`memswap_limit` 表示可以使用的内存和交换的总量，`memory` 控制非交换内存使用的量。因此，如果 `memory`="300m" 和 `memswap_limit`="1g"，则容器可以使用 300m 的内存和 700m（1g - 300m）的交换。
- 如果 `memswap_limit` 设置为 0，则忽略该设置，并将该值视为未设置。
- 如果 `memswap_limit` 设置为与 `memory` 相同的值，并且 `memory` 设置为正整数，则容器无法访问交换。
- 如果 `memswap_limit` 未设置，并且 `memory` 已设置，则如果主机配置了交换内存，容器可以使用与 `memory` 设置一样多的交换。例如，如果 `memory`="300m" 且 `memswap_limit` 未设置，则容器总共可以使用 600m 的内存和交换。
- 如果 `memswap_limit` 显式设置为 -1，则允许容器使用无限制的交换，最多可达主机系统上的可用量。

### `models`

`models` 定义服务在运行时应使用的 AI 模型。每个引用的模型必须在 [`models` 顶级元素](/reference/compose-file/models)下定义。

```yaml
services:
  short_syntax:
    image: app
    models:
      - my_model
  long_syntax:
    image: app
    models:
      my_model:
        endpoint_var: MODEL_URL
        model_var: MODEL
```

当服务链接到模型时，Docker Compose 注入环境变量以将连接详细信息和模型标识符传递给容器。这允许应用程序在运行时动态定位和与模型通信，而无需硬编码值。

#### 长语法

长语法让您可以更好地控制环境变量名称。

- `endpoint_var` 设置保存模型运行器 URL 的环境变量的名称。
- `model_var` 设置保存模型标识符的环境变量的名称。

如果省略其中任何一个，Compose 会根据以下规则自动生成基于模型键的环境变量名称：

 - 将模型键转换为大写
 - 将任何 '-' 字符替换为 '_'
 - 为端点变量附加 `_URL`

### `network_mode`

`network_mode` 设置服务容器的网络模式。

- `bridge`：将容器连接到 Docker 的默认桥接网络，而不是项目特定的网络。默认桥接网络上的容器无法通过服务名称相互解析。而是使用用户定义的网络进行 DNS 解析。
- `none`：关闭所有容器网络。
- `host`：为容器提供对主机网络接口的原始访问。
- `service:{name}`：通过引用其服务名称为容器提供对指定容器的访问。
- `container:{name}`：通过引用其容器 ID 为容器提供对指定容器的访问。

有关容器网络的更多信息，请参阅 [Docker Engine 文档](/engine/network/#container-networks)。

```yml
    network_mode: "bridge"
    network_mode: "host"
    network_mode: "none"
    network_mode: "service:[service name]"
```

设置时，不允许使用 [`networks`](#networks) 属性，Compose 会拒绝包含这两个属性的任何 Compose 文件。

### `networks`

`networks` 属性定义服务容器附加到的网络，引用 `networks` 顶级元素下的条目。`networks` 属性有助于管理容器的网络方面，提供对服务在 Docker 环境中如何分段和交互的控制。这用于指定该服务的容器应连接到哪些网络。这对于定义容器如何彼此通信以及如何与外部通信非常重要。

```yml
services:
  some-service:
    networks:
      - some-network
      - other-network
```
有关 `networks` 顶级元素的更多信息，请参阅[网络](/reference/compose-file/networks)。

#### 隐式默认网络

如果 Compose 文件中 `networks` 为空或不存在，Compose 会考虑服务连接到 `default` 网络的隐式定义：

```yml
services:
  some-service:
    image: foo
```
此示例实际上等效于：

```yml
services:
  some-service:
    image: foo
    networks:
      default: {}
```

如果您希望服务不连接到网络，则必须设置 [`network_mode: none`](#network_mode)。

#### `aliases`

`aliases` 在网络上声明服务的替代主机名。同一网络上的其他容器可以使用服务名称或别名连接到服务的一个容器。

由于 `aliases` 是网络范围的，同一服务可以在不同网络上具有不同的别名。

> [!NOTE]
> 网络范围的别名可以由多个容器共享，甚至可以由多个服务共享。
> 如果是这样，则名称解析到哪个容器不能保证。

```yml
services:
  some-service:
    networks:
      some-network:
        aliases:
          - alias1
          - alias3
      other-network:
        aliases:
          - alias2
```

在以下示例中，服务 `frontend` 能够在 `back-tier` 网络上以主机名 `backend` 或 `database` 访问 `backend` 服务。服务 `monitoring` 能够在 `admin` 网络上以 `backend` 或 `mysql` 访问同一 `backend` 服务。

```yml
services:
  frontend:
    image: example/webapp
    networks:
      - front-tier
      - back-tier

  monitoring:
    image: example/monitoring
    networks:
      - admin

  backend:
    image: example/backend
    networks:
      back-tier:
        aliases:
          - database
      admin:
        aliases:
          - mysql

networks:
  front-tier: {}
  back-tier: {}
  admin: {}
```

#### use_service_name_alias

> **需要：** Docker Compose [5.7.0](https://github.com/docker/compose/releases/tag/v5.7.0) 及更高版本

`use_service_name_alias` 控制服务名称是否注册为服务容器在网络上的别名。默认为 `true`。它需要 `networks` 的长语法。

设置为 `false` 时，服务名称不是此网络上的别名。[`aliases`](#aliases) 中列出的值不受影响，服务的其他网络也不受影响。

您必须区分未设置的值和 `false`，以便在另一个之上合并的 Compose 文件可以将属性设置回 `true`。

当网络由几个 Compose 应用程序共享，每个应用程序都定义一个具有相同名称的服务时，这很有用：否则名称将解析为其中任何一个的容器。改为为每个服务提供一个不同的别名：

```yml
networks:
  shared:
    external: true

services:
  database:
    networks:
      shared:
        aliases:
          - project1-database
        use_service_name_alias: false
```

如果服务未附加到其名称已注册的其他网络，则其他服务无法再通过服务名称访问它。使用 `aliases` 在该网络上为其命名。[`links`](/reference/compose-file/services#links) 不受影响。

> [!NOTE]
>
> `use_service_name_alias` 仅影响名称解析。它不会隔离网络。连接到它的容器仍然可以通过 IP 地址或其任何别名访问服务。

#### `interface_name`

> **需要：** Docker Compose [2.36.0](https://github.com/docker/compose/releases/tag/v2.36.0) 及更高版本

`interface_name` 允许您指定用于将服务连接到给定网络的网络接口的名称。这确保了服务和网络之间一致且可预测的接口命名。

```yaml
services:
  backend:
    image: alpine
    command: ip link show
    networks:
      back-tier:
        interface_name: eth0
```

运行示例 Compose 应用程序显示：

```console
backend-1  | 11: eth0@if64: <BROADCAST,MULTICAST,UP,LOWER_UP,M-DOWN> mtu 1500 qdisc noqueue state UP
```

#### `ipv4_address`, `ipv6_address`

在加入网络时为服务容器指定静态 IP 地址。

[顶级网络部分](/reference/compose-file/networks)中的相应网络配置必须具有涵盖每个静态地址的子网配置的 `ipam` 属性。

```yml
services:
  frontend:
    image: example/webapp
    networks:
      front-tier:
        ipv4_address: 172.16.238.10
        ipv6_address: 2001:3984:3989::10

networks:
  front-tier:
    ipam:
      driver: default
      config:
        - subnet: "172.16.238.0/24"
        - subnet: "2001:3984:3989::/64"
```

#### `link_local_ips`

`link_local_ips` 指定链路本地 IP 列表。链路本地 IP 是特殊的 IP，属于众所周知的子网，并且完全由运营商管理，通常取决于它们部署的架构。

示例：

```yaml
services:
  app:
    image: busybox
    command: top
    networks:
      app_net:
        link_local_ips:
          - 57.123.22.11
          - 57.123.22.13
networks:
  app_net:
    driver: bridge
```

#### `mac_address`

> **需要：** Docker Compose [2.23.2](https://github.com/docker/compose/releases/tag/v2.23.2) 及更高版本

`mac_address` 设置服务容器在连接到此特定网络时使用的 Mac 地址。

#### `driver_opts`

`driver_opts` 指定作为键值对传递给驱动程序的选项列表。这些选项依赖于驱动程序。有关更多信息，请参阅驱动程序的文档。

```yml
services:
  app:
    networks:
      app_net:
        driver_opts:
          foo: "bar"
          baz: 1
```

#### `gw_priority`

> **需要：** Docker Compose [2.33.1](https://github.com/docker/compose/releases/tag/v2.33.1) 及更高版本

具有最高 `gw_priority` 的网络被选择为服务容器的默认网关。
如果未指定，则默认值为 0。

在以下示例中，`app_net_2` 将被选择为默认网关。

```yaml
services:
  app:
    image: busybox
    command: top
    networks:
      app_net_1:
      app_net_2:
        gw_priority: 1
      app_net_3:
networks:
  app_net_1:
  app_net_2:
  app_net_3:
```

#### `priority`

`priority` 指示 Compose 将服务的容器连接到其网络的顺序。如果未指定，则默认值为 0。

如果容器运行时在服务级别接受 `mac_address` 属性，则将其应用于具有最高 `priority` 的网络。在其他情况下，请使用属性 `networks.mac_address`。

`priority` 不影响选择哪个网络作为默认网关。请改用 [`gw_priority`](#gw_priority) 属性。

`priority` 不控制将网络连接添加到容器的顺序，它不能用于确定容器中的设备名称（`eth0` 等）。

```yaml
services:
  app:
    image: busybox
    command: top
    networks:
      app_net_1:
        priority: 1000
      app_net_2:

      app_net_3:
        priority: 100
networks:
  app_net_1:
  app_net_2:
  app_net_3:
```

### `oom_kill_disable`

如果设置了 `oom_kill_disable`，Compose 会配置平台，使其在内存不足的情况下不会终止容器。

### `oom_score_adj`

`oom_score_adj` 调整平台在内存不足情况下终止容器的偏好。值必须在 -1000,1000 范围内。

### `pid`

`pid` 设置 Compose 创建的容器的 PID 模式。
支持的值特定于平台。

### `pids_limit`

`pids_limit` 调整容器的 PID 限制。设置为 -1 表示无限制的 PID。

```yml
pids_limit: 10
```

设置时，`pids_limit` 必须与[部署规范](/reference/compose-file/deploy#pids)中的 `pids` 属性一致。

### `platform`

`platform` 定义服务运行的容器的目标平台。它使用 `os[/arch[/variant]]` 语法。

`os`、`arch` 和 `variant` 的值必须符合 [OCI 镜像规范](https://github.com/opencontainers/image-spec/blob/v1.0.2/image-index.md)使用的约定。

Compose 使用此属性来确定拉取镜像的哪个版本和/或在哪个平台上执行服务的构建。

```yml
platform: darwin
platform: windows/amd64
platform: linux/arm64/v8
```

### `privileged`

`privileged` 配置服务容器以提升的权限运行。支持和实际影响特定于平台。

### `pull_policy`

`pull_policy` 定义 Compose 在开始拉取镜像时做出的决策。可能的值为：

- `always`：Compose 始终从注册表拉取镜像。
- `never`：Compose 不从注册表拉取镜像，而是依赖于平台缓存的镜像。
   如果没有缓存的镜像，则报告失败。
- `missing`：只有当镜像在平台缓存中不可用时，Compose 才拉取镜像。
   如果您不使用 [Compose 构建规范](/reference/compose-file/build)，这是默认选项。
  `if_not_present` 被视为此值的别名，以实现向后兼容。即使使用 `missing` 拉取策略，也始终拉取 `latest` 标签。
- `build`：Compose 构建镜像。如果镜像已经存在，Compose 会重建镜像。
- `daily`：如果上次拉取发生在 24 小时前，Compose 会检查注册表以获取镜像更新。
- `weekly`：如果上次拉取发生在 7 天前，Compose 会检查注册表以获取镜像更新。
- `every_<duration>`：如果上次拉取发生在 `<duration>` 之前，Compose 会检查注册表以获取镜像更新。持续时间可以用周（`w`）、天（`d`）、小时（`h`）、分钟（`m`）、秒（`s`）或这些的组合表示。

```yaml
services:
  test:
    image: nginx
    pull_policy: every_12h
```

### `read_only`

`read_only` 配置服务容器创建为具有只读文件系统。

### `runtime`

`runtime` 指定用于服务容器的运行时。

例如，`runtime` 可以是 [OCI 运行时规范的实现](https://github.com/opencontainers/runtime-spec/blob/master/implementations.md)的名称，例如 "runc"。

```yml
web:
  image: busybox:latest
  command: true
  runtime: runc
```

默认值为 `runc`。要使用不同的运行时，请参阅[替代运行时](/engine/daemon/alternative-runtimes)。

### `secrets`

`secrets` 属性按服务授予对由 secrets 顶级元素定义的敏感数据的访问权限。可以授予服务访问多个 secrets 的权限。

支持两种不同的语法变体：短语法和长语法。可以在同一 Compose 文件中使用长语法和短语法。

如果 secret 在平台上不存在或未在 Compose 文件的 [`secrets` 顶级部分](/reference/compose-file/secrets)中定义，Compose 会报告错误。

在顶级 `secrets` 中定义 secret 不意味着授予任何服务访问它的权限。
此类授权必须在服务规范中作为 [secrets](/reference/compose-file/secrets) 服务元素显式声明。

#### 短语法

短语法变体仅指定 secret 名称。这授予容器访问 secret 的权限，并将其作为只读挂载到容器内的 `/run/secrets/<secret_name>`。源名称和目标挂载点都设置为 secret 名称。

以下示例使用短语法授予 `frontend` 服务访问 `server-certificate` secret 的权限。`server-certificate` 的值设置为文件 `./server.cert` 的内容。

```yml
services:
  frontend:
    image: example/webapp
    secrets:
      - server-certificate
secrets:
  server-certificate:
    file: ./server.cert
```

#### 长语法

长语法提供了对在服务容器中创建 secret 的更精细控制。

- `source`：平台上存在的 secret 名称。
- `target`：要挂载在服务任务容器中的 `/run/secrets/` 中的文件名称，如果需要替代位置，则为文件的绝对路径。如果未指定，则默认为 `source`。
- `uid` 和 `gid`：拥有服务任务容器中 `/run/secrets/` 中文件的数字 uid 或 gid。
- `mode`：要在服务任务容器的 `/run/secrets/` 中挂载的文件的[权限](https://wintelguy.com/permissions-calc.pl)，以八进制表示法表示。
  默认值为全局可读权限（模式 `0444`）。
  如果设置，则必须忽略可写位。可以设置可执行位。

请注意，仅当 secret 的源为 [`environment`](/reference/compose-file/secrets) 时，Docker Compose 才实现对 `uid`、`gid` 和 `mode` 属性的支持。当源为 [`file`](/reference/compose-file/secrets) 时，Compose 在底层使用绑定挂载，不允许 `uid` 重新映射，并且这些属性会被默默忽略。

以下示例设置容器内 `my-token` secret 文件的名称，将模式设置为 `0440`（组可读），并将用户和组设置为 `103`。
`my-token` 的值从 `MY_TOKEN` 环境变量读取。

```yml
services:
  frontend:
    image: example/webapp
    secrets:
      - source: my-token
        uid: "103"
        gid: "103"
        mode: 0o440
secrets:
  my-token:
    environment: "MY_TOKEN"
```

### `security_opt`

`security_opt` 覆盖每个容器的默认标签方案。

选项接受 `option=value` 或 `option:value` 语法。对于布尔选项，例如 `no-new-privileges`，可以完全省略该值，在这种情况下，该选项被视为启用。以下语法都是等效的：

```yml
security_opt:
  - no-new-privileges
  - no-new-privileges=true
  - no-new-privileges:true
```

```yml
security_opt:
  - label=user:USER
  - label=role:ROLE
```

有关可以覆盖的更多默认标签方案，请参阅[安全配置](/reference/cli/docker/container/run#security-opt)。

### `shm_size`

`shm_size` 配置服务容器允许的共享内存（Linux 上的 `/dev/shm` 分区）的大小。
它被指定为[字节值](/reference/compose-file/extension#specifying-byte-values)。

### `stop_grace_period`

`stop_grace_period` 指定如果容器不处理 SIGTERM（或使用 [`stop_signal`](#stop_signal) 指定的任何停止信号），Compose 在尝试停止容器时必须等待多长时间，然后发送 SIGKILL。它被指定为[持续时间](/reference/compose-file/extension#specifying-durations)。

```yml
    stop_grace_period: 1s
    stop_grace_period: 1m30s
```

默认值为在发送 SIGKILL 之前等待容器退出 10 秒。

### `stop_signal`

`stop_signal` 定义 Compose 用于停止服务容器的信号。
如果未设置，容器由 Compose 通过发送 `SIGTERM` 停止。

```yml
stop_signal: SIGUSR1
```

### `storage_opt`

`storage_opt` 定义服务的存储驱动程序选项。

```yml
storage_opt:
  size: '1G'
```

### `sysctls`

`sysctls` 定义要在容器中设置的内核参数。`sysctls` 可以使用数组或映射。

```yml
sysctls:
  net.core.somaxconn: 1024
  net.ipv4.tcp_syncookies: 0
```

```yml
sysctls:
  - net.core.somaxconn=1024
  - net.ipv4.tcp_syncookies=0
```

您只能使用在内核中命名空间的 sysctls。Docker 不支持在也修改主机系统的容器内更改 sysctls。
有关支持的 sysctls 的概述，请参阅[在运行时配置命名空间内核参数（sysctls）](/reference/cli/docker/container/run#sysctl)。

### `tmpfs`

`tmpfs` 在容器内挂载临时文件系统。它可以是单个值或列表。

```yml
tmpfs:
 - <path>
 - <path>:<options>
```

- `path`：容器内将挂载 tmpfs 的路径。
- `options`：tmpfs 挂载的逗号分隔选项列表。

可用选项：

- `mode`：设置文件系统权限。
- `uid`：设置拥有挂载的 tmpfs 的用户 ID。
- `gid`：设置拥有挂载的 tmpfs 的组 ID。

```yml
services:
  app:
    tmpfs:
      - /data:mode=755,uid=1009,gid=1009
      - /run
```

### `ulimits`

`ulimits` 覆盖容器的默认 `ulimits`。它被指定为单个限制的整数或软/硬限制的映射。

```yml
ulimits:
  nproc: 65535
  nofile:
    soft: 20000
    hard: 40000
```

### `use_api_socket`

设置 `use_api_socket` 时，容器能够通过 API 套接字与底层容器引擎交互。
您的凭据挂载在容器内，因此容器充当您与容器引擎相关命令的纯代理。
通常，容器运行的命令可以 `pull` 和 `push` 到您的注册表。

### `user`

`user` 覆盖用于运行容器进程的用户。默认值由镜像设置，例如 Dockerfile `USER`。如果未设置，则为 `root`。

### `userns_mode`

`userns_mode` 设置服务的用户命名空间。支持的值特定于平台，可能取决于平台配置。

```yml
userns_mode: "host"
```

### `uts`

> **需要：** Docker Compose [2.15.1](https://github.com/docker/compose/releases/tag/v2.15.1) 及更高版本

`uts` 配置为服务容器设置的 UTS 命名空间模式。如果未指定，则由运行时决定分配 UTS 命名空间（如果支持）。可用值为：

- `'host'`：导致容器使用与主机相同的 UTS 命名空间。

```yml
    uts: "host"
```

### `volumes`

`volumes` 属性定义可由服务容器访问的挂载主机路径或命名卷。您可以使用 `volumes` 定义多种类型的挂载：`volume`、`bind`、`tmpfs` 或 `npipe`。 

如果挂载是主机路径并且仅由单个服务使用，则可以将其声明为服务定义的一部分。要在多个服务之间重用卷，必须在 `volumes` 顶级元素中声明命名卷。

以下示例显示了 `backend` 服务使用的命名卷（`db-data`），以及为单个服务定义的绑定挂载。

```yml
services:
  backend:
    image: example/backend
    volumes:
      - type: volume
        source: db-data
        target: /data
        volume:
          nocopy: true
          subpath: sub
      - type: bind
        source: /var/run/postgres/postgres.sock
        target: /var/run/postgres/postgres.sock

volumes:
  db-data:
```

有关 `volumes` 顶级元素的更多信息，请参阅[卷](/reference/compose-file/volumes)。

#### 短语法

短语法使用单个字符串和冒号分隔的值来指定卷挂载（`VOLUME:CONTAINER_PATH`）或访问模式（`VOLUME:CONTAINER_PATH:ACCESS_MODE`）。

- `VOLUME`：可以是托管容器的平台上的主机路径（绑定挂载）或卷名称。
- `CONTAINER_PATH`：容器中挂载卷的路径。
- `ACCESS_MODE`：逗号分隔的 `,` 选项列表：
  - `rw`：读写访问。如果未指定，则为默认值。
  - `ro`：只读访问。
  - `z`：SELinux 选项，指示绑定挂载主机内容在多个容器之间共享。
  - `Z`：SELinux 选项，指示绑定挂载主机内容对于其他容器是私有且不共享的。

> [!NOTE]
>
> 在没有 SELinux 的平台上，SELinux 重新标记绑定挂载选项被忽略。

> [!NOTE]
> 只有部署到本地容器运行时的 Compose 才支持相对主机路径。这是因为相对路径是从 Compose 文件的父目录解析的，这仅适用于本地情况。当 Compose 部署到非本地平台时，它会拒绝使用相对主机路径的 Compose 文件并报告错误。为避免与命名卷产生歧义，相对路径应始终以 `.` 或 `..` 开头。

> [!NOTE]
>
> 对于绑定挂载，如果源路径在主机上不存在，短语法会在源路径上创建一个目录。这是为了向后兼容 `docker-compose` 旧版。
> 可以通过使用长语法并将 `create_host_path` 设置为 `false` 来防止这种情况。

#### 长语法

长格式语法允许您配置短格式无法表达的其他字段。

- `type`：挂载类型。`volume`、`bind`、`tmpfs`、`image`、`npipe` 或 `cluster`
- `source`：挂载的源，对于绑定挂载为主机上的路径，对于镜像挂载为 Docker 镜像引用，或在[顶级 `volumes` 键](/reference/compose-file/volumes)中定义的卷名称。不适用于 tmpfs 挂载。
- `target`：容器中挂载卷的路径。
- `read_only`：将卷设置为只读的标志。
- `bind`：用于配置其他绑定选项：
  - `propagation`：用于绑定的传播模式。
  - `create_host_path`：如果主机的源路径上没有任何内容，则在源路径上创建目录。默认为 `true`。
  - `selinux`：SELinux 重新标记选项 `z`（共享）或 `Z`（私有）
- `volume`：配置其他卷选项：
  - `nocopy`：禁用在创建卷时从容器复制数据的标志。
  - `subpath`：要挂载的卷内的路径，而不是卷根。
- `tmpfs`：配置其他 tmpfs 选项：
  - `size`：tmpfs 挂载的大小（以字节为单位）（数字或字节单位）。
  - `mode`：tmpfs 挂载的文件模式作为 Unix 权限位的八进制数。在 Docker Compose 版本 [2.14.0](https://github.com/docker/compose/releases/tag/v2.14.0) 中引入。
- `image`：配置其他镜像选项：
  - `subpath`：要挂载的源镜像内的路径，而不是镜像根。在 [Docker Compose 版本 2.35.0](https://github.com/docker/compose/releases/tag/v2.35.0) 中可用
- `consistency`：挂载的一致性要求。可用值特定于平台。

> [!TIP]
>
> 使用大型存储库或 monorepos，或使用不再与代码库扩展的虚拟文件系统？
> Compose 现在利用[同步文件共享](/desktop/features/synchronized-file-sharing)并自动为绑定挂载创建文件共享。
> 确保您已使用付费订阅登录 Docker，并在 Docker Desktop 的设置中启用了**访问实验性功能**和**使用 Compose 管理同步文件共享**。

### `volumes_from`

`volumes_from` 从另一个服务或容器挂载所有卷。您可以选择指定只读访问 `ro` 或读写 `rw`。如果未指定访问级别，则使用读写访问。

您还可以使用 `container:` 前缀从不受 Compose 管理的容器挂载卷。

```yaml
volumes_from:
  - service_name
  - service_name:ro
  - container:container_name
  - container:container_name:rw
```

### `working_dir`

`working_dir` 覆盖容器的工作目录，该目录由镜像指定，例如 Dockerfile 的 `WORKDIR`。
