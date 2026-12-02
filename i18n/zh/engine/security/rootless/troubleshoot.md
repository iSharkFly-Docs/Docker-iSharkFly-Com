---
title: 故障排除
description: Rootless 模式的故障排除
---

# 故障排除

### 特定发行版提示

<Tabs :tabs="[{label:'Ubuntu',value:'Ubuntu'},{label:'Arch Linux',value:'Arch Linux'},{label:'openSUSE 和 SLES',value:'openSUSE and SLES'},{label:'CentOS、RHEL 和 Fedora',value:'CentOS, RHEL, and Fedora'}]">

<TabItem value="Ubuntu">

- Ubuntu 24.04 及更高版本默认启用受限的非特权用户命名空间，这会阻止非特权进程创建用户命名空间，除非配置了 AppArmor 配置文件以允许程序使用非特权用户命名空间。

  如果您使用 deb 软件包安装 `docker-ce-rootless-extras`（`apt-get install docker-ce-rootless-extras`），则 `rootlesskit` 的 AppArmor 配置文件已与 `apparmor` deb 软件包捆绑在一起。使用此安装方法，您无需添加任何手动的 AppArmor 配置。但是，如果您使用[安装脚本](https://get.docker.com/rootless)安装 rootless extras，则必须手动为 `rootlesskit` 添加 AppArmor 配置文件：

  1. 创建并安装当前登录用户的 AppArmor 配置文件：

     ```console
     $ filename=$(echo $HOME/bin/rootlesskit | sed -e 's@^/@@' -e 's@/@.@g')
     $ [ ! -z "${filename}" ] && sudo cat <<EOF > /etc/apparmor.d/${filename}
     abi <abi/4.0>,
     include <tunables/global>

     "$HOME/bin/rootlesskit" flags=(unconfined) {
       userns,

       include if exists <local/${filename}>
     }
     EOF
     ```
  2. 重启 AppArmor。

     ```console
     $ systemctl restart apparmor.service
     ```

</TabItem>

<TabItem value="Arch Linux">

- 将 `kernel.unprivileged_userns_clone=1` 添加到 `/etc/sysctl.conf`（或 `/etc/sysctl.d`）并运行 `sudo sysctl --system`

</TabItem>

<TabItem value="openSUSE and SLES">

- 需要 `sudo modprobe ip_tables iptable_mangle iptable_nat iptable_filter`。
  根据配置，其他发行版也可能需要这样做。

- 已知在 openSUSE 15 和 SLES 15 上可以工作。

</TabItem>

<TabItem value="CentOS, RHEL, and Fedora">

- 对于 RHEL 8 和类似的发行版，建议安装 `fuse-overlayfs`。运行 `sudo dnf install -y fuse-overlayfs`。
  在 RHEL 9 和类似的发行版上不需要此步骤。

- 您可能需要 `sudo dnf install -y iptables`。

</TabItem>

</Tabs>

## 已知限制

- 仅支持以下存储驱动程序：
  - `overlay2`（仅在内核 5.11 或更高版本上运行时）
  - `fuse-overlayfs`（仅在内核 4.18 或更高版本上运行时，并且已安装 `fuse-overlayfs`）
  - `btrfs`（仅在内核 4.18 或更高版本上运行时，或 `~/.local/share/docker` 使用 `user_subvol_rm_allowed` 挂载选项挂载时）
  - `vfs`
- 仅在使用 cgroup v2 和 systemd 运行时才支持 cgroup。请参阅[限制资源](/engine/security/rootless/tips#limiting-resources)。
- 不支持以下功能：
  - AppArmor
  - Checkpoint
  - Overlay network
  - 公开 SCTP 端口
- 要使用 `ping` 命令，请参阅[路由 ping 数据包](/engine/security/rootless/tips#routing-ping-packets)。
- 要公开特权 TCP/UDP 端口（< 1024），请参阅[公开特权端口](/engine/security/rootless/tips#exposing-privileged-ports)。
- `docker inspect` 中显示的 `IPAddress` 在 RootlessKit 的网络命名空间内命名空间化。
  这意味着在不使用 `nsenter` 进入网络命名空间的情况下，无法从主机访问该 IP 地址。
- 使用 `docker run -p` 进行端口转发默认不会传播源 IP 地址。
  请参阅[`docker run -p` 不传播源 IP 地址](#docker-run--p-does-not-propagate-source-ip-addresses)以启用源 IP 传播。
- 不支持将 NFS 挂载作为 docker "data-root"。此限制不特定于 rootless 模式。
- 使用 `--cap-add` 添加的功能仅适用于由容器的用户命名空间管理的资源。它们不授予对主机或其他全局资源的权限。因此，需要[初始用户命名空间](https://man7.org/linux/man-pages/man7/user_namespaces.7.html)中的功能的操作仍然可能失败。

### 历史限制

#### 直到 Docker Engine v29.5

- 主机网络（`docker run --net=host`）在 RootlessKit 内命名空间化。
  这意味着使用 `--net=host` 的容器监听的端口无法从真实的主机网络命名空间访问。

## 故障排除

### 当系统上存在 systemd 时无法使用 systemd 安装

```console
$ dockerd-rootless-setuptool.sh install
[INFO] systemd not detected, dockerd-rootless.sh needs to be started manually:
...
```
如果您通过 `sudo su` 切换到您的用户，`rootlesskit` 无法正确检测 systemd。对于无法登录的用户，您必须使用 `systemd-container` 软件包的一部分 `machinectl` 命令。安装 `systemd-container` 后，使用以下命令切换到 `myuser`：
```console
$ sudo machinectl shell myuser@
```
其中 `myuser@` 是您所需的用户名，@ 表示此机器。

### 启动 Docker 守护进程时出错

**\[rootlesskit:parent\] error: failed to start the child: fork/exec /proc/self/exe: operation not permitted**

当 `/proc/sys/kernel/unprivileged_userns_clone` 的值设置为 0 时，通常会出现此错误：

```console
$ cat /proc/sys/kernel/unprivileged_userns_clone
0
```

要解决此问题，请将 `kernel.unprivileged_userns_clone=1` 添加到 `/etc/sysctl.conf`（或 `/etc/sysctl.d`）并运行 `sudo sysctl --system`。

**\[rootlesskit:parent\] error: failed to start the child: fork/exec /proc/self/exe: no space left on device**

当 `/proc/sys/user/max_user_namespaces` 的值太小时，通常会出现此错误：

```console
$ cat /proc/sys/user/max_user_namespaces
0
```

要解决此问题，请将 `user.max_user_namespaces=28633` 添加到 `/etc/sysctl.conf`（或 `/etc/sysctl.d`）并运行 `sudo sysctl --system`。

**\[rootlesskit:parent\] error: failed to setup UID/GID map: failed to compute uid/gid map: No subuid ranges found for user 1001 ("testuser")**

当 `/etc/subuid` 和 `/etc/subgid` 未配置时会出现此错误。请参阅[先决条件](/engine/security/rootless/#prerequisites)。

**could not get XDG_RUNTIME_DIR**

当未设置 `$XDG_RUNTIME_DIR` 时会出现此错误。

在非 systemd 主机上，您需要创建一个目录，然后设置路径：

```console
$ export XDG_RUNTIME_DIR=$HOME/.docker/xrd
$ rm -rf $XDG_RUNTIME_DIR
$ mkdir -p $XDG_RUNTIME_DIR
$ dockerd-rootless.sh
```

> [!NOTE]
>
> 您必须在每次注销时删除该目录。

在 systemd 主机上，使用 `pam_systemd` 登录主机（见下文）。
该值将自动设置为 `/run/user/$UID` 并在每次注销时清理。

**`systemctl --user` 失败并显示 "Failed to connect to bus: No such file or directory"**

当您使用 `sudo` 从 root 用户切换到非 root 用户时，通常会出现此错误：

```console
# sudo -iu testuser
$ systemctl --user start docker
Failed to connect to bus: No such file or directory
```

您需要使用 `pam_systemd` 登录，而不是 `sudo -iu <USERNAME>`。例如：

- 通过图形控制台登录
- `ssh <USERNAME>@localhost`
- `machinectl shell <USERNAME>@`

**守护进程不会自动启动**

您需要 `sudo loginctl enable-linger $(whoami)` 以启用守护进程自动启动。
请参阅[高级用法](/engine/security/rootless/tips#advanced-usage)。

### `docker pull` 错误

**docker: failed to register layer: Error processing tar file(exit status 1): lchown &lt;FILE&gt;: invalid argument**

当 `/etc/subuid` 或 `/etc/subgid` 中的可用条目数不足时会出现此错误。所需的条目数因镜像而异。但是，65,536 个条目足以满足大多数镜像的需要。请参阅[先决条件](/engine/security/rootless/#prerequisites)。

**docker: failed to register layer: ApplyLayer exit status 1 stdout:  stderr: lchown &lt;FILE&gt;: operation not permitted**

当 `~/.local/share/docker` 位于 NFS 上时，通常会出现此错误。

解决方法是在 `~/.config/docker/daemon.json` 中指定非 NFS 的 `data-root` 目录，如下所示：
```json
{"data-root":"/somewhere-out-of-nfs"}
```

### `docker run` 错误

**docker: Error response from daemon: OCI runtime create failed: ...: read unix @-&gt;/run/systemd/private: read: connection reset by peer: unknown.**

当用户的 dbus 守护进程未运行时，在 cgroup v2 主机上通常会出现此错误。

```console
$ systemctl --user is-active dbus
inactive

$ docker run hello-world
docker: Error response from daemon: OCI runtime create failed: container_linux.go:380: starting container process caused: process_linux.go:385: applying cgroup configuration for process caused: error while starting unit "docker
-931c15729b5a968ce803784d04c7421f791d87e5ca1891f34387bb9f694c488e.scope" with properties [{Name:Description Value:"libcontainer container 931c15729b5a968ce803784d04c7421f791d87e5ca1891f34387bb9f694c488e"} {Name:Slice Value:"use
r.slice"} {Name:PIDs Value:@au [4529]} {Name:Delegate Value:true} {Name:MemoryAccounting Value:true} {Name:CPUAccounting Value:true} {Name:IOAccounting Value:true} {Name:TasksAccounting Value:true} {Name:DefaultDependencies Val
ue:false}]: read unix @->/run/systemd/private: read: connection reset by peer: unknown.
```

要解决此问题，请运行 `sudo apt-get install -y dbus-user-session` 或 `sudo dnf install -y dbus-daemon`，然后重新登录。

如果错误仍然存在，请尝试运行 `systemctl --user enable --now dbus`（不使用 sudo）。

**`--cpus`、`--memory` 和 `--pids-limit` 被忽略**

这是 cgroup v1 模式下的预期行为。
要使用这些标志，主机需要配置为启用 cgroup v2。
有关更多信息，请参阅[限制资源](/engine/security/rootless/tips#limiting-resources)。

### 网络错误

本节提供 rootless 模式下网络的故障排除技巧。

rootless 模式下的网络通过 RootlessKit 中的网络和端口驱动程序支持。网络性能和特性取决于您使用的网络和端口驱动程序的组合。如果您遇到与网络相关的意外行为或性能问题，请查看以下表格，该表格显示了 RootlessKit 支持的配置以及它们的比较：

| 网络驱动         | 端口驱动              | 网络吞吐量     | 端口吞吐量      | 源 IP 传播         | 无 SUID | 备注                                                                        |
| -------------- | -------------------- | -------------- | --------------- | --------------------- | ------- | ---------------------------------------------------------------------------- |
| `gvisor-tap-vsock`| `builtin`         | 慢             | 快速 ✅         | ✅ (*)                | ✅      | 未安装 slirp4netns 时的默认值                                                |
| `slirp4netns`     | `builtin`         | 慢             | 快速 ✅         | ✅ (*)                | ✅      | 安装 slirp4netns 时的默认值                                                  |
| `vpnkit`          | `builtin`         | 慢             | 快速 ✅         | ✅ (*)                | ✅      | 旧版                                                                        |
| `gvisor-tap-vsock`| `gvisor-tap-vsock`| 慢             | 慢              | ❌                    | ✅      | 不推荐。请改用 `builtin` 端口驱动程序。                                       |
| `slirp4netns`     | `slirp4netns`     | 慢             | 慢              | ✅                    | ✅      |                                                                              |
| `pasta`           | `implicit`        | 慢             | 快速 ✅         | ✅                    | ✅      | 实验性；需要 pasta 版本 2023_12_04 或更高版本                                 |
| `pasta`           | `pesto`           | —              | —               | —                     | —       | 仅 IPv4；需要 Docker Engine 29.8+                                           |
| `lxc-user-nic`    | `builtin`         | 快速 ✅        | 快速 ✅         | ✅ (*)                | ❌      | 实验性                                                                       |
| `bypass4netns`    | `bypass4netns`    | 快速 ✅        | 快速 ✅         | ✅                    | ✅      | **注意：**未集成到 RootlessKit 中，因为它需要自定义 seccomp 配置文件            |

(*) 自 RootlessKit v3.0 起适用。还需要禁用 `userland-proxy`。

有关特定网络问题故障排除的信息，请参阅：

- [`docker run -p` 失败并显示 `cannot expose privileged port`](#docker-run--p-fails-with-cannot-expose-privileged-port)
- [Ping 不起作用](#ping-doesnt-work)
- [`docker inspect` 中显示的 `IPAddress` 无法访问](#ipaddress-shown-in-docker-inspect-is-unreachable)
- [`--net=host` 不在主机网络命名空间上监听端口](#--nethost-doesnt-listen-ports-on-the-host-network-namespace)
- [网络速度慢](#network-is-slow)
- [`docker run -p` 不传播源 IP 地址](#docker-run--p-does-not-propagate-source-ip-addresses)

#### `docker run -p` 失败并显示 `cannot expose privileged port`

当将特权端口（< 1024）指定为主机端口时，`docker run -p` 会失败并显示此错误。

```console
$ docker run -p 80:80 nginx:alpine
docker: Error response from daemon: driver failed programming external connectivity on endpoint focused_swanson (9e2e139a9d8fc92b37c36edfa6214a6e986fa2028c0cc359812f685173fa6df7): Error starting userland proxy: error while calling PortManager.AddPort(): cannot expose privileged port 80, you might need to add "net.ipv4.ip_unprivileged_port_start=0" (currently 1024) to /etc/sysctl.conf, or set CAP_NET_BIND_SERVICE on rootlesskit binary, or choose a larger port number (>= 1024): listen tcp 0.0.0.0:80: bind: permission denied.
```

当您遇到此错误时，请考虑使用非特权端口。例如，使用 8080 而不是 80。

```console
$ docker run -p 8080:80 nginx:alpine
```

要允许公开特权端口，请参阅[公开特权端口](/engine/security/rootless/tips#exposing-privileged-ports)。

#### Ping 不起作用

当 `/proc/sys/net/ipv4/ping_group_range` 设置为 `1 0` 时，Ping 不起作用：

```console
$ cat /proc/sys/net/ipv4/ping_group_range
1       0
```

有关详细信息，请参阅[路由 ping 数据包](/engine/security/rootless/tips#routing-ping-packets)。

#### `docker inspect` 中显示的 `IPAddress` 无法访问

这是预期行为，因为守护进程在 RootlessKit 的网络命名空间内命名空间化。请改用 `docker run -p`。

#### `--net=host` 不在主机网络命名空间上监听端口

这是 Docker Engine v29.5 之前的预期行为，因为守护进程在 RootlessKit 的网络命名空间内命名空间化。请改用 `docker run -p`，或升级到 Docker Engine v29.5 或更高版本。

#### 网络速度慢

具有 rootless 模式的 Docker 使用在用户模式下运行的 TCP/IP 栈，例如：
- [slirp4netns](https://github.com/rootless-containers/slirp4netns)（安装 slirp4netns 时的默认值）
- [pasta](https://passt.top/passt/about/)
- [VPNKit](https://github.com/moby/vpnkit)
- [gvisor-tap-vsock](https://github.com/containers/gvisor-tap-vsock)（未安装上述任何一个时的默认值）

用户模式下的 TCP/IP 栈通常比内核模式下的慢，性能可能因使用的网络驱动程序而异。

有关更多信息，请参阅 [RootlessKit 文档](https://github.com/rootless-containers/rootlesskit/blob/v3.0.0/docs/network.md)。

##### 解决方法 1：绕过用户模式 TCP/IP 栈

使用 `docker run --net=host` 绕过用户模式 TCP/IP 栈。
这从 Docker Engine v29.5 起适用。
但是，这要求容器共享主机网络命名空间，出于安全原因，这可能不是理想的选择。

##### 解决方法 2：禁用用户模式 TCP/IP 栈

或者，您可以使用 `lxc-user-nic` 网络驱动程序（实验性）完全禁用用户模式 TCP/IP 栈。
但是，这需要配置 `/etc/lxc/lxc-usernet` 以启用特权帮助程序。

```bash
sudo apt-get install -y lxc
sudo mkdir -p /etc/lxc
cat <<EOF | sudo tee /etc/lxc/lxc-usernet
# USERNAME TYPE BRIDGE COUNT
$USER veth lxcbr0 10
EOF
```

此外，请确保 rootful 守护进程未运行，因为其 iptables 规则可能会干扰 `lxc-user-nic` 驱动程序。
```console
$ systemctl is-active docker.service
inactive

$ systemctl is-active docker.socket
inactive
```

可以通过创建 `~/.config/systemd/user/docker.service.d/override.conf` 并包含以下内容来指定网络驱动程序：

```systemd
[Service]
Environment="DOCKERD_ROOTLESS_ROOTLESSKIT_NET=lxc-user-nic"
# 可选：指定 MTU（可能影响吞吐量）
# Environment="DOCKERD_ROOTLESS_ROOTLESSKIT_MTU=<INTEGER>"
```

然后重启守护进程：
```bash
systemctl --user daemon-reload
systemctl --user restart docker
```

#### `docker run -p` 不传播源 IP 地址

<Tabs :tabs="[{label:'RootlessKit v3.0 或更高版本',value:'RootlessKit v3.0 or later'},{label:'早期版本',value:'Prior versions'}]">

<TabItem value="RootlessKit v3.0 or later">

这是因为 Docker Engine 的 `userland-proxy` 与 RootlessKit 的源 IP 传播不兼容。

要禁用 userland-proxy，请将以下配置添加到 `~/.config/docker/daemon.json`：

```json
{"userland-proxy": false}
```

然后重启守护进程：

```bash
systemctl --user restart docker
```

您可能还需要加载 `br_netfilter` 内核模块：

```bash
sudo tee /etc/modules-load.d/docker.conf <<EOF >/dev/null
br_netfilter
EOF

sudo systemctl restart systemd-modules-load.service
```

</TabItem>

<TabItem value="Prior versions">

这是因为 RootlessKit 的 `builtin` 端口在 v3.0 之前不支持源 IP 传播。要启用源 IP 传播，您可以：

- 使用 `slirp4netns` RootlessKit 端口驱动程序
- 使用 `pasta` RootlessKit 网络驱动程序，配合 `implicit` 端口驱动程序

`pasta` 网络驱动程序是实验性的，但与 `slirp4netns` 端口驱动程序相比，提供了改进的吞吐量性能。`pasta` 驱动程序需要 Docker Engine 版本 25.0 或更高版本。

要更改 RootlessKit 网络配置：

1. 在 `~/.config/systemd/user/docker.service.d/override.conf` 创建一个文件。
2. 根据您想使用的配置添加以下内容：

   - `slirp4netns`

      ```systemd
      [Service]
      Environment="DOCKERD_ROOTLESS_ROOTLESSKIT_NET=slirp4netns"
      Environment="DOCKERD_ROOTLESS_ROOTLESSKIT_PORT_DRIVER=slirp4netns"
      ```

   - `pasta` 网络驱动程序配合 `implicit` 端口驱动程序

      ```systemd
      [Service]
      Environment="DOCKERD_ROOTLESS_ROOTLESSKIT_NET=pasta"
      Environment="DOCKERD_ROOTLESS_ROOTLESSKIT_PORT_DRIVER=implicit"
      ```

3. 重启守护进程：

   ```console
   $ systemctl --user daemon-reload
   $ systemctl --user restart docker
   ```

</TabItem>

</Tabs>

有关 RootlessKit 网络选项的更多信息，请参阅：

- [网络驱动程序](https://github.com/rootless-containers/rootlesskit/blob/v3.0.0/docs/network.md)
- [端口驱动程序](https://github.com/rootless-containers/rootlesskit/blob/v3.0.0/docs/port.md)

### 调试技巧

**进入 `dockerd` 命名空间**

`dockerd-rootless.sh` 脚本在其自己的用户、挂载和网络命名空间中执行 `dockerd`。

要进行调试，您可以通过运行 `nsenter -U --preserve-credentials -n -m -t $(cat $XDG_RUNTIME_DIR/docker.pid)` 进入命名空间。

## 卸载

要删除 Docker 守护进程的 systemd 服务，请运行 `dockerd-rootless-setuptool.sh uninstall`：

```console
$ dockerd-rootless-setuptool.sh uninstall
+ systemctl --user stop docker.service
+ systemctl --user disable docker.service
Removed /home/testuser/.config/systemd/user/default.target.wants/docker.service.
[INFO] Uninstalled docker.service
[INFO] This uninstallation tool does NOT remove Docker binaries and data.
[INFO] To remove data, run: `/usr/bin/rootlesskit rm -rf /home/testuser/.local/share/docker`
```

如果您已将环境变量 PATH 和 DOCKER_HOST 添加到 `~/.bashrc`，请取消设置它们。

要删除数据目录，请运行 `rootlesskit rm -rf ~/.local/share/docker`。

要删除二进制文件，如果您使用软件包管理器安装了 Docker，请删除 `docker-ce-rootless-extras` 软件包。
如果您使用 https://get.docker.com/rootless 安装了 Docker（[不使用软件包安装](/engine/security/rootless/#install)），请删除 `~/bin` 下的二进制文件：
```console
$ cd ~/bin
$ rm -f containerd containerd-shim containerd-shim-runc-v2 ctr docker docker-init docker-proxy dockerd dockerd-rootless-setuptool.sh dockerd-rootless.sh rootlesskit rootlesskit-docker-proxy runc vpnkit
```
