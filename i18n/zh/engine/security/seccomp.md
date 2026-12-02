---
title: Docker 的 Seccomp 安全配置文件
description: 在 Docker 中启用 seccomp
---

# Docker 的 Seccomp 安全配置文件

安全计算模式（`seccomp`）是 Linux 内核的一项功能。您可以使用它来限制容器内可用的操作。`seccomp()` 系统调用作用于调用进程的 seccomp 状态。您可以使用此功能来限制应用程序的访问权限。

此功能仅在 Docker 使用 `seccomp` 构建且内核配置启用了 `CONFIG_SECCOMP` 时可用。要检查您的内核是否支持 `seccomp`：

```console
$ grep CONFIG_SECCOMP= /boot/config-$(uname -r)
CONFIG_SECCOMP=y
```

## 为容器传递配置文件

[默认的 `seccomp` 配置文件](https://github.com/moby/profiles/blob/main/seccomp/default.json)为使用 seccomp 运行容器提供了合理的默认设置，在 300 多个系统调用中禁用了大约 44 个。它在提供广泛应用程序兼容性的同时，具有适度的保护性。

实际上，该配置文件是一个允许列表，默认情况下拒绝访问系统调用，然后允许特定的系统调用。该配置文件通过定义 `SCMP_ACT_ERRNO` 的 `defaultAction` 来工作，并仅针对特定系统调用覆盖该操作。`SCMP_ACT_ERRNO` 的效果是导致 `Permission Denied` 错误。接下来，配置文件定义了一个完全允许的特定系统调用列表，因为它们的 `action` 被覆盖为 `SCMP_ACT_ALLOW`。最后，一些特定规则用于个别系统调用，如 `personality` 等，以允许这些系统调用的变体使用特定参数。

`seccomp` 对于以最小权限运行 Docker 容器至关重要。不建议更改默认的 `seccomp` 配置文件。

当您运行容器时，它将使用默认配置文件，除非您使用 `--security-opt` 选项覆盖它。例如，以下命令明确指定了一个策略：

```console
$ docker run --rm \
             -it \
             --security-opt seccomp=/path/to/seccomp/profile.json \
             hello-world
```

Docker CLI 从您调用 `docker` 的工作目录解析相对配置文件路径。CLI 读取配置文件并将其内容发送到守护进程，因此当客户端和守护进程在不同主机上运行时，配置文件必须在客户端主机上可用。

### 默认配置文件阻止的重要系统调用

Docker 的默认 seccomp 配置文件是一个允许列表，指定了允许的调用。下表列出了被有效阻止的重要（但不是全部）系统调用，因为它们不在允许列表中。该表包含了每个系统调用被阻止而不是被列入白名单的原因。

| 系统调用             | 描述                                                                                                                                                                                                                                    |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `acct`              | 记账系统调用，可能允许容器禁用自己的资源限制或进程记账。也受 `CAP_SYS_PACCT` 控制。                                                                                                          |
| `add_key`           | 防止容器使用未命名空间的内核密钥环。                                                                                                                                                                     |
| `bpf`               | 拒绝将可能持久化的 BPF 程序加载到内核中，已受 `CAP_SYS_ADMIN` 控制。                                                                                                                                |
| `clock_adjtime`     | 时间/日期未命名空间化。也受 `CAP_SYS_TIME` 控制。                                                                                                                                                                                     |
| `clock_settime`     | 时间/日期未命名空间化。也受 `CAP_SYS_TIME` 控制。                                                                                                                                                                                     |
| `clone`             | 拒绝克隆新的命名空间。除 `CLONE_NEWUSER` 外，CLONE\_\* 标志也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                        |
| `create_module`     | 拒绝对内核模块的操作和函数。已过时。也受 `CAP_SYS_MODULE` 控制。                                                                                                                                                   |
| `delete_module`     | 拒绝对内核模块的操作和函数。也受 `CAP_SYS_MODULE` 控制。                                                                                                                                             |
| `finit_module`      | 拒绝对内核模块的操作和函数。也受 `CAP_SYS_MODULE` 控制。                                                                                                                                             |
| `get_kernel_syms`   | 拒绝检索导出的内核和模块符号。已过时。                                                                                                                                                                                |
| `get_mempolicy`     | 修改内核内存和 NUMA 设置的系统调用。已受 `CAP_SYS_NICE` 控制。                                                                                                                                                        |
| `init_module`       | 拒绝对内核模块的操作和函数。也受 `CAP_SYS_MODULE` 控制。                                                                                                                                             |
| `ioperm`            | 防止容器修改内核 I/O 权限级别。已受 `CAP_SYS_RAWIO` 控制。                                                                                                                               |
| `iopl`              | 防止容器修改内核 I/O 权限级别。已受 `CAP_SYS_RAWIO` 控制。                                                                                                                               |
| `io_uring_enter`    | 由于存在可被利用来突破容器的安全漏洞而被阻止。参见 [moby/moby#46762](https://github.com/moby/moby/pull/46762)。                                                                                      |
| `io_uring_register` | 由于存在可被利用来突破容器的安全漏洞而被阻止。参见 [moby/moby#46762](https://github.com/moby/moby/pull/46762)。                                                                                      |
| `io_uring_setup`    | 由于存在可被利用来突破容器的安全漏洞而被阻止。参见 [moby/moby#46762](https://github.com/moby/moby/pull/46762)。                                                                                      |
| `kcmp`              | 限制进程检查能力，已通过删除 `CAP_SYS_PTRACE` 阻止。                                                                                                                                        |
| `kexec_file_load`   | `kexec_load` 的姊妹系统调用，功能相同，参数略有不同。也受 `CAP_SYS_BOOT` 控制。                                                                                                                           |
| `kexec_load`        | 拒绝加载新内核以供后续执行。也受 `CAP_SYS_BOOT` 控制。                                                                                                                                                                   |
| `keyctl`            | 防止容器使用未命名空间的内核密钥环。                                                                                                                                                                     |
| `lookup_dcookie`    | 跟踪/分析系统调用，可能泄露主机上的大量信息。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                   |
| `mbind`             | 修改内核内存和 NUMA 设置的系统调用。已受 `CAP_SYS_NICE` 控制。                                                                                                                                                        |
| `mount`             | 拒绝挂载，已受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                                               |
| `move_pages`        | 修改内核内存和 NUMA 设置的系统调用。                                                                                                                                                                                         |
| `nfsservctl`        | 拒绝与内核 NFS 守护进程交互。自 Linux 3.1 以来已过时。                                                                                                                                                                         |
| `open_by_handle_at` | 导致旧容器逃逸的原因。也受 `CAP_DAC_READ_SEARCH` 控制。                                                                                                                                                                       |
| `perf_event_open`   | 跟踪/分析系统调用，可能泄露主机上的大量信息。                                                                                                                                                                  |
| `personality`       | 防止容器启用 BSD 仿真。本身并不危险，但测试不充分，存在许多潜在的内核漏洞。                                                                                                     |
| `pivot_root`        | 拒绝 `pivot_root`，应该是特权操作。                                                                                                                                                                             |
| `process_vm_readv`  | 限制进程检查能力，已通过删除 `CAP_SYS_PTRACE` 阻止。                                                                                                                                        |
| `process_vm_writev` | 限制进程检查能力，已通过删除 `CAP_SYS_PTRACE` 阻止。                                                                                                                                        |
| `ptrace`            | 跟踪/分析系统调用。在 Linux 内核版本 4.8 之前被阻止，以避免 seccomp 绕过。跟踪/分析任意进程已经通过删除 `CAP_SYS_PTRACE` 阻止，因为它可能泄露主机上的大量信息。 |
| `query_module`      | 拒绝对内核模块的操作和函数。已过时。                                                                                                                                                                                   |
| `quotactl`          | 配额系统调用，可能允许容器禁用自己的资源限制或进程记账。也受 `CAP_SYS_ADMIN` 控制。                                                                                                               |
| `reboot`            | 不允许容器重启主机。也受 `CAP_SYS_BOOT` 控制。                                                                                                                                                                            |
| `request_key`       | 防止容器使用未命名空间的内核密钥环。                                                                                                                                                                     |
| `set_mempolicy`     | 修改内核内存和 NUMA 设置的系统调用。已受 `CAP_SYS_NICE` 控制。                                                                                                                                                        |
| `setns`             | 拒绝将线程与命名空间关联。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                     |
| `settimeofday`      | 时间/日期未命名空间化。也受 `CAP_SYS_TIME` 控制。                                                                                                                                                                                     |
| `stime`             | 时间/日期未命名空间化。也受 `CAP_SYS_TIME` 控制。                                                                                                                                                                                     |
| `socket`            | 对于 `AF_ALG` 被阻止，以防止通过内核加密 API 进行容器内权限提升（[CVE-2026-31431](https://nvd.nist.gov/vuln/detail/CVE-2026-31431)）。也对 `AF_VSOCK` 被阻止。Seccomp 参数过滤不涵盖 `socketcall(2)`。默认的 AppArmor 配置文件和 SELinux 策略模块通过 `socket(2)` 和 `socketcall(2)` 拒绝两种地址族。参见 [moby/moby#52494](https://github.com/moby/moby/pull/52494) 和 [moby/moby#53551](https://github.com/moby/moby/pull/53551)。 |
| `swapon`            | 拒绝启动/停止与文件/设备的交换。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                        |
| `swapoff`           | 拒绝启动/停止与文件/设备的交换。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                        |
| `sysfs`             | 过时的系统调用。                                                                                                                                                                                                              |
| `_sysctl`           | 过时，已被 /proc/sys 替代。                                                                                                                                                                                                               |
| `umount`            | 应该是特权操作。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                               |
| `umount2`           | 应该是特权操作。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                               |
| `unshare`           | 拒绝为进程克隆新的命名空间。也受 `CAP_SYS_ADMIN` 控制，但 `unshare --user` 除外。                                                                                                                              |
| `uselib`            | 与共享库相关的较旧系统调用，长期未使用。                                                                                                                                                                             |
| `userfaultfd`       | 用户空间页面错误处理，主要用于进程迁移。                                                                                                                                                                           |
| `ustat`             | 过时的系统调用。                                                                                                                                                                                                              |
| `vm86`              | 内核 x86 实模式虚拟机。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                        |
| `vm86old`           | 内核 x86 实模式虚拟机。也受 `CAP_SYS_ADMIN` 控制。                                                                                                                                                                        |

> [!IMPORTANT]
>
> 阻止 `AF_VSOCK` 的 SELinux 规则需要 SELinux 用户空间 3.6 或更高版本、`container-selinux` 策略以及为 Docker 守护进程启用 SELinux。RHEL 8 附带了较旧的 SELinux 用户空间，因此其标准软件包无法应用此规则。在受影响的主机上，请使用 AppArmor 或拒绝 `socketcall` 的自定义 seccomp 配置文件。拒绝 `socketcall` 可能会破坏使用它的 32 位程序的网络连接。

## 在没有默认 seccomp 配置文件的情况下运行

您可以传递 `unconfined` 来运行没有默认 seccomp 配置文件的容器。

```console
$ docker run --rm -it --security-opt seccomp=unconfined debian:latest \
    unshare --map-root-user --user sh -c whoami
```
