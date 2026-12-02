---
title: dockerd
description: 守护进程命令说明和用法
---


<!-- This file is maintained within the docker/cli GitHub
     repository at https://github.com/docker/cli/. Make all
     pull requests against that repo. If you see this file in
     another repository, consider it read-only there, as it will
     periodically be overwritten by the definitive file. Pull
     requests which include edits to this file in other repositories
     will be rejected.
-->

# daemon

```markdown
用法：	dockerd [选项]

容器的自给自足运行时。

选项：
      --add-runtime runtime                   注册额外的 OCI 兼容运行时（默认 []）
      --allow-direct-routing                  允许远程访问容器 IP 地址上的已发布端口
      --apparmor-profile string               AppArmor 配置文件模板的路径
      --authorization-plugin list             要加载的授权插件
      --bip string                            默认网桥的 IPv4 地址
      --bip6 string                           默认网桥的 IPv6 地址
  -b, --bridge string                         将容器连接到网络网桥
      --bridge-accept-fwmark string           在网桥网络中，接受具有此防火墙标记/掩码的数据包
      --cdi-spec-dir list                     要使用的 CDI 规范目录
      --cgroup-parent string                  为所有容器设置父 cgroup
      --config-file string                    守护进程配置文件（默认 "/etc/docker/daemon.json"）
      --containerd string                     containerd grpc 地址
      --containerd-namespace string           要使用的 Containerd 命名空间（默认 "moby"）
      --containerd-plugins-namespace string   用于插件的 Containerd 命名空间（默认 "plugins.moby"）
      --cpu-rt-period int                     为所有容器的父 cgroup 限制 CPU 实时周期（以微秒为单位）
                                              （不支持 cgroups v2）
      --cpu-rt-runtime int                    为所有容器的父 cgroup 限制 CPU 实时运行时（以微秒为单位）
                                              （不支持 cgroups v2）
      --cri-containerd                        使用 cri 启动 containerd
      --data-root string                      Docker 持久化状态的根目录（默认 "/var/lib/docker"）
  -D, --debug                                 启用调试模式
      --default-address-pool pool-options     节点特定本地网络的默认地址池
      --default-cgroupns-mode string          容器 cgroup 命名空间的默认模式（"host" | "private"）（默认 "private"）
      --default-gateway ip                    默认网桥网络的默认网关 IPv4 地址
      --default-gateway-v6 ip                 默认网桥网络的默认网关 IPv6 地址
      --default-ipc-mode string               容器 ipc 的默认模式（"shareable" | "private"）（默认 "private"）
      --default-network-opt mapmap            默认网络选项（默认 map[]）
      --default-runtime string                容器的默认 OCI 运行时（默认 "runc"）
      --default-shm-size bytes                容器的默认 shm 大小（默认 64MiB）
      --default-stop-timeout int              设置默认容器停止超时时间（以秒为单位）（0 表示立即终止）（默认 10）
      --default-ulimit ulimit                 容器的默认 ulimit（默认 []）
      --dns list                              要使用的 DNS 服务器
      --dns-opt list                          要使用的 DNS 选项
      --dns-search list                       要使用的 DNS 搜索域
      --exec-opt list                         运行时执行选项
      --exec-root string                      执行状态文件的根目录（默认 "/var/run/docker"）
      --experimental                          启用实验性功能
      --feature map                           在守护进程中启用功能
      --firewall-backend string               要使用的防火墙后端，iptables 或 nftables
      --fixed-cidr string                     默认网桥网络的 IPv4 子网
      --fixed-cidr-v6 string                  默认网桥网络的 IPv6 子网
  -G, --group string                          Unix 套接字的组（默认 "docker"）
      --help                                  打印用法
  -H, --host list                             要连接的守护进程套接字
      --host-gateway-ip list                  --add-host 中特殊字符串 'host-gateway' 解析到的 IP 地址。
                                              默认为默认网桥的 IP 地址
      --http-proxy string                     用于出站流量的 HTTP 代理 URL
      --https-proxy string                    用于出站流量的 HTTPS 代理 URL
      --icc                                   为默认网桥网络启用容器间通信（默认 true）
      --init                                  在容器中运行一个 init 进程以转发信号和回收进程
      --init-path string                      docker-init 二进制文件的路径
      --insecure-registry list                启用不安全的注册表通信
      --ip ip                                 默认网桥网络端口发布的主机 IP（默认 0.0.0.0）
      --ip-forward                            在系统配置中启用 IP 转发（默认 true）
      --ip-forward-no-drop                    启用 IP 转发时不要将 filter-FORWARD 策略设置为 DROP
      --ip-masq                               为默认网桥网络启用 IP 伪装（默认 true）
      --ip6tables                             启用添加 ip6tables 规则（默认 true）
      --iptables                              启用添加 iptables 规则（默认 true）
      --ipv6                                  为默认网桥网络启用 IPv6 网络
      --label list                            为守护进程设置 key=value 标签
      --live-restore                          在容器仍在运行时启用 docker 的实时恢复
      --log-driver string                     容器日志的默认驱动程序（默认 "json-file"）
      --log-format string                     设置日志格式（"text"|"json"）（默认 "text"）
  -l, --log-level string                      设置日志级别（"debug"|"info"|"warn"|"error"|"fatal"）（默认 "info"）
      --log-opt map                           容器的默认日志驱动程序选项（默认 map[]）
      --max-concurrent-downloads int          设置最大并发下载数（默认 3）
      --max-concurrent-uploads int            设置最大并发上传数（默认 5）
      --max-download-attempts int             为每次拉取设置最大下载尝试次数（默认 5）
      --metrics-addr string                   设置用于提供 metrics api 的默认地址和端口
      --mtu int                               设置默认 "bridge" 网络的 MTU（默认 1500）
      --network-control-plane-mtu int         网络控制平面 MTU（默认 1500）
      --no-new-privileges                     默认为新容器设置 no-new-privileges
      --no-proxy string                       跳过代理的主机或 IP 地址的逗号分隔列表
      --node-generic-resource list            宣告用户定义的资源
  -p, --pidfile string                        用于守护进程 PID 文件的路径（默认 "/var/run/docker.pid"）
      --raw-logs                              不带 ANSI 着色的完整时间戳
      --registry-mirror list                  首选注册表镜像
      --rootless                              启用 rootless 模式；通常与 RootlessKit 一起使用
      --seccomp-profile string                seccomp 配置文件的路径。设置为 "unconfined" 以禁用默认的 seccomp 配置文件（默认 "builtin"）
      --selinux-enabled                       启用 selinux 支持
      --shutdown-timeout int                  设置默认关闭超时时间（默认 15）
  -s, --storage-driver string                 要使用的存储驱动程序
      --storage-opt list                      存储驱动程序选项
      --swarm-default-advertise-addr string   设置 swarm 宣告地址的默认地址或接口
      --tls                                   使用 TLS；由 --tlsverify 隐含
      --tlscacert string                      仅信任由此 CA 签名的证书（默认 "~/.docker/ca.pem"）
      --tlscert string                        TLS 证书文件的路径（默认 "~/.docker/cert.pem"）
      --tlskey string                         TLS 密钥文件的路径（默认 "~/.docker/key.pem"）
      --tlsverify                             使用 TLS 并验证远程
      --userland-proxy                        为环回流量使用用户空间代理（默认 true）
      --userland-proxy-path string            用户空间代理二进制文件的路径
      --userns-remap string                   用户命名空间的用户/组设置
      --validate                              验证守护进程配置并退出
  -v, --version                               打印版本信息并退出
```

