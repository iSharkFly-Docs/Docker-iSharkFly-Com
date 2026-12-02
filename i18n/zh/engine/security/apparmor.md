---
title: Docker 的 AppArmor 安全配置文件
description: 在 Docker 中启用 AppArmor
---

# Docker 的 AppArmor 安全配置文件

AppArmor（应用程序装甲）是一个 Linux 安全模块，可保护操作系统及其应用程序免受安全威胁。要使用它，系统管理员将 AppArmor 安全配置文件与每个程序关联。Docker 期望找到已加载并强制执行的 AppArmor 策略。

Docker 自动为名为 `docker-default` 的容器生成并加载默认配置文件。Docker 二进制文件在 `tmpfs` 中生成此配置文件，然后将其加载到内核中。

> [!NOTE]
>
> 此配置文件用于容器，而不是 Docker 守护进程。

Docker 引擎守护进程的配置文件存在，但目前未随 `deb` 软件包一起安装。如果你对守护进程配置文件的源代码感兴趣，它位于 Docker 引擎源代码库中的 [contrib/apparmor](https://github.com/moby/moby/tree/master/contrib/apparmor)。

## 了解策略

`docker-default` 配置文件是运行容器的默认配置文件。它具有适度的保护性，同时提供广泛的应用程序兼容性。该配置文件是从以下[模板](https://github.com/moby/profiles/blob/main/apparmor/template.go)生成的。

当你运行容器时，它使用 `docker-default` 策略，除非你使用 `security-opt` 选项覆盖它。例如，以下命令明确指定默认策略：

```console
$ docker run --rm -it --security-opt apparmor=docker-default hello-world
```

## 自定义默认配置文件

从 Docker 引擎 29.8 开始，你可以将守护进程配置为从自定义模板生成 `docker-default` 配置文件。这会更改使用 `docker-default` 的容器的策略。没有显式 AppArmor 配置文件的特权容器使用 `unconfined`，配置了其他配置文件的容器继续使用该设置。

模板使用 Go [text/template](https://pkg.go.dev/text/template) 语法。Docker 在守护进程启动时渲染并加载它。使用内置的 [`baseTemplate`](https://github.com/moby/profiles/blob/main/apparmor/template.go) 作为起点，因为它包含支持的主机之间兼容性所需的规则和模板替换。

> [!CAUTION]
>
> 自定义模板可能会降低容器隔离性。审查并测试对内置策略的每项更改。

### 创建模板

复制 `baseTemplate` 反引号之间的内容并将其保存为 `/etc/docker/apparmor/docker-default`。在 Docker 渲染之前，模板不是完整的 AppArmor 配置文件。将文件存储在 AppArmor 配置文件目录（`/etc/apparmor.d`）之外，因为主机 AppArmor 服务可能会在 Docker 渲染之前尝试解析模板。

根据需要修改策略规则。Docker 提供以下模板数据：

- `.Abi`：当主机提供 AppArmor ABI 时为 `abi/3.0`，否则为空字符串
- `.Name`：配置文件名称，`docker-default`
- `.DaemonProfile`：守护进程的 AppArmor 配置文件，或 `unconfined`
- `.Imports`：全局作用域的主机特定声明和包含
- `.InnerImports`：配置文件作用域的主机特定包含

保留内置模板中的 `.Abi`、`.Name`、`.Imports` 和 `.InnerImports` 替换。在允许来自守护进程的信号的规则中使用 `.DaemonProfile`。

### 配置守护进程

在守护进程配置中将 `apparmor-profile` 设置为模板路径：

```json [/etc/docker/daemon.json]
{
  "apparmor-profile": "/etc/apparmor.d/containers/my-custom-docker-profile.tpl"
}
```

你也可以使用 `dockerd --apparmor-profile=/etc/apparmor.d/containers/my-custom-docker-profile.tpl` 标志传递路径。不要同时在标志和 `daemon.json` 中配置该选项。

### 重启和验证

重启 Docker 守护进程：

```console
$ sudo systemctl restart docker
```

检查守护进程日志以查找加载渲染配置文件时的错误：

```console
$ sudo journalctl -u docker.service --since "5 minutes ago" --no-pager
```

确认重启日志不包含 `Failed to load default apparmor profile`。如果 `apparmor_parser` 拒绝渲染的配置文件，守护进程将继续运行并保留先前加载的 `docker-default` 配置文件。

确认守护进程配置为使用模板路径：

```console
$ docker info --format '{{json .SecurityOptions}}'
```

输出包含 `name=apparmor,profile=/etc/apparmor.d/containers/my-custom-docker-profile.tpl`。

## 加载和卸载配置文件

要将新配置文件加载到 AppArmor 中以与容器一起使用：

```console
$ apparmor_parser -r -W /path/to/your_profile
```

然后，使用 `--security-opt` 运行自定义配置文件：

```console
$ docker run --rm -it --security-opt apparmor=your_profile hello-world
```

要从 AppArmor 卸载配置文件：

```console
# unload the profile
$ apparmor_parser -R /path/to/profile
```

### 编写配置文件的资源

AppArmor 中的文件通配语法与其他一些通配实现有些不同。强烈建议你查看以下有关 AppArmor 配置文件语法的资源。

- [快速配置文件语言](https://gitlab.com/apparmor/apparmor/wikis/QuickProfileLanguage)
- [通配语法](https://gitlab.com/apparmor/apparmor/wikis/AppArmor_Core_Policy_Reference#AppArmor_globbing_syntax)

## Nginx 示例配置文件

在此示例中，你为 Nginx 创建一个自定义 AppArmor 配置文件。以下是自定义配置文件。

```c
#include <tunables/global>


profile docker-nginx flags=(attach_disconnected,mediate_deleted) {
  #include <abstractions/base>

  network inet tcp,
  network inet udp,
  network inet icmp,

  deny network raw,

  deny network packet,

  file,
  umount,

  deny /bin/** wl,
  deny /boot/** wl,
  deny /dev/** wl,
  deny /etc/** wl,
  deny /home/** wl,
  deny /lib/** wl,
  deny /lib64/** wl,
  deny /media/** wl,
  deny /mnt/** wl,
  deny /opt/** wl,
  deny /proc/** wl,
  deny /root/** wl,
  deny /sbin/** wl,
  deny /srv/** wl,
  deny /tmp/** wl,
  deny /sys/** wl,
  deny /usr/** wl,

  audit /** w,

  /var/run/nginx.pid w,

  /usr/sbin/nginx ix,

  deny /bin/dash mrwklx,
  deny /bin/sh mrwklx,
  deny /usr/bin/top mrwklx,


  capability chown,
  capability dac_override,
  capability setuid,
  capability setgid,
  capability net_bind_service,

  deny @{PROC}/* w,   # deny write for all files directly in /proc (not in a subdir)
  # deny write to files not in /proc/<number>/** or /proc/sys/**
  deny @{PROC}/{[^1-9],[^1-9][^0-9],[^1-9s][^0-9y][^0-9s],[^1-9][^0-9][^0-9][^0-9]*}/** w,
  deny @{PROC}/sys/[^k]** w,  # deny /proc/sys except /proc/sys/k* (effectively /proc/sys/kernel)
  deny @{PROC}/sys/kernel/{?,??,[^s][^h][^m]**} w,  # deny everything except shm* in /proc/sys/kernel/
  deny @{PROC}/sysrq-trigger rwklx,
  deny @{PROC}/mem rwklx,
  deny @{PROC}/kmem rwklx,
  deny @{PROC}/kcore rwklx,

  deny mount,

  deny /sys/[^f]*/** wklx,
  deny /sys/f[^s]*/** wklx,
  deny /sys/fs/[^c]*/** wklx,
  deny /sys/fs/c[^g]*/** wklx,
  deny /sys/fs/cg[^r]*/** wklx,
  deny /sys/firmware/** rwklx,
  deny /sys/kernel/security/** rwklx,
}
```

1. 将自定义配置文件保存到磁盘上的 `/etc/apparmor.d/containers/docker-nginx` 文件中。

   此示例中的文件路径不是必需的。在生产环境中，你可以使用另一个路径。

2. 加载配置文件。

   ```console
   $ sudo apparmor_parser -r -W /etc/apparmor.d/containers/docker-nginx
   ```

3. 使用配置文件运行容器。

   要在分离模式下运行 nginx：

   ```console
   $ docker run --security-opt "apparmor=docker-nginx" \
        -p 80:80 -d --name apparmor-nginx nginx
   ```

4. 执行进入正在运行的容器。

   ```console
   $ docker container exec -it apparmor-nginx bash
   ```

5. 尝试一些操作来测试配置文件。

   ```console
   root@6da5a2a930b9:~# ping 8.8.8.8
   ping: Lacking privilege for raw socket.

   root@6da5a2a930b9:/# top
   bash: /usr/bin/top: Permission denied

   root@6da5a2a930b9:~# touch ~/thing
   touch: cannot touch 'thing': Permission denied

   root@6da5a2a930b9:/# sh
   bash: /bin/sh: Permission denied

   root@6da5a2a930b9:/# dash
   bash: /bin/dash: Permission denied
   ```


你刚刚部署了一个使用自定义 apparmor 配置文件保护的容器。


## 调试 AppArmor

你可以使用 `dmesg` 来调试问题，使用 `aa-status` 检查已加载的配置文件。

### 使用 dmesg

以下是一些有关调试你可能面临的 AppArmor 问题的有用提示。

AppArmor 向 `dmesg` 发送相当详细的消息。通常 AppArmor 行如下所示：

```text
[ 5442.864673] audit: type=1400 audit(1453830992.845:37): apparmor="ALLOWED" operation="open" profile="/usr/bin/docker" name="/home/jessie/docker/man/man1/docker-attach.1" pid=10923 comm="docker" requested_mask="r" denied_mask="r" fsuid=1000 ouid=0
```

在上面的示例中，你可以看到 `profile=/usr/bin/docker`。这意味着用户已加载 `docker-engine`（Docker 引擎守护进程）配置文件。

再看另一条日志行：

```text
[ 3256.689120] type=1400 audit(1405454041.341:73): apparmor="DENIED" operation="ptrace" profile="docker-default" pid=17651 comm="docker" requested_mask="receive" denied_mask="receive"
```

这次配置文件是 `docker-default`，除非处于 `privileged` 模式，否则默认情况下在容器上运行。此行显示 apparmor 在容器中拒绝了 `ptrace`。这正如预期的那样。

### 使用 aa-status

如果你需要检查加载了哪些配置文件，可以使用 `aa-status`。输出如下所示：

```console
$ sudo aa-status
apparmor module is loaded.
14 profiles are loaded.
1 profiles are in enforce mode.
   docker-default
13 profiles are in complain mode.
   /usr/bin/docker
   /usr/bin/docker///bin/cat
   /usr/bin/docker///bin/ps
   /usr/bin/docker///sbin/apparmor_parser
   /usr/bin/docker///sbin/auplink
   /usr/bin/docker///sbin/blkid
   /usr/bin/docker///sbin/iptables
   /usr/bin/docker///sbin/mke2fs
   /usr/bin/docker///sbin/modprobe
   /usr/bin/docker///sbin/tune2fs
   /usr/bin/docker///sbin/xtables-multi
   /usr/bin/docker///sbin/zfs
   /usr/bin/docker///usr/bin/xz
38 processes have profiles defined.
37 processes are in enforce mode.
   docker-default (6044)
   ...
   docker-default (31899)
1 processes are in complain mode.
   /usr/bin/docker (29756)
0 processes are unconfined but have a profile defined.
```

上面的输出显示在各种容器 PID 上运行的 `docker-default` 配置文件处于 `enforce` 模式。这意味着 AppArmor 正在主动阻止和审计 `dmesg` 中 `docker-default` 配置文件范围之外的任何内容。

上面的输出还显示 `/usr/bin/docker`（Docker 引擎守护进程）配置文件在 `complain` 模式下运行。这意味着 AppArmor 仅将配置文件范围之外的活动记录到 `dmesg`。（除了在 Ubuntu Trusty 的情况下，其中强制执行了一些有趣的行为。）

## 为 Docker 的 AppArmor 代码做贡献

高级用户和软件包管理器可以在 Docker 引擎源代码库中的 [contrib/apparmor](https://github.com/moby/moby/tree/master/contrib/apparmor) 下找到 `/usr/bin/docker`（Docker 引擎守护进程）的配置文件。

容器的 `docker-default` 配置文件位于 [profiles/apparmor](https://github.com/moby/profiles/blob/main/apparmor)。
