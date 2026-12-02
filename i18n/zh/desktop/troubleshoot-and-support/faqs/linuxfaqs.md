---
title: Linux 版 Docker Desktop 常见问题
description: Linux 版 Docker Desktop 常见问题解答
---

# Linux 版 Docker Desktop 常见问题

### 为什么 Linux 版 Docker Desktop 要运行虚拟机？

Linux 版 Docker Desktop 运行虚拟机（VM）有以下原因：

1. 确保 Docker Desktop 在各平台上提供一致的体验。

   在研究过程中，用户最常提到的想要 Linux 版 Docker Desktop 的原因是确保所有主要操作系统上的 Docker Desktop 体验一致且功能对等。使用虚拟机可确保 Linux 用户的 Docker Desktop 体验与 Windows 和 macOS 用户的体验密切匹配。

2. 利用新的内核特性。

   由于 Docker 控制虚拟机内的内核和操作系统，Docker 可以立即向所有用户推出这些特性，甚至可以推送给故意停留在机器操作系统 LTS 版本上的用户。

3. 增强安全性。

   容器镜像漏洞对主机环境构成安全风险。有大量非官方镜像无法保证已验证已知漏洞。恶意用户可以将镜像推送到公共仓库，并使用不同的方法诱骗用户拉取并运行它们。虚拟机方法缓解了这种威胁，因为获得 root 权限的任何恶意软件都仅限于虚拟机环境，无法访问主机。

   为什么不运行无 root 权限的 Docker？虽然这样做表面上限制了对 root 用户的访问，使"top"中的一切看起来更安全，但它允许非特权用户在自己的用户命名空间中获得 `CAP_SYS_ADMIN` 并访问内核 API，这些内核 API 不期望被非特权用户使用，从而导致[漏洞](https://www.openwall.com/lists/oss-security/2022/01/18/7)。

4. 以最小的性能影响提供功能对等和增强安全性的好处。

   Linux 版 Docker Desktop 使用的虚拟机使用 [`VirtioFS`](https://virtio-fs.gitlab.io)，这是一个共享文件系统，允许虚拟机访问位于主机上的目录树。Docker 的内部基准测试表明，通过为虚拟机分配合适的资源，VirtioFS 可以实现接近原生的文件系统性能。

   因此，Linux 版 Docker Desktop 中虚拟机可用的默认内存已经过调整。您可以使用 Docker Desktop 的**设置** > **资源**选项卡中的**内存**滑块根据您的具体需求调整此设置。

### 如何启用文件共享？

Linux 版 Docker Desktop 使用 [VirtioFS](https://virtio-fs.gitlab.io/) 作为默认机制，以实现主机和 Docker Desktop 虚拟机之间的文件共享。同步文件共享是一种更快的、基于缓存的替代方案，适用于像 PHP/JS 项目这样的绑定挂载密集型工作负载，也可在 Linux 上使用 Pro、Team 或 Business 订阅获得。有关更多详细信息，请参阅[文件共享](/desktop/settings-and-maintenance/settings#file-sharing)。

### 如何在 Linux 版 Docker Desktop 中使用 Docker SDK？

Linux 版 Docker Desktop 使用位于 `~/.docker/desktop/docker.sock` 的每用户 socket，而不是系统范围的 `/var/run/docker.sock`。Docker CLI 通过 `desktop-linux` 上下文自动处理此问题，但直接连接到 Docker 守护进程的 Docker SDK 和其他工具也需要设置 `DOCKER_HOST` 环境变量。

如果不设置 `DOCKER_HOST`，SDK 会尝试连接到 `/var/run/docker.sock` 并失败，出现类似以下错误：

```text
Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?
```

要解决此问题，请在运行基于 SDK 的应用程序之前设置 `DOCKER_HOST` 环境变量：

```console
export DOCKER_HOST=unix://$HOME/.docker/desktop/docker.sock
```

或从 `desktop-linux` 上下文动态检索它：

```console
export DOCKER_HOST=$(docker context inspect desktop-linux --format '{{ .Endpoints.docker.Host }}')
```

要使其永久生效，请将 export 命令添加到您的 shell 配置文件（`~/.bashrc`、`~/.zshrc` 或类似文件）：

```console
echo 'export DOCKER_HOST=unix://$HOME/.docker/desktop/docker.sock' >> ~/.bashrc
```

### Docker Desktop 将 Linux 容器存储在哪里？

Docker Desktop 在 Linux 文件系统中的单个大型"磁盘镜像"文件中存储 Linux 容器和镜像。这与 Linux 上的 Docker 不同，后者通常将容器和镜像存储在主机文件系统的 `/var/lib/docker` 目录中。

#### 磁盘镜像文件在哪里？

要找到磁盘镜像文件，请从 Docker Desktop 仪表板中选择**设置**，然后从**资源**选项卡中选择**高级**。

**高级**选项卡显示磁盘镜像的位置。它还显示磁盘镜像的最大大小和磁盘镜像实际占用的空间。请注意，其他工具可能会根据最大文件大小而不是实际文件大小显示文件的空间使用情况。

##### 如果文件太大怎么办？

如果磁盘镜像文件太大，您可以：

- 将其移动到更大的驱动器
- 删除不必要的容器和镜像
- 减小文件的最大允许大小

##### 如何将文件移动到更大的驱动器？

要将磁盘镜像文件移动到不同位置：

1. 从**资源**选项卡中选择**设置**，然后选择**高级**。

2. 在**磁盘镜像位置**部分，选择**浏览**并为磁盘镜像选择新位置。

3. 选择**应用**以使更改生效。

不要使用文件管理器直接移动文件，因为这可能导致 Docker Desktop 无法跟踪该文件。

##### 如何删除不必要的容器和镜像？

检查您是否有任何不必要的容器和镜像。您可以通过运行以下命令查看详细的空间使用信息：

```console
$ docker system df -v
```

或者，要列出镜像，请运行：

```console
$ docker image ls
```

要列出容器，请运行：

```console
$ docker container ls -a
```

如果有许多冗余对象，请运行以下命令：

```console
$ docker system prune
```

此命令会删除所有已停止的容器、未使用的网络、悬空镜像和构建缓存。

根据磁盘镜像文件的格式，在主机上回收空间可能需要几分钟：

- 如果文件名为 `Docker.raw`：应该在几秒钟内回收主机上的空间。
- 如果文件名为 `Docker.qcow2`：空间将在几分钟后由后台进程释放。

只有在删除镜像时才会释放空间。在运行的容器内删除文件时不会自动释放空间。要在任何时候触发空间回收，请运行以下命令：

```console
$ docker run --privileged --pid=host docker/desktop-reclaim-space
```

请注意，许多工具报告的是最大文件大小，而不是实际文件大小。要从终端查询主机上文件的实际大小，请运行：

```console
$ cd ~/.docker/desktop/vms/0/data
$ ls -klsh Docker.raw
2333548 -rw-r--r--@ 1 username  username    64G Dec 13 17:42 Docker.raw
```

在此示例中，磁盘的实际大小为 `2333548` KB，而磁盘的最大大小为 `64` GB。

##### 如何减小文件的最大大小？

要减小磁盘镜像文件的最大大小：

1. 从 Docker Desktop 仪表板中选择**设置**，然后从**资源**选项卡中选择**高级**。

2. **磁盘镜像大小**部分包含一个滑块，允许您更改磁盘镜像的最大大小。调整滑块以设置较低的限制。

3. 选择**应用**。

当您减小最大大小时，当前磁盘镜像文件将被删除，因此所有容器和镜像都会丢失。
