---
title: 性能检查
description: 在您自己的机器上运行 Docker 发布的性能数据背后的命令,并比较引擎或设置。
---

# 性能检查

Docker 发布的性能结果中的每个数字都来自您可以自己运行的命令。大多数数字是命令的持续时间。有两个是测试工具报告的速率。这些页面向您展示如何运行每个命令并从终端读取相同的数字。

每个检查都使用固定到确切版本的公共仓库或公共镜像,因此您计时的工作与发布的数字相同。每个页面都是自包含的。选择您想要验证的数字并遵循该页面。

## 检查

| 检查 | 结果 |
| ----- | ------ |
| [共享仓库中的第一个 `git status`](/desktop/features/vmm/performance-checks/git-status) | 毫秒,在容器中测量 |
| [共享仓库中的第一次文本搜索](/desktop/features/vmm/performance-checks/code-search) | 毫秒,在容器中测量 |
| [共享文件夹中的 `git worktree add`](/desktop/features/vmm/performance-checks/git-worktree) | 毫秒,在容器中测量 |
| [包含大型 `COPY` 的镜像构建](/desktop/features/vmm/performance-checks/build-copy-source) | 构建时间 |
| [包含 20 个步骤的镜像构建](/desktop/features/vmm/performance-checks/build-steps) | 每步毫秒数 |
| [镜像构建中的 Rust 编译](/desktop/features/vmm/performance-checks/build-rust) | 构建时间 |
| [多服务 Compose 启动](/desktop/features/vmm/performance-checks/compose-startup) | 请求成功前的时间 |
| [Kubernetes 安装](/desktop/features/vmm/performance-checks/kubernetes-startup) | 检出成功前的时间 |
| [共享文件夹中的小文件](/desktop/features/vmm/performance-checks/small-files) | 四个容器的时间 |
| [共享文件夹中的随机读写](/desktop/features/vmm/performance-checks/random-io-shared) | 每秒操作数 |
| [共享文件夹中大文件的随机读取](/desktop/features/vmm/performance-checks/random-read-shared) | 25,000 次读取的时间 |
| [容器中大文件的随机读取](/desktop/features/vmm/performance-checks/random-read-container) | 25,000 次读取的时间 |
| [容器中大文件的随机写入](/desktop/features/vmm/performance-checks/random-write-container) | 25,000 次写入的时间 |
| [容器存储上的随机读写](/desktop/features/vmm/performance-checks/random-io-container) | 每秒操作数 |

## 前提条件

所有检查都需要:

- 您想要使用 `docker` 命令测量的引擎。
- `bash` 或 `zsh`。计时依赖于 shell 的 `time` 关键字。在 Windows 上,使用 Git Bash 或在 WSL 中运行所有内容。不要在一组运行中混合使用这两个环境。
- Git v2.20 或更高版本。
- 2-15 GB 的可用磁盘空间,具体取决于检查。
- 每次检查 10-60 分钟,主要用于首次下载镜像和源代码。

两个检查需要更多:

- [Compose 启动](/desktop/features/vmm/performance-checks/compose-startup)需要 Docker Compose 2.24.4 或更高版本和 `curl`。它还需要大约 12 GB 的镜像空间。
- [Kubernetes 安装](/desktop/features/vmm/performance-checks/kubernetes-startup)需要来自您正在测量的引擎的单节点本地集群,例如 Docker Desktop 的 Kubernetes,并使用 `kubectl` 指向它。它还需要 `helm`、`curl` 和 `jq`。

在引擎可以共享的文件夹中工作。在 Docker Desktop 上,这是您主目录中列在 **Settings** > **Resources** > **File sharing** 中的路径。在 Mac 上,`/tmp` 通常不共享。说明使用 `~/perfcheck`,每个检查一个子文件夹。

为了获得可靠的结果:

- 关闭构建、IDE 索引、备份和防病毒扫描。
- 将笔记本电脑连接到电源。
- 一次运行一个检查。

### 记录您的环境

持续时间只有在与产生它的机器和设置一起才有意义。在开始之前保存这些命令的输出:

```console
$ docker version
$ docker info
$ uname -a
```

在 Docker Desktop 上,还要记录这些设置:

- 虚拟机的 CPU 和内存限制
- 虚拟化后端,例如 Apple Virtualization、Docker VMM、WSL 2 或 Hyper-V
- 文件共享实现,例如 VirtioFS、gRPC-FUSE 或 osxfs
- containerd 镜像存储是否已启用
- Rosetta 或其他模拟是否已启用

这些中的任何一个都可以使结果改变两倍以上。

## 如何计时

检查使用两种方法之一,每个页面都说明使用哪种方法。

### 在您的机器上

shell 的 `time` 关键字测量命令:

```console
$ time docker build ...
real    0m22.964s
user    0m1.760s
sys     0m0.929s
```

要记录的值是经过的时间。在 bash 中,是 `real`。在 zsh 中,相同的命令打印一行以 `22.964 total` 结尾,经过的时间是 `total` 之前的数字。

### 在容器内部

在运行的容器中计时命令的检查在同一容器内在命令之前和之后读取时钟:

```console
$ docker exec some-container sh -c '
  start=$(date +%s%3N)
  ...the command...
  end=$(date +%s%3N)
  printf "ms=%s\n" "$((end - start))"
'
```

这使容器启动和 `docker exec` 开销不在持续时间之外。Alpine 的内置 `date` 无法打印秒的小数部分,因此这些检查在计时开始之前安装 GNU coreutils。

### 速率

两个检查报告速率而不是持续时间。`stress-ng` 运行 5 秒并报告每秒操作数。越高越好。

## 重复检查

如果结果让您感到惊讶,请运行检查两到三次并比较中间结果。会话的第一次运行通常是最慢的。

要重复检查:

- 从源或文件夹的全新副本开始。这些检查测量第一次做某事。在相同文件上重新运行测量热缓存。每个页面列出要删除的内容。
- 在运行之间清空引擎的文件缓存:

  ```console
  $ docker run --rm --privileged alpine:3.24 sh -c 'sync && echo 3 > /proc/sys/vm/drop_caches'
  ```

  这会清空引擎虚拟机中的缓存,工作发生的地方,而不是您的计算机。如果您的引擎拒绝 `--privileged`,请跳过此步骤。

## 解释结果

您的持续时间与发布的持续时间不同,因为它们取决于您的硬件、引擎和设置。在一台机器上测量两个引擎或两个设置,差异应该与发布的差异相匹配。

- 将低于约 20% 的差异视为噪音。内部测试显示,随着守护进程和文件缓存稳定下来,一次检查在 20 分钟内从 235 毫秒漂移到 180 毫秒。
- 如果您的持续时间的标准偏差超过其平均值的约 15%,则机器上的某些东西正在干扰。丢弃这些运行。