带有 [] 的选项可以指定多次。

## 说明

`dockerd` 是管理容器的持久化进程。Docker 对守护进程和客户端使用不同的二进制文件。要运行守护进程，请输入 `dockerd`。

要使用调试输出运行守护进程，请使用 `dockerd --debug` 或将 `"debug": true` 添加到 [`daemon.json` 文件](#daemon-configuration-file)。

> [!NOTE]
> **启用实验性功能**
>
> 通过使用 `--experimental` 标志启动 `dockerd` 或将 `"experimental": true` 添加到 `daemon.json` 文件来启用实验性功能。

### 环境变量

以下是 `dockerd` 守护进程支持的环境变量列表。其中一些环境变量同时被 Docker 守护进程和 `docker` CLI 支持。请参阅[环境变量](/reference/cli/docker/#environment-variables)以了解 `docker` CLI 支持的环境变量。

| 变量                | 说明                                                                                                                                                                             |
| :------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `DOCKER_CERT_PATH`  | 认证密钥的位置。此变量被 [`docker` CLI](/reference/cli/docker/) 和 `dockerd` 守护进程同时使用。             |
| `DOCKER_DRIVER`     | 要使用的存储驱动程序。                                                                                                                                                              |
| `DOCKER_RAMDISK`    | 如果设置，这将禁用 `pivot_root`。                                                                                                                                                      |
| `DOCKER_TLS_VERIFY` | 设置后，Docker 使用 TLS 并验证远程。此变量被 [`docker` CLI](/reference/cli/docker/) 和 `dockerd` 守护进程同时使用。 |
| `DOCKER_TMPDIR`     | 守护进程创建的临时文件的位置。                                                                                                                                     |
| `HTTP_PROXY`        | HTTP 请求的代理 URL，除非被 NoProxy 覆盖。详见 [Go 规范](https://pkg.go.dev/golang.org/x/net/http/httpproxy#Config)。                            |
| `HTTPS_PROXY`       | HTTPS 请求的代理 URL，除非被 NoProxy 覆盖。详见 [Go 规范](https://pkg.go.dev/golang.org/x/net/http/httpproxy#Config)。                           |
| `MOBY_DISABLE_PIGZ` | 禁用使用 [`unpigz`](https://linux.die.net/man/1/pigz) 在拉取镜像时并行解压缩层，即使已安装。                                         |
| `NO_PROXY`          | 应从代理中排除的主机的逗号分隔值。详见 [Go 规范](https://pkg.go.dev/golang.org/x/net/http/httpproxy#Config)。       |

## 示例

### 代理配置

> [!NOTE]
> 如果您正在运行 [Docker Desktop](/desktop/)，请参阅 [Docker Desktop 手册](https://docs.docker.com/desktop/networking/#httphttps-proxy-support)。

如果您位于 HTTP 代理服务器后面（例如在企业环境中），您可能需要配置 Docker 守护进程以使用代理服务器进行诸如拉取和推送镜像等操作。守护进程可以通过三种方式配置：

1. 使用环境变量（`HTTP_PROXY`、`HTTPS_PROXY` 和 `NO_PROXY`）。
2. 在[守护进程配置文件](#daemon-configuration-file)中使用 `http-proxy`、`https-proxy` 和 `no-proxy` 字段（Docker Engine 23.0 或更高版本）。
3. 使用 `--http-proxy`、`--https-proxy` 和 `--no-proxy` 命令行选项（Docker Engine 23.0 或更高版本）。

命令行和配置文件选项优先于环境变量。请参阅[使用 systemd 控制和配置 Docker](/engine/daemon/proxy)以在使用 `systemd` 的主机上设置这些环境变量。

### 守护进程套接字选项

Docker 守护进程可以通过三种不同类型的套接字监听 [Docker Engine API](https://docs.docker.com/engine/api/) 请求：`unix`、`tcp` 和 `fd`。

默认情况下，会在 `/var/run/docker.sock` 创建一个 `unix` 域套接字（或 IPC 套接字），需要 `root` 权限或 `docker` 组成员资格。

如果您需要远程访问 Docker 守护进程，则需要启用 tcp 套接字。使用 TCP 套接字时，Docker 守护进程默认提供未加密和未经身份验证的直接访问。您应该使用[内置的 HTTPS 加密套接字](/engine/security/protect-access)或在其前面放置安全的 Web 代理来保护守护进程。您可以使用 `-H tcp://0.0.0.0:2375` 在所有网络接口的端口 `2375` 上监听，或使用其 IP 地址在特定网络接口上监听：`-H tcp://192.168.59.103:2375`。习惯上使用端口 `2375` 进行未加密通信，使用端口 `2376` 进行与守护进程的加密通信。

> [!NOTE]
> 如果您使用的是 HTTPS 加密套接字，请记住仅支持 TLS 1.0 及更高版本。出于安全原因，不支持 SSLv3 及以下协议。

在基于 systemd 的系统上，您可以通过 [systemd 套接字激活](https://0pointer.de/blog/projects/socket-activation.html)与守护进程通信，使用 `dockerd -H fd://`。使用 `fd://` 适用于大多数设置，但您也可以指定单个套接字：`dockerd -H fd://3`。如果找不到指定的套接字激活文件，守护进程将退出。您可以在 [Docker 源代码树](https://github.com/docker/docker/tree/master/contrib/init/systemd/)中找到将 systemd 套接字激活与 Docker 和 systemd 一起使用的示例。

您可以使用多个 `-H` 选项配置 Docker 守护进程同时监听多个套接字：

以下示例运行守护进程，监听默认的 Unix 套接字和此主机上的 2 个特定 IP 地址：

```console
$ sudo dockerd -H unix:///var/run/docker.sock -H tcp://192.168.59.106 -H tcp://10.10.10.2
```

Docker 客户端遵循 `DOCKER_HOST` 环境变量来为客户端设置 `-H` 标志。使用以下命令**之一**：

```console
$ docker -H tcp://0.0.0.0:2375 ps
```

```console
$ export DOCKER_HOST="tcp://0.0.0.0:2375"

$ docker ps
```

将 `DOCKER_TLS_VERIFY` 环境变量设置为除空字符串以外的任何值，等同于设置 `--tlsverify` 标志。以下是等效的：

```console
$ docker --tlsverify ps
# 或
$ export DOCKER_TLS_VERIFY=1
$ docker ps
```

Docker 客户端遵循 `HTTP_PROXY`、`HTTPS_PROXY` 和 `NO_PROXY` 环境变量（或其小写版本）。`HTTPS_PROXY` 优先于 `HTTP_PROXY`。

Docker 客户端支持通过 SSH 连接到远程守护进程：

```console
$ docker -H ssh://me@example.com:22/var/run/docker.sock ps
$ docker -H ssh://me@example.com:22 ps
$ docker -H ssh://me@example.com ps
$ docker -H ssh://example.com ps
```

要使用 SSH 连接，您需要设置 `ssh`，使其能够通过公钥身份验证访问远程主机。不支持密码身份验证。如果您的密钥受密码保护，则需要设置 `ssh-agent`。

#### 将 Docker 绑定到另一个主机/端口或 Unix 套接字

> [!WARNING]
> 将默认 `docker` 守护进程绑定更改为 TCP 端口或 Unix `docker` 用户组会带来安全风险，因为它可能允许非 root 用户获得主机上的 root 访问权限。确保您控制对 `docker` 的访问。如果您绑定到 TCP 端口，任何可以访问该端口的人都拥有完全的 Docker 访问权限；因此在开放网络上不建议这样做。
{ .warning }

使用 `-H`，可以使 Docker 守护进程在特定的 IP 和端口上监听。默认情况下，它监听 `unix:///var/run/docker.sock` 以仅允许 root 用户的本地连接。您可以将其设置为 `0.0.0.0:2375` 或特定的主机 IP 以向所有人提供访问权限，但不建议这样做，因为有人可能获得运行守护进程的主机的 root 访问权限。

类似地，Docker 客户端可以使用 `-H` 连接到自定义端口。Docker 客户端默认在 Linux 上连接到 `unix:///var/run/docker.sock`，在 Windows 上连接到 `tcp://127.0.0.1:2376`。

`-H` 接受以下格式的主机和端口分配：

```text
tcp://[host]:[port][path] 或 unix://path
```

例如：

-   `tcp://` -> 当启用 TLS 加密时，TCP 连接到端口 `2376` 上的 `127.0.0.1`，或当通信为纯文本时，连接到端口 `2375`。
-   `tcp://host:2375` -> TCP 连接到 host:2375
-   `tcp://host:2375/path` -> TCP 连接到 host:2375 并在所有请求前添加路径
-   `unix://path/to/socket` -> 位于 `path/to/socket` 的 Unix 套接字

当 `-H` 为空时，默认值与未传入 `-H` 时的值相同。

`-H` 还接受 TCP 绑定的简写形式：`host:` 或 `host:port` 或 `:port`

以守护进程模式运行 Docker：

```console
$ sudo <path to>/dockerd -H 0.0.0.0:5555 &
```

下载 `ubuntu` 镜像：

```console
$ docker -H :5555 pull ubuntu
```

您可以使用多个 `-H`，例如，如果您想同时监听 TCP 和 Unix 套接字

```console
$ sudo dockerd -H tcp://127.0.0.1:2375 -H unix:///var/run/docker.sock &
# 下载 ubuntu 镜像，使用默认的 Unix 套接字
$ docker pull ubuntu
# 或使用 TCP 端口
$ docker -H tcp://127.0.0.1:2375 pull ubuntu
```

### 守护进程存储驱动程序

在 Linux 上，Docker 守护进程支持几种不同的镜像层存储驱动程序：`overlay2`、`fuse-overlayfs`、`btrfs` 和 `zfs`。

`overlay2` 是所有当前支持的 Linux 发行版的首选存储驱动程序，并且默认选择。除非用户有充分的理由偏好其他存储驱动程序，否则应使用 `overlay2`。

您可以在[选择存储驱动程序](/engine/storage/drivers/select-storage-driver)中了解更多关于存储驱动程序以及如何选择的信息。

在 Windows 上，Docker 守护进程仅支持 `windowsfilter` 存储驱动程序。

### 每个存储驱动程序的选项

特定的存储驱动程序可以使用 `--storage-opt` 标志指定的选项进行配置。`zfs` 的选项以 `zfs` 开头，`btrfs` 的选项以 `btrfs` 开头。

#### ZFS 选项

##### `zfs.fsname`

指定守护进程应用于创建其数据集的 ZFS 文件系统。默认情况下，使用 `/var/lib/docker` 中的 ZFS 文件系统。

###### 示例

```console
$ sudo dockerd -s zfs --storage-opt zfs.fsname=zroot/docker
```

#### Btrfs 选项

##### `btrfs.min_space`

指定创建用于容器的子卷时使用的最小大小。如果用户在使用 **--storage-opt size** 选项创建或运行容器时使用 btrfs 的磁盘配额，Docker 应确保 **size** 不能小于 **btrfs.min_space**。

###### 示例

```console
$ sudo dockerd -s btrfs --storage-opt btrfs.min_space=10G
```

#### Overlay2 选项

##### `overlay2.size`

设置容器的默认最大大小。仅当后备文件系统为 `xfs` 并使用 `pquota` 挂载选项时才支持。在这些条件下，用户可以传递任何小于后备文件系统大小的大小。

###### 示例

```console
$ sudo dockerd -s overlay2 --storage-opt overlay2.size=1G
```


#### Windowsfilter 选项

##### `size`

指定创建用于容器的沙箱时使用的大小。默认为 20G。

###### 示例

```powershell
C:\> dockerd --storage-opt size=40G
```

### 运行时选项

Docker 守护进程依赖于符合 [OCI](https://github.com/opencontainers/runtime-spec) 标准的运行时（通过 `containerd` 守护进程调用）作为其与 Linux 内核 `namespaces`、`cgroups` 和 `SELinux` 的接口。

#### 配置容器运行时

默认情况下，Docker 守护进程使用 runc 作为容器运行时。您可以配置守护进程以添加其他运行时。

安装在 `PATH` 上的 containerd shim 可以直接使用，无需编辑守护进程的配置。例如，如果您在 `PATH` 上安装了 Kata Containers shim (`containerd-shim-kata-v2`)，那么您可以在 `docker run` 中选择该运行时，而无需编辑守护进程的配置：

```console
$ docker run --runtime io.containerd.kata.v2
```

未实现 containerd shim 的容器运行时，或安装在 `PATH` 之外的 containerd shim，必须向守护进程注册，可以通过配置文件或使用 `--add-runtime` 命令行标志。

有关如何使用其他容器运行时的示例，请参阅[替代容器运行时](/engine/daemon/alternative-runtimes)

##### 使用 `daemon.json` 配置运行时

要使用守护进程的配置文件注册和配置容器运行时，请将运行时作为 `runtimes` 下的条目添加：

```json
{
  "runtimes": {
    "<runtime>": {}
  }
}
```

条目的键（前面示例中的 `<runtime>`）表示运行时的名称。这是您在运行容器时引用的名称，使用 `docker run --runtime <runtime>`。

运行时条目包含一个指定运行时配置的对象。对象的属性取决于您要注册的运行时类型：

- 如果运行时实现了自己的 containerd shim，则对象应包含 `runtimeType` 字段和可选的 `options` 字段。

  ```json
  {
    "runtimes": {
      "<runtime>": {
        "runtimeType": "<name-or-path>",
        "options": {}
      }
    }
  }
  ```

  请参阅[配置 shim](#configure-containerd-shims)。

- 如果运行时被设计为 runc 的直接替代品，则对象包含 `path` 字段和可选的 `runtimeArgs` 字段。

  ```json
  {
    "runtimes": {
      "<runtime>": {
        "path": "/path/to/bin",
        "runtimeArgs": ["...args"]
      }
    }
  }
  ```

  请参阅[配置 runc 直接替代品](#configure-runc-drop-in-replacements)。

在配置文件中更改运行时配置后，您必须重新加载或重启守护进程才能使更改生效：

```console
$ sudo systemctl reload dockerd
```

##### 配置 containerd shim

如果您要注册的运行时实现了 containerd shim，或者如果您想注册使用 runc shim 的运行时，请为运行时条目使用以下格式：

```json
{
  "runtimes": {
    "<runtime>": {
      "runtimeType": "<name-or-path>",
      "options": {}
    }
  }
}
```

`runtimeType` 指的是：

- containerd shim 的完全限定名称。

  shim 的完全限定名称与用于在 containerd 的 CRI 配置中注册运行时的 `runtime_type` 相同。例如，`io.containerd.runsc.v1`。

- containerd shim 二进制文件的路径。

  如果您在 `PATH` 之外安装了 containerd shim 二进制文件，则此选项很有用。

`options` 是可选的。它允许您指定要用于 shim 的运行时配置。您可以在 `options` 中指定的配置参数取决于您正在注册的运行时。对于大多数 shim，支持的配置选项是 `TypeUrl` 和 `ConfigPath`。例如：

```json
{
  "runtimes": {
    "gvisor": {
      "runtimeType": "io.containerd.runsc.v1",
      "options": {
        "TypeUrl": "io.containerd.runsc.v1.options",
        "ConfigPath": "/etc/containerd/runsc.toml"
      }
    }
  }
}
```

您可以使用相同的 runtimeType 配置多个运行时。例如：

```json
{
  "runtimes": {
    "gvisor-foo": {
      "runtimeType": "io.containerd.runsc.v1",
      "options": {
        "TypeUrl": "io.containerd.runsc.v1.options",
        "ConfigPath": "/etc/containerd/runsc-foo.toml"
      }
    },
    "gvisor-bar": {
      "runtimeType": "io.containerd.runsc.v1",
      "options": {
        "TypeUrl": "io.containerd.runsc.v1.options",
        "ConfigPath": "/etc/containerd/runsc-bar.toml"
      }
    }
  }
}
```

当与 `"runtimeType": "io.containerd.runc.v2"` 一起使用时，`options` 字段采用一组特殊的配置参数。有关 runc 参数的更多信息，请参阅 [CRI 插件配置指南](https://github.com/containerd/containerd/blob/v1.7.2/docs/cri/config.md#full-configuration)中的 runc 配置部分。

##### 配置 runc 直接替代品

如果您要注册的运行时可以充当 runc 的直接替代品，您可以使用守护进程配置文件或使用 `dockerd` cli 的 `--add-runtime` 标志来注册运行时。

使用配置文件时，条目使用以下格式：

```json
{
  "runtimes": {
    "<runtime>": {
      "path": "/path/to/binary",
      "runtimeArgs": ["...args"]
    }
  }
}
```

其中 `path` 是运行时可执行文件的绝对路径，或安装在 `PATH` 上的可执行文件的名称：

```json
{
  "runtimes": {
    "runc": {
      "path": "runc"
    }
  }
}
```

`runtimeArgs` 允许您可选地向运行时传递额外的参数。具有此格式的条目使用 containerd runc shim 来调用自定义运行时二进制文件。

使用 `--add-runtime` CLI 标志时，请使用以下格式：

```console
$ sudo dockerd --add-runtime <runtime>=<path>
```

不支持通过命令行定义运行时参数。

有关 runc 直接替代品的示例配置，请参阅[替代容器运行时 > youki](/engine/daemon/alternative-runtimes#youki)

##### 配置默认容器运行时

您可以指定完全限定的 containerd 运行时 shim 的名称，或已注册运行时的名称。您可以使用守护进程配置文件或使用 `dockerd` cli 的 `--default-runtime` 标志指定默认运行时。

使用配置文件时，条目使用以下格式：

```json
{
  "default-runtime": "io.containerd.runsc.v1"
}
```

使用 `--default-runtime` CLI 标志时，请使用以下格式：

```console
$ dockerd --default-runtime io.containerd.runsc.v1
```

#### 独立运行 containerd

默认情况下，Docker 守护进程会自动启动 `containerd`。如果您想控制 `containerd` 的启动，请手动启动 `containerd` 并使用 `--containerd` 标志传递 `containerd` 套接字的路径。例如：

```console
$ sudo dockerd --containerd /run/containerd/containerd.sock
```

#### 配置 cgroup 驱动程序

您可以使用 `--exec-opt native.cgroupdriver` CLI 标志配置运行时应如何管理容器 cgroup。

您只能指定 `cgroupfs` 或 `systemd`。如果您指定 `systemd` 但它不可用，系统会出错。如果您省略 `native.cgroupdriver` 选项，在 cgroup v1 主机上使用 `cgroupfs`，在具有 systemd 的 cgroup v2 主机上使用 `systemd`。

此示例将 `cgroupdriver` 设置为 `systemd`：

```console
$ sudo dockerd --exec-opt native.cgroupdriver=systemd
```

设置此选项适用于守护进程启动的所有容器。

#### 配置容器隔离技术（Windows）

对于 Windows 容器，您可以使用 `--exec-opt isolation` 标志指定要使用的默认容器隔离技术。

以下示例使 `hyperv` 成为默认隔离技术：

```console
> dockerd --exec-opt isolation=hyperv
```

如果在守护进程启动时未指定隔离值，则在 Windows 客户端上，默认为 `hyperv`，在 Windows 服务器上，默认为 `process`。

### 守护进程 DNS 选项

要为所有 Docker 容器设置 DNS 服务器，请使用：

```console
$ sudo dockerd --dns 8.8.8.8
```

要为所有 Docker 容器设置 DNS 搜索域，请使用：

```console
$ sudo dockerd --dns-search example.com
```

### 不安全的注册表

在本节中，"注册表"指的是私有注册表，`myregistry:5000` 是私有注册表的占位符示例。

Docker 认为私有注册表要么是安全的，要么是不安全的。安全注册表使用 TLS，其 CA 证书的副本放置在 Docker 主机的 `/etc/docker/certs.d/myregistry:5000/ca.crt` 中。不安全的注册表要么不使用 TLS（即监听纯文本 HTTP），要么使用 Docker 守护进程未知的 CA 证书的 TLS。后者可能发生在证书未在 `/etc/docker/certs.d/myregistry:5000/` 下找到时，或者证书验证失败时（即 CA 错误）。

默认情况下，Docker 假设所有注册表都是安全的，除了本地注册表。如果 Docker 假设注册表是安全的，则无法与不安全的注册表通信。为了与不安全的注册表通信，Docker 守护进程需要以下两种形式之一的 `--insecure-registry`：

* `--insecure-registry myregistry:5000` 告诉 Docker 守护进程 myregistry:5000 应被视为不安全。
* `--insecure-registry 10.1.0.0/16` 告诉 Docker 守护进程，所有域解析到的 IP 地址是 CIDR 语法描述的子网的一部分的注册表都应被视为不安全。

该标志可以多次使用，以允许将多个注册表标记为不安全。

如果不安全的注册表未标记为不安全，`docker pull`、`docker push` 和 `docker search` 会导致错误消息，提示用户保护注册表或按照上述说明向 Docker 守护进程传递 `--insecure-registry` 标志。

IP 地址属于 127.0.0.0/8 范围的本地注册表从 Docker 1.3.2 开始自动标记为不安全。不建议依赖此功能，因为它可能会在未来发生变化。

启用 `--insecure-registry`，即允许未加密和/或不受信任的通信，在运行本地注册表时可能很有用。但是，由于其使用会产生安全漏洞，因此仅应在测试目的下启用。为了提高安全性，用户应将其 CA 添加到其系统的受信任 CA 列表中，而不是启用 `--insecure-registry`。

#### 传统注册表

不再支持针对仅支持传统 v1 协议的注册表的操作。具体来说，守护进程不会尝试推送、拉取或登录到 v1 注册表。此规则的例外是 `search`，它仍然可以在 v1 注册表上执行。

### 在 HTTPS_PROXY 后面运行 Docker 守护进程

在使用 `HTTPS` 代理的 LAN 中运行时，代理的证书将替换 Docker Hub 的证书。这些证书必须添加到 Docker 主机的配置中：

1. 为您的发行版安装 `ca-certificates` 包
2. 向网络管理员询问代理的 CA 证书，并将其附加到 `/etc/pki/tls/certs/ca-bundle.crt`
3. 然后使用 `HTTPS_PROXY=http://username:password@proxy:port/ dockerd` 启动 Docker 守护进程。`username:` 和 `password@` 是可选的 - 仅当您的代理设置为需要身份验证时才需要。

这仅将代理和身份验证添加到 Docker 守护进程的请求中。要在构建镜像和运行容器时使用代理，请参阅[配置 Docker 以使用代理服务器](/engine/cli/proxy)

### 默认容器停止超时

`--default-stop-timeout` 标志设置当容器没有配置 `--stop-timeout` 时等待容器停止的秒数。默认值在 Linux 上为 `10` 秒，在 Windows 上为 `30` 秒。值为 `0` 表示在强制终止容器之前不等待。负值无效。

您还可以在[守护进程配置文件](#daemon-configuration-file)中使用 `default-stop-timeout` 选项配置超时。您可以在不重启守护进程的情况下重新加载此选项。

### 默认 `ulimit` 设置

`--default-ulimit` 标志允许您设置用于所有容器的默认 `ulimit` 选项。它采用与 `docker run` 的 `--ulimit` 相同的选项。如果未设置这些默认值，则 `ulimit` 设置从 Docker 守护进程继承。传递给 `docker run` 的任何 `--ulimit` 选项都会覆盖守护进程默认值。

使用 `ulimit` 标志设置 `nproc` 时要小心，因为 `nproc` 是由 Linux 设计的，用于设置用户可用的最大进程数，而不是容器。有关详细信息，请参阅 [`docker run` 参考](/reference/cli/docker/container/run#ulimit)。

### 访问授权

Docker 的访问授权可以通过您的组织可以购买或自行构建的授权插件进行扩展。您可以在使用 `--authorization-plugin=PLUGIN_ID` 选项启动 Docker `daemon` 时安装一个或多个授权插件。

```console
$ sudo dockerd --authorization-plugin=plugin1 --authorization-plugin=plugin2,...
```

`PLUGIN_ID` 值可以是插件的名称或其规范文件的路径。插件的实现决定了您是否可以指定名称或路径。请咨询您的 Docker 管理员以获取有关您可用插件的信息。

一旦安装了插件，通过命令行或 Docker 的 Engine API 向 `daemon` 发出的请求将被插件允许或拒绝。如果您安装了多个插件，则每个插件按顺序必须允许请求才能完成。

有关如何创建授权插件的信息，请参阅[授权插件](/engine/extend/plugins_authorization)部分。

### 配置默认的 AppArmor 配置文件

`--apparmor-profile` 选项设置 Docker 默认 `docker-default` 容器配置文件的 AppArmor 配置文件定义的路径。此选项仅在 Linux 主机上受支持。该文件可以是静态配置文件或 Go 模板。

等效的 `daemon.json` 配置是：

```json
{
  "apparmor-profile": "/etc/docker/apparmor/docker-default"
}
```

重启守护进程以应用更改。有关模板值、安全文件放置、安全注意事项和验证，请参阅[自定义默认 AppArmor 配置文件](/engine/security/apparmor#customize-the-default-profile)。

### 守护进程用户命名空间选项

Linux 内核[用户命名空间支持](https://man7.org/linux/man-pages/man7/user_namespaces.7.html)通过使进程（因此也是容器）具有独特的用户和组 ID 范围（该范围在主机系统使用的传统用户和组范围之外）来提供额外的安全性。最重要的安全改进之一是，默认情况下，以 `root` 用户身份运行的容器进程在容器内具有预期的管理权限（有一些限制），但实际上映射到主机上的无特权 `uid`。

有关如何使用此功能以及限制的详细信息，请参阅[使用用户命名空间隔离容器](/engine/security/userns-remap)。

### 配置主机网关 IP

Docker 守护进程支持 `docker run` 和 `docker build` 命令的 `--add-host` 标志的特殊 `host-gateway` 值。此值解析为主机上的地址，以便容器可以连接到主机上运行的服务。

默认情况下，`host-gateway` 解析为默认网桥的 IPv4 地址，如果有 IPv6 地址，则解析为其 IPv6 地址。

您可以使用 dockerd 命令行界面的 `--host-gateway-ip` 标志或守护进程配置文件中的 `host-gateway-ip` 键将其配置为解析为不同的 IP。

要在命令行上提供 IPv4 和 IPv6 地址，请使用两个 `--host-gateway-ip` 选项。

要在守护进程配置文件中提供地址，请使用带有 JSON 数组的 `"host-gateway-ips"`，如下所示。为了与较旧版本的守护进程兼容，单个 IP 地址也可以在选项 `"host-gateway-ip"` 中指定为 JSON 字符串。

```console
$ cat > /etc/docker/daemon.json
{ "host-gateway-ips": ["192.0.2.1", "2001:db8::1111"]}
$ sudo systemctl restart docker
$ docker run -it --add-host host.docker.internal:host-gateway \
  busybox ping host.docker.internal 
PING host.docker.internal (192.0.2.1): 56 data bytes
$ docker run -it --add-host host.docker.internal:host-gateway \
  busybox ping -6 host.docker.internal
PING host.docker.internal (2001:db8::1111): 56 data bytes
```

### 配置 CDI 设备

容器设备接口 (CDI) 是一种[标准化](https://github.com/cncf-tags/container-device-interface/blob/main/SPEC.md)机制，用于容器运行时创建能够与第三方设备交互的容器。

CDI 目前仅支持 Linux 容器，并且自 Docker Engine 28.3.0 起默认启用。

如果请求的设备规范在守护进程的文件系统上可用，Docker 守护进程支持运行带有 CDI 设备的容器。

默认的规范目录是：

- `/etc/cdi/` 用于静态 CDI 规范
- `/var/run/cdi` 用于生成的 CDI 规范

#### 设置自定义位置

要为 CDI 规范设置自定义位置，请在 `daemon.json` 配置文件中使用 `cdi-spec-dirs` 选项，或在 `dockerd` CLI 中使用 `--cdi-spec-dir` 标志：

```json
{
  "cdi-spec-dirs": ["/etc/cdi/", "/var/run/cdi"]
}
```

您可以使用 `docker info` 命令查看配置的 CDI 规范目录。

#### 禁用 CDI 设备

该功能默认启用。要禁用它，请在 `daemon.json` 文件中使用 `cdi` 选项：

```json
"features": {
  "cdi": false
},
```

要检查 CDI 设备的状态，请运行 `docker info`。

#### 守护进程日志格式 {#log-format}

`--log-format` 选项或[守护进程配置文件](#daemon-configuration-file)中的 "log-format" 选项允许您设置守护进程产生的日志格式。日志格式应仅通过 `--log-format` 命令行选项或配置文件中的 "log-format" 字段配置；同时使用命令行选项和配置文件中的 "log-format" 字段会产生错误。如果未设置此选项，则默认为 "text"。

以下示例通过 `--log-format` 命令行选项配置守护进程以使用 `json` 格式的日志：

```console
$ dockerd --log-format=json
# ...
{"level":"info","msg":"API listen on /var/run/docker.sock","time":"2024-09-16T11:06:08.558145428Z"}
```

以下示例显示设置了 "log-format" 的 `daemon.json` 配置文件：

```json
{
  "log-format": "json"
}
```

### 其他选项

IP 伪装使用地址转换来允许没有公共 IP 的容器与互联网上的其他机器通信。这可能会干扰某些网络拓扑，并且可以使用 `--ip-masq=false` 禁用。

Docker 支持 Docker 数据目录 (`/var/lib/docker`) 和 `/var/lib/docker/tmp` 的软链接。可以像这样设置 `DOCKER_TMPDIR` 和数据目录：

```console
$ export DOCKER_TMPDIR=/mnt/disk2/tmp
$ sudo -E dockerd --data-root /var/lib/docker -H unix://
````

#### 默认 cgroup 父级

`--cgroup-parent` 选项允许您为容器设置默认的 cgroup 父级。如果未设置此选项，对于 cgroupfs 驱动程序，默认为 `/docker`，对于 systemd cgroup 驱动程序，默认为 `system.slice`。

如果 cgroup 有前导斜杠 (`/`)，则 cgroup 在根 cgroup 下创建，否则 cgroup 在守护进程 cgroup 下创建。

假设守护进程在 cgroup `daemoncgroup` 中运行，`--cgroup-parent=/foobar` 在 `/sys/fs/cgroup/memory/foobar` 中创建一个 cgroup，而使用 `--cgroup-parent=foobar` 在 `/sys/fs/cgroup/memory/daemoncgroup/foobar` 中创建 cgroup

systemd cgroup 驱动程序对 `--cgroup-parent` 有不同的规则。systemd 通过切片表示层次结构，切片的名称编码树中的位置。因此，systemd cgroup 的 `--cgroup-parent` 应该是切片名称。名称可以由一系列由破折号分隔的名称组成，这些名称描述从根切片到切片的路径。例如，`--cgroup-parent=user-a-b.slice` 意味着容器的内存 cgroup 在 `/sys/fs/cgroup/memory/user.slice/user-a.slice/user-a-b.slice/docker-<id>.scope` 中创建。

此设置也可以按容器设置，使用 `docker create` 和 `docker run` 上的 `--cgroup-parent` 选项，并且优先于守护进程上的 `--cgroup-parent` 选项。

#### 守护进程指标

`--metrics-addr` 选项采用 TCP 地址来提供 metrics API。

要在 `localhost:9323` 上提供 metrics API，您可以指定 `--metrics-addr 127.0.0.1:9323`，从而允许您在 `127.0.0.1:9323/metrics` 上对 API 发出请求，以接收 [prometheus](https://prometheus.io/docs/instrumenting/exposition_formats/) 格式的指标。

端口 `9323` 是[与 Docker 指标关联的默认端口](https://github.com/prometheus/prometheus/wiki/Default-port-allocations)，以避免与其他 Prometheus 导出器和服务发生冲突。

如果您正在运行 Prometheus 服务器，则可以将此地址添加到您的抓取配置中，以让 Prometheus 收集 Docker 上的指标。有关更多信息，请参阅[使用 Prometheus 收集 Docker 指标](/engine/daemon/prometheus)。

#### 节点通用资源

`--node-generic-resources` 选项采用键值对列表 (`key=value`)，允许您在 Swarm 集群中宣告用户定义的资源。

当前预期的用例是宣告 NVIDIA GPU，以便请求 `NVIDIA-GPU=[0-16]` 的服务可以落在具有足够 GPU 供任务运行的节点上。

用法示例：

```json
{
  "node-generic-resources": [
    "NVIDIA-GPU=UUID1",
    "NVIDIA-GPU=UUID2"
  ]
}
```

### 在守护进程中启用功能 (--feature) {#feature}

`--feature` 选项允许您在守护进程中启用或禁用功能。此选项对应于[守护进程配置文件](#daemon-configuration-file)中的 "features" 字段。功能应仅通过 `--feature` 命令行选项或配置文件中的 "features" 字段配置；同时使用命令行选项和配置文件中的 "features" 字段会产生错误。功能选项可以多次指定以配置多个功能。`--feature` 选项接受名称和可选的布尔值。省略值时，默认为 `true`。

以下示例运行启用了 `cdi` 和 `containerd-snapshotter` 功能的守护进程。`cdi` 选项提供了值：

```console
$ dockerd --feature cdi=true --feature containerd-snapshotter
```

以下示例是使用 `daemon.json` 配置文件的等效示例：

```json
{
  "features": {
    "cdi": true,
    "containerd-snapshotter": true
  }
}
```

### 守护进程配置文件

`--config-file` 选项允许您以 JSON 格式为守护进程设置任何配置选项。此文件使用与标志相同的标志名称作为键，但对于允许多个条目的标志，它使用标志名称的复数形式，例如，`labels` 表示 `label` 标志。

配置文件中设置的选项不得与使用标志设置的选项冲突。如果在文件和标志之间复制了选项，则 Docker 守护进程无法启动，无论其值如何。这是有意为之的，可以避免静默忽略配置重新加载中引入的更改。例如，如果您在配置文件中设置守护进程标签，并且还通过 `--label` 标志设置守护进程标签，则守护进程无法启动。文件中不存在的选项在守护进程启动时会被忽略。

`--validate` 选项允许在不启动 Docker 守护进程的情况下验证配置文件。对于无效的配置文件，将返回非零退出代码。

```console
$ dockerd --validate --config-file=/tmp/valid-config.json
configuration OK

$ echo $?
0

$ dockerd --validate --config-file /tmp/invalid-config.json
unable to configure the Docker daemon with file /tmp/invalid-config.json: the following directives don't match any configuration option: unknown-option

$ echo $?
1
```

##### 在 Linux 上

Linux 上配置文件的默认位置是 `/etc/docker/daemon.json`。如果该文件不存在，您需要先创建它。使用 `--config-file` 标志指定非默认位置。

以下是 Linux 上允许的配置选项的完整示例：

```json
{
  "allow-direct-routing": false,
  "apparmor-profile": "",
  "authorization-plugins": [],
  "bip": "",
  "bip6": "",
  "bridge": "",
  "bridge-accept-fwmark": "",
  "builder": {
    "gc": {
      "enabled": true,
      "defaultReservedSpace": "10GB",
      "policy": [
        { "maxUsedSpace": "512MB", "keepDuration": "48h", "filter": [ "type=source.local" ] },
        { "reservedSpace": "10GB", "maxUsedSpace": "100GB", "keepDuration": "1440h" },
        { "reservedSpace": "50GB", "minFreeSpace": "20GB", "maxUsedSpace": "200GB", "all": true }
      ]
    }
  },
  "cgroup-parent": "",
  "containerd": "/run/containerd/containerd.sock",
  "containerd-namespace": "docker",
  "containerd-plugins-namespace": "docker-plugins",
  "data-root": "",
  "debug": true,
  "default-address-pools": [
    {
      "base": "172.30.0.0/16",
      "size": 24
    },
    {
      "base": "172.31.0.0/16",
      "size": 24
    }
  ],
  "default-cgroupns-mode": "private",
  "default-gateway": "",
  "default-gateway-v6": "",
  "default-network-opts": {},
  "default-runtime": "runc",
  "default-shm-size": "64M",
  "default-stop-timeout": 10,
  "default-ulimits": {
    "nofile": {
      "Hard": 64000,
      "Name": "nofile",
      "Soft": 64000
    }
  },
  "dns": [],
  "dns-opts": [],
  "dns-search": [],
  "exec-opts": [],
  "exec-root": "",
  "experimental": false,
  "features": {
    "cdi": true,
    "containerd-snapshotter": true
  },
  "firewall-backend": "",
  "fixed-cidr": "",
  "fixed-cidr-v6": "",
  "group": "",
  "host-gateway-ip": "",
  "hosts": [],
  "proxies": {
    "http-proxy": "http://proxy.example.com:80",
    "https-proxy": "https://proxy.example.com:443",
    "no-proxy": "*.test.example.com,.example.org"
  },
  "icc": false,
  "init": false,
  "init-path": "/usr/libexec/docker-init",
  "insecure-registries": [],
  "ip": "0.0.0.0",
  "ip-forward": false,
  "ip-masq": false,
  "iptables": false,
  "ip6tables": false,
  "ipv6": false,
  "labels": [],
  "live-restore": true,
  "log-driver": "json-file",
  "log-format": "text",
  "log-level": "",
  "log-opts": {
    "cache-disabled": "false",
    "cache-max-file": "5",
    "cache-max-size": "20m",
    "cache-compress": "true",
    "env": "os,customer",
    "labels": "somelabel",
    "max-file": "5",
    "max-size": "10m"
  },
  "max-concurrent-downloads": 3,
  "max-concurrent-uploads": 5,
  "max-download-attempts": 5,
  "mtu": 0,
  "no-new-privileges": false,
  "node-generic-resources": [
    "NVIDIA-GPU=UUID1",
    "NVIDIA-GPU=UUID2"
  ],
  "pidfile": "",
  "raw-logs": false,
  "registry-mirrors": [],
  "runtimes": {
    "cc-runtime": {
      "path": "/usr/bin/cc-runtime"
    },
    "custom": {
      "path": "/usr/local/bin/my-runc-replacement",
      "runtimeArgs": [
        "--debug"
      ]
    }
  },
  "seccomp-profile": "",
  "selinux-enabled": false,
  "shutdown-timeout": 15,
  "storage-driver": "",
  "storage-opts": [],
  "swarm-default-advertise-addr": "",
  "tls": true,
  "tlscacert": "",
  "tlscert": "",
  "tlskey": "",
  "tlsverify": true,
  "userland-proxy": false,
  "userland-proxy-path": "/usr/libexec/docker-proxy",
  "userns-remap": ""
}
```

> [!NOTE]
> 您不能在 `daemon.json` 中设置在守护进程启动时已作为标志设置的选项。在使用 systemd 启动 Docker 守护进程的系统上，`-H` 已经设置，因此您不能在 `daemon.json` 中使用 `hosts` 键来添加监听地址。有关如何使用 systemd drop-in 文件配置守护进程的示例，请参阅[自定义 Docker 守护进程选项](/engine/daemon/proxy#systemd-unit-file)。

##### 在 Windows 上

Windows 上配置文件的默认位置是 `%programdata%\docker\config\daemon.json`。如果该文件不存在，您需要先创建它。使用 `--config-file` 标志指定非默认位置。

以下是 Windows 上允许的配置选项的完整示例：

```json
{
  "authorization-plugins": [],
  "bridge": "",
  "containerd": "\\\\.\\pipe\\containerd-containerd",
  "containerd-namespace": "docker",
  "containerd-plugins-namespace": "docker-plugins",
  "data-root": "",
  "debug": true,
  "default-network-opts": {},
  "default-runtime": "",
  "default-stop-timeout": 30,
  "default-ulimits": {},
  "dns": [],
  "dns-opts": [],
  "dns-search": [],
  "exec-opts": [],
  "experimental": false,
  "features": {},
  "fixed-cidr": "",
  "group": "",
  "host-gateway-ip": "",
  "hosts": [],
  "insecure-registries": [],
  "labels": [],
  "log-driver": "",
  "log-format": "text",
  "log-level": "",
  "max-concurrent-downloads": 3,
  "max-concurrent-uploads": 5,
  "max-download-attempts": 5,
  "mtu": 0,
  "pidfile": "",
  "raw-logs": false,
  "registry-mirrors": [],
  "shutdown-timeout": 15,
  "storage-driver": "",
  "storage-opts": [],
  "swarm-default-advertise-addr": "",
  "tlscacert": "",
  "tlscert": "",
  "tlskey": "",
  "tlsverify": true
}
```

`default-runtime` 选项默认未设置，在这种情况下 dockerd 会自动检测运行时。此检测基于 `containerd` 标志是否已设置。

接受的值：

- `com.docker.hcsshim.v1` - 这是 Docker 自首次添加 Windows 支持以来一直使用的内置运行时，使用 Windows 中的 v1 HCS API。
- `io.containerd.runhcs.v1` - 这使用 containerd `runhcs` shim 运行容器，并使用 Windows 中的 v2 HCS API。

#### 功能选项

`daemon.json` 中的可选字段 `features` 允许您启用或禁用特定的守护进程功能。

```json
{
  "features": {
    "some-feature": true,
    "some-disabled-feature-enabled-by-default": false
  }
}
```

功能选项列表包括：

- `containerd-snapshotter`：设置为 `true` 时，守护进程使用 containerd 快照器而不是经典存储驱动程序来存储镜像和容器数据。有关更多信息，请参阅 [containerd 存储](/engine/storage/containerd)。
- `windows-dns-proxy`：设置为 `true` 时，守护进程的内部 DNS 解析器将请求转发到外部服务器。如果没有这个，大多数在容器中运行的应用程序仍然能够使用容器本身配置的辅助 DNS 服务器，但 `nslookup` 将无法解析外部名称。当前默认值为 `false`，在未来版本中将更改为 `true`。此选项仅在 Windows 上允许。

  > [!WARNING]
  > `windows-dns-proxy` 功能标志将在未来版本中删除。

#### 配置重新加载行为

某些选项可以在守护进程运行时重新配置，而无需重启进程。守护进程在 Linux 中使用 `SIGHUP` 信号重新加载，在 Windows 中使用键为 `Global\docker-daemon-config-$PID` 的全局事件。您可以修改配置文件中的选项，但守护进程仍然会检查与指定的 CLI 标志的冲突设置。如果存在冲突，守护进程将无法重新配置自身，但不会停止执行。

当前支持可重新配置的选项列表如下：

| 选项                               | 说明                                                                                                 |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `debug`                            | 切换守护进程的调试模式。                                                                           |
| `labels`                           | 用新的标签集替换守护进程标签。                                                        |
| `live-restore`                     | 切换[实时恢复](/engine/daemon/live-restore)。                                |
| `max-concurrent-downloads`         | 配置每次拉取的最大并发下载数。                                                      |
| `max-concurrent-uploads`           | 配置每次推送的最大并发上传数。                                                        |
| `max-download-attempts`            | 配置每次拉取的最大下载尝试次数。                                                         |
| `default-runtime`                  | 配置在容器创建时未指定运行时时要使用的运行时。                                |
| `default-stop-timeout`             | 配置停止没有容器特定超时的容器的超时时间。                     |
| `runtimes`                         | 配置可用于运行容器的 OCI 运行时列表。                           |
| `authorization-plugin`             | 指定要使用的授权插件。                                                                 |
| `insecure-registries`              | 指定守护进程应视为不安全的注册表列表。                                    |
| `registry-mirrors`                 | 指定注册表镜像列表。                                                                       |
| `shutdown-timeout`                 | 使用新的关闭所有容器的超时时间配置守护进程的现有配置超时。 |
| `features`                         | 启用或禁用特定功能。                                                                      |

### 运行多个守护进程

> [!NOTE]
> 在单个主机上运行多个守护进程被视为实验性功能。您可能会遇到未解决的问题，在某些情况下事情可能无法按预期工作。

本节介绍如何在单个主机上运行多个 Docker 守护进程。要运行多个守护进程，您必须配置每个守护进程，使其不会与同一主机上的其他守护进程冲突。您可以通过提供标志或使用[守护进程配置文件](#daemon-configuration-file)来设置这些选项。

必须为每个守护进程配置以下守护进程选项：

```text
-b, --bridge=                          将容器连接到网络网桥
--exec-root=/var/run/docker            Docker execdriver 的根目录
--data-root=/var/lib/docker            持久化 Docker 数据的根目录
-p, --pidfile=/var/run/docker.pid      用于守护进程 PID 文件的路径
-H, --host=[]                          要连接的守护进程套接字
--iptables=true                        启用添加 iptables 规则
--config-file=/etc/docker/daemon.json  守护进程配置文件
--tlscacert="~/.docker/ca.pem"         仅信任由此 CA 签名的证书
--tlscert="~/.docker/cert.pem"         TLS 证书文件的路径
--tlskey="~/.docker/key.pem"           TLS 密钥文件的路径
```

当您的守护进程为这些标志使用不同的值时，您可以在同一主机上运行它们而不会出现任何问题。理解这些选项的含义并正确使用它们很重要。

- `-b, --bridge=` 标志设置为 `docker0` 作为默认网桥网络。它在您安装 Docker 时会自动创建。如果您不使用默认值，则必须手动创建和配置网桥，或将其设置为 'none'：`--bridge=none`
- `--exec-root` 是存储容器状态的路径。默认值为 `/var/run/docker`。在此处为正在运行的守护进程指定路径。
- `--data-root` 是存储持久化数据（如镜像、卷和集群状态）的路径。默认值为 `/var/lib/docker`。为避免与其他守护进程发生任何冲突，请为每个守护进程单独设置此参数。
- `-p, --pidfile=/var/run/docker.pid` 是存储守护进程进程 ID 的路径。在此处为您的 PID 文件指定路径。
- `--host=[]` 指定 Docker 守护进程监听客户端连接的位置。如果未指定，则默认为 `/var/run/docker.sock`。
- `--iptables=false` 阻止 Docker 守护进程添加 iptables 规则。如果多个守护进程管理 iptables 规则，它们可能会覆盖另一个守护进程设置的规则。请注意，禁用此选项需要您手动添加 iptables 规则以公开容器端口。如果您阻止 Docker 添加 iptables 规则，即使您将 `--ip-masq` 设置为 `true`，Docker 也不会添加 IP 伪装规则。如果没有 IP 伪装规则，当使用除默认网桥以外的网络时，Docker 容器无法连接到外部主机或互联网。
- `--config-file=/etc/docker/daemon.json` 是存储配置文件的路径。您可以使用它代替守护进程标志。为每个守护进程指定路径。
- `--tls*` Docker 守护进程支持强制加密和经过身份验证的远程连接的 `--tlsverify` 模式。`--tls*` 选项允许为各个守护进程使用特定证书。

没有网络的单独 "bootstrap" Docker 守护进程实例的示例脚本：

```console
$ sudo dockerd \
        -H unix:///var/run/docker-bootstrap.sock \
        -p /var/run/docker-bootstrap.pid \
        --iptables=false \
        --ip-masq=false \
        --bridge=none \
        --data-root=/var/lib/docker-bootstrap \
        --exec-root=/var/run/docker-bootstrap
```

### 默认网络选项

`daemon.json` 配置文件中的 `default-network-opts` 键和等效的 `--default-network-opt` CLI 标志允许您为新网络指定网络驱动程序选项的默认值。

以下示例显示如何使用 `daemon.json` 文件为 `bridge` 驱动程序配置选项。

```json
{
  "default-network-opts": {
    "bridge": {
      "com.docker.network.bridge.host_binding_ipv4": "127.0.0.1",
      "com.docker.network.driver.mtu": "1234"
    }
  }
}
```

此示例使用 `bridge` 网络驱动程序。有关可用驱动程序选项的概述，请参阅[网桥网络驱动程序页面](/engine/network/drivers/bridge#options)。

更改配置并重启守护进程后，您创建的新网络将使用这些选项配置作为默认值。

```console
$ docker network create mynet
$ docker network inspect mynet --format "{{json .Options}}"
{"com.docker.network.bridge.host_binding_ipv4":"127.0.0.1","com.docker.network.driver.mtu":"1234"}
```

请注意，更改此守护进程配置不会影响预先存在的网络。

使用 `--default-network-opt` CLI 标志对于测试和调试目的很有用，但您应该首选使用 `daemon.json` 文件进行持久化守护进程配置。CLI 标志期望值的格式为 `driver=opt=value`，例如：

```console
$ sudo dockerd \
  --default-network-opt bridge=com.docker.network.bridge.host_binding_ipv4=127.0.0.1 \
  --default-network-opt bridge=com.docker.network.driver.mtu=1234
```
