---
title: 镜像挂载
description: 使用镜像挂载
---

# 镜像挂载

[卷](/engine/storage/volumes)、[绑定挂载](/engine/storage/bind-mounts) 和 [tmpfs 挂载](/engine/storage/tmpfs)
都为容器提供了读写数据的位置。镜像挂载则有所不同：它不是挂载目录或内存支持的文件系统，而是将另一个镜像的内容挂载到容器中。

当你使用镜像挂载时，第二个镜像的文件系统会被挂载到容器中你选择的路径。容器可以在自己的文件系统中读取该镜像的文件，而这些文件不属于容器自己的镜像。当你想将一个镜像中的工具或资源引入运行不同镜像的容器时，这非常有用。

镜像挂载是只读的。挂载的镜像永远不会被修改，容器也无法写入挂载点。

> [!NOTE]
> 镜像挂载需要 [containerd 镜像存储](/engine/storage/containerd)。

## 何时使用镜像挂载

镜像挂载适用于以下类型的用例：

- 调试不包含 shell 或常用工具的最小化或加固镜像。你可以将一个工具丰富的镜像（如 `busybox`）挂载到正在运行的容器的命名空间中，并运行这些工具而无需修改原始镜像。有关实际示例，请参阅
  [使用 Docker 加固镜像进行调试](/dhi/how-to/troubleshoot)。

- 共享以镜像形式分发并由运行不同镜像的容器使用的只读资源，如数据集、模型或静态内容。

- 通过将可选工具打包到单独的镜像中，并仅在需要时挂载它们，从而保持应用程序镜像的小巧。

## 在现有数据上挂载

如果你将镜像挂载到容器中存在文件或目录的目录中，预先存在的文件将被挂载遮挡。这类似于在 Linux 主机上将文件保存到 `/mnt`，然后将 USB 驱动器挂载到 `/mnt`。`/mnt` 的内容将被 USB 驱动器的内容遮挡，直到 USB 驱动器被卸载。

对于容器，没有简单的方法可以移除挂载以再次显示被遮挡的文件。你最好的选择是在没有挂载的情况下重新创建容器。

## 注意事项和约束

- 镜像挂载始终是只读的。容器无法修改挂载的镜像，并且更改不会在任何地方持久化。

- 源镜像必须已经存在于守护进程的镜像存储中。当你创建挂载时，Docker 不会自动拉取源镜像。如果镜像不存在，命令将失败：

  ```console
  $ docker run --mount type=image,source=busybox:musl,destination=/dbg alpine
  docker: Error response from daemon: No such image: busybox:musl
  ```

  首先使用 `docker pull` 拉取镜像，然后创建挂载。

- 镜像挂载需要 [containerd 镜像存储](/engine/storage/containerd)。当守护进程使用经典存储驱动程序时，它们不可用。

- 你只能使用 `--mount` 标志创建镜像挂载。没有等效的 `--volume` (`-v`) 选项。

- 从挂载的镜像运行可执行文件需要容器中有兼容的运行时。动态链接的二进制文件只有在容器提供匹配的动态链接器和共享库时才能运行。例如，基于 glibc 的二进制文件在基于 musl 的镜像（如 Alpine）中会失败。静态链接的二进制文件或仅从镜像挂载数据可以避免此约束。

## 语法

要使用 `docker run` 命令挂载镜像，请使用带有 `type=image` 的 `--mount` 标志。

```console
$ docker run --mount type=image,src=<image-reference>,dst=<container-path>
```

`--mount` 标志由多个键值对组成，用逗号分隔，每个键值对由一个 `<key>=<value>` 元组组成。键的顺序不重要。

```console
$ docker run --mount type=image,src=<image-reference>,dst=<container-path>[,<key>=<value>...]
```

### --mount 的选项

`--mount type=image` 的有效选项包括：

| 选项                           | 描述                                                                                                                       |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| `source`, `src`                | 要挂载的镜像的引用，例如 `busybox` 或 `busybox:musl`。镜像必须在本地存在。                                                 |
| `destination`, `dst`, `target` | 镜像在容器中挂载的路径。必须是绝对路径。                                                                                   |
| `image-subpath`                | 源镜像内部要挂载的路径，而不是镜像根目录。请参阅[挂载镜像的子路径](#mount-a-subpath-of-an-image)。                        |

```console [Example]
$ docker run --mount type=image,src=busybox,dst=/dbg,image-subpath=bin
```

## 在容器中使用镜像挂载

以下示例运行一个 Alpine 容器，并在 `/dbg` 处挂载 `busybox:musl` 镜像。首先拉取源镜像，因为 Docker 在创建挂载时不会为你拉取它。此示例使用基于 musl 的 BusyBox 镜像，以便其二进制文件与基于 musl 的 Alpine 容器兼容。

```console
$ docker pull busybox:musl
$ docker run -d \
  -it \
  --name imgtest \
  --mount type=image,source=busybox:musl,destination=/dbg \
  alpine:latest
```

容器现在可以在运行 Alpine 镜像的同时从 `/dbg` 读取 BusyBox 工具：

```console
$ docker exec imgtest /dbg/bin/echo "hello from busybox"
hello from busybox
```

通过查看 `docker inspect` 输出的 `Mounts` 部分，验证该挂载是 `image` 挂载：

```console
$ docker inspect imgtest --format '{{ json .Mounts }}'
[{"Type":"image","Name":"busybox:musl","Source":"/var/lib/docker/rootfs/overlayfs/...","Destination":"/dbg","Mode":"","RW":false,"Propagation":"rprivate"}]
```

这表明该挂载是 `image` 挂载，其源是 `busybox:musl` 镜像，并且它是只读的（`"RW":false`）。

停止并删除容器：

```console
$ docker container rm -fv imgtest
```

## 挂载镜像的子路径

使用 `image-subpath` 选项挂载源镜像的特定目录，而不是其根目录。例如，要仅将 `busybox` 镜像的 `bin` 目录挂载到 `/tools`：

```console
$ docker run -d \
  -it \
  --name imgtest \
  --mount type=image,source=busybox,destination=/tools,image-subpath=bin \
  alpine:latest
```

容器会在 `/tools` 处看到镜像 `bin` 目录的内容。

## 在 Docker Compose 中使用镜像挂载

一个带有镜像挂载的单一 Docker Compose 服务如下所示：

```yaml
services:
  app:
    image: alpine:latest
    volumes:
      - type: image
        source: busybox
        target: /dbg
```

要挂载镜像的子路径，请在 `image` 下使用 `subpath` 选项：

```yaml
services:
  app:
    image: alpine:latest
    volumes:
      - type: image
        source: busybox
        target: /tools
        image:
          subpath: bin
```

`image.subpath` 选项在 Docker Compose 版本 2.35.0 及更高版本中可用。有关在 Compose 中使用 `image` 类型挂载的更多信息，请参阅
[Compose 卷属性参考](/reference/compose-file/container-spec#volumes)。

## 下一步

- 了解[卷](/engine/storage/volumes)。
- 了解[绑定挂载](/engine/storage/bind-mounts)。
- 了解 [tmpfs 挂载](/engine/storage/tmpfs)。
- 了解[存储驱动程序](/engine/storage/drivers/)。
