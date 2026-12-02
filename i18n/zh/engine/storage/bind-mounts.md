---
title: 绑定挂载
description: 使用绑定挂载
---

# 绑定挂载

当您使用绑定挂载时，主机上的文件或目录会从主机挂载到容器中。相比之下，当您使用卷时，会在主机上的 Docker 存储目录中创建一个新目录。Docker 创建并维护这个存储位置，但容器使用标准文件系统操作直接访问它。

## 何时使用绑定挂载

绑定挂载适用于以下类型的用例：

- 在 Docker 主机上的开发环境和容器之间共享源代码或构建产物。

- 当您想在容器中创建或生成文件并将文件持久化到主机的文件系统上时。

- 将配置文件从主机共享到容器。这就是 Docker 默认向容器提供 DNS 解析的方式，通过将主机的 `/etc/resolv.conf` 挂载到每个容器中。

绑定挂载也可用于构建：您可以将主机的源代码绑定挂载到构建容器中，以测试、检查或编译项目。

## 在现有数据上进行绑定挂载

如果您将文件或目录绑定挂载到容器中存在文件或目录的目录中，则预先存在的文件将被挂载遮蔽。这类似于如果您在 Linux 主机上将文件保存到 `/mnt` 中，然后将 USB 驱动器挂载到 `/mnt` 中。在 USB 驱动器卸载之前，`/mnt` 的内容将被 USB 驱动器的内容遮蔽。

对于容器，没有直接的方法来删除挂载以再次显示被遮蔽的文件。最好的选择是重新创建容器而不使用挂载。

## 注意事项和限制

- 绑定挂载默认对主机上的文件具有写访问权限。

  使用绑定挂载的一个副作用是您可以通过在容器中运行的进程更改主机文件系统，包括创建、修改或删除重要的系统文件或目录。这种能力可能会产生安全影响。例如，它可能会影响主机系统上的非 Docker 进程。

  您可以使用 `readonly` 或 `ro` 选项来防止容器写入挂载。

- 绑定挂载是在 Docker 守护进程主机上创建的，而不是在客户端上。

  如果您使用的是远程 Docker 守护进程，则无法创建绑定挂载来访问容器中客户端计算机上的文件。

  对于 Docker Desktop，守护进程在 Linux VM 内运行，而不是直接在本机主机上运行。Docker Desktop 具有内置机制，可以透明地处理绑定挂载，允许您与在虚拟机中运行的容器共享本机主机文件系统路径。

- 具有绑定挂载的容器与主机紧密耦合。

  绑定挂载依赖于主机的文件系统具有可用的特定目录结构。这种依赖性意味着，如果在没有相同目录结构的不同主机上运行，具有绑定挂载的容器可能会失败。

## 语法

要创建绑定挂载，您可以使用 `--mount` 或 `--volume` 标志。

```console
$ docker run --mount type=bind,src=<host-path>,dst=<container-path>
$ docker run --volume <host-path>:<container-path>
```

通常，首选 `--mount`。主要区别在于 `--mount` 标志更明确，并支持所有可用选项。

如果使用 `--volume` 绑定挂载 Docker 主机上尚不存在的文件或目录，Docker 会自动在主机上为您创建该目录。它始终作为目录创建。如果 Docker 守护进程没有创建源目录的权限，请在启动容器之前创建它。

默认情况下，如果主机上不存在指定的挂载路径，`--mount` 不会自动创建目录。相反，它会产生错误：

```console
$ docker run --mount type=bind,src=/dev/noexist,dst=/mnt/foo alpine
docker: Error response from daemon: invalid mount config for type "bind": bind source path does not exist: /dev/noexist.
```

您可以使用 `bind-create-src` 选项在主机上不存在源目录时自动创建它：

```console
$ docker run --mount type=bind,src=/home/user/mydir,dst=/mnt/foo,bind-create-src alpine
```

### --mount 的选项

`--mount` 标志由多个键值对组成，用逗号分隔，每个键值对由一个 `<key>=<value>` 元组组成。键的顺序不重要。

```console
$ docker run --mount type=bind,src=<host-path>,dst=<container-path>[,<key>=<value>...]
```

`--mount type=bind` 的有效选项包括：

| 选项                           | 描述                                                                                   |
| ------------------------------ | -------------------------------------------------------------------------------------- |
| `source`, `src`                | 主机上的文件或目录的位置。这可以是绝对路径或相对路径。                                 |
| `destination`, `dst`, `target` | 文件或目录在容器中挂载的路径。必须是绝对路径。                                         |
| `readonly`, `ro`               | 如果存在，会导致绑定挂载[以只读方式挂载到容器中](#use-a-read-only-bind-mount)。       |
| `bind-propagation`             | 如果存在，更改[绑定传播](#configure-bind-propagation)。                                |
| `bind-create-src`              | 如果源目录不存在，在主机上自动创建。默认情况下，如果守护进程上不存在源路径，`--mount` 会产生错误。 |

```console [Example]
$ docker run --mount type=bind,src=.,dst=/project,ro,bind-propagation=rshared
```

### --volume 的选项

`--volume` 或 `-v` 标志由三个字段组成，用冒号字符（`:`）分隔。字段必须按正确的顺序排列。

```console
$ docker run -v <host-path>:<container-path>[:opts]
```

第一个字段是主机上要绑定挂载到容器中的路径。第二个字段是文件或目录在容器中挂载的路径。

第三个字段是可选的，是一个逗号分隔的选项列表。使用绑定挂载的 `--volume` 的有效选项包括：

| 选项                 | 描述                                                                                                |
| -------------------- | --------------------------------------------------------------------------------------------------- |
| `readonly`, `ro`     | 如果存在，会导致绑定挂载[以只读方式挂载到容器中](#use-a-read-only-bind-mount)。                    |
| `z`, `Z`             | 配置 SELinux 标签。请参见[配置 SELinux 标签](#configure-the-selinux-label)                         |
| `rprivate`（默认）   | 将此挂载的绑定传播设置为 `rprivate`。请参见[配置绑定传播](#configure-bind-propagation)。            |
| `private`            | 将此挂载的绑定传播设置为 `private`。请参见[配置绑定传播](#configure-bind-propagation)。             |
| `rshared`            | 将此挂载的绑定传播设置为 `rshared`。请参见[配置绑定传播](#configure-bind-propagation)。             |
| `shared`             | 将此挂载的绑定传播设置为 `shared`。请参见[配置绑定传播](#configure-bind-propagation)。              |
| `rslave`             | 将此挂载的绑定传播设置为 `rslave`。请参见[配置绑定传播](#configure-bind-propagation)。              |
| `slave`              | 将此挂载的绑定传播设置为 `slave`。请参见[配置绑定传播](#configure-bind-propagation)。               |

```console [Example]
$ docker run -v .:/project:ro,rshared
```

## 使用绑定挂载启动容器

考虑这样一种情况：您有一个 `source` 目录，当您构建源代码时，产物被保存到另一个目录 `source/target/`。您希望产物在容器的 `/app/` 中可用，并且希望容器在您在开发主机上构建源代码时每次都能访问新的构建。使用以下命令将 `target/` 目录绑定挂载到容器的 `/app/` 中。在 `source` 目录中运行该命令。`$(pwd)` 子命令在 Linux 或 macOS 主机上扩展为当前工作目录。
如果您在 Windows 上，另请参见[Windows 上的路径转换](/desktop/troubleshoot-and-support/troubleshoot/topics)。

以下 `--mount` 和 `-v` 示例产生相同的结果。除非您在运行第一个命令后删除 `devtest` 容器，否则无法同时运行它们。

<Tabs :tabs="[{label:'`--mount`',value:'`--mount`'},{label:'`-v`',value:'`-v`'}]">

<TabItem value="`--mount`">

```console
$ docker run -d \
  -it \
  --name devtest \
  --mount type=bind,source="$(pwd)"/target,target=/app \
  nginx:latest
```

</TabItem>

<TabItem value="`-v`">

```console
$ docker run -d \
  -it \
  --name devtest \
  -v "$(pwd)"/target:/app \
  nginx:latest
```

</TabItem>

</Tabs>

使用 `docker inspect devtest` 验证绑定挂载是否正确创建。查找 `Mounts` 部分：

```json
"Mounts": [
    {
        "Type": "bind",
        "Source": "/tmp/source/target",
        "Destination": "/app",
        "Mode": "",
        "RW": true,
        "Propagation": "rprivate"
    }
],
```

这表明挂载是 `bind` 挂载，它显示了正确的源和目标，它显示挂载是读写的，并且传播设置为 `rprivate`。

停止并删除容器：

```console
$ docker container rm -fv devtest
```

### 挂载到容器上的非空目录

如果您将目录绑定挂载到容器上的非空目录中，该目录的现有内容将被绑定挂载遮蔽。这可能是有益的，例如当您想测试应用程序的新版本而不构建新镜像时。但是，这也可能令人惊讶，这种行为与[卷](/engine/storage/volumes)的行为不同。

这个示例被设计得很极端，但它用主机上的 `/tmp/` 目录替换了容器的 `/usr/` 目录的内容。在大多数情况下，这将导致容器无法正常工作。

`--mount` 和 `-v` 示例具有相同的最终结果。

<Tabs :tabs="[{label:'`--mount`',value:'`--mount`'},{label:'`-v`',value:'`-v`'}]">

<TabItem value="`--mount`">

```console
$ docker run -d \
  -it \
  --name broken-container \
  --mount type=bind,source=/tmp,target=/usr \
  nginx:latest

docker: Error response from daemon: oci runtime error: container_linux.go:262:
starting container process caused "exec: \"nginx\": executable file not found in $PATH".
```

</TabItem>

<TabItem value="`-v`">

```console
$ docker run -d \
  -it \
  --name broken-container \
  -v /tmp:/usr \
  nginx:latest

docker: Error response from daemon: oci runtime error: container_linux.go:262:
starting container process caused "exec: \"nginx\": executable file not found in $PATH".
```

</TabItem>

</Tabs>

容器已创建但未启动。删除它：

```console
$ docker container rm broken-container
```

## 使用只读绑定挂载

对于某些开发应用程序，容器需要写入绑定挂载，以便将更改传播回 Docker 主机。在其他时候，容器只需要读访问权限。

此示例修改了前一个示例，但通过在容器内的挂载点之后向选项列表（默认为空）添加 `ro` 来将目录挂载为只读绑定挂载。当存在多个选项时，用逗号分隔它们。

`--mount` 和 `-v` 示例具有相同的结果。

<Tabs :tabs="[{label:'`--mount`',value:'`--mount`'},{label:'`-v`',value:'`-v`'}]">

<TabItem value="`--mount`">

```console
$ docker run -d \
  -it \
  --name devtest \
  --mount type=bind,source="$(pwd)"/target,target=/app,readonly \
  nginx:latest
```

</TabItem>

<TabItem value="`-v`">

```console
$ docker run -d \
  -it \
  --name devtest \
  -v "$(pwd)"/target:/app:ro \
  nginx:latest
```

</TabItem>

</Tabs>

使用 `docker inspect devtest` 验证绑定挂载是否正确创建。查找 `Mounts` 部分：

```json
"Mounts": [
    {
        "Type": "bind",
        "Source": "/tmp/source/target",
        "Destination": "/app",
        "Mode": "ro",
        "RW": false,
        "Propagation": "rprivate"
    }
],
```

停止并删除容器：

```console
$ docker container rm -fv devtest
```

## 递归挂载

当您绑定挂载一个本身包含挂载的路径时，默认情况下这些子挂载也包含在绑定挂载中。可以使用 `--mount` 的 `bind-recursive` 选项配置此行为。此选项仅支持 `--mount` 标志，不支持 `-v` 或 `--volume`。

如果绑定挂载是只读的，Docker Engine 会尽最大努力使子挂载也是只读的。这称为递归只读挂载。递归只读挂载需要 Linux 内核版本 5.12 或更高版本。如果您运行的是较旧的内核版本，子挂载会默认自动挂载为读写。在早于 5.12 的内核版本上尝试使用 `bind-recursive=readonly` 选项将子挂载设置为只读会导致错误。

`bind-recursive` 选项支持的值为：

| 值                  | 描述                                                                           |
| :------------------ | :----------------------------------------------------------------------------- |
| `enabled`（默认）   | 如果内核是 v5.12 或更高版本，只读挂载会递归设置为只读。否则，子挂载是读写的。 |
| `disabled`          | 子挂载被忽略（不包含在绑定挂载中）。                                           |
| `writable`          | 子挂载是读写的。                                                               |
| `readonly`          | 子挂载是只读的。需要内核 v5.12 或更高版本。                                    |

## 配置绑定传播

绑定传播对于绑定挂载和卷默认为 `rprivate`。它仅对绑定挂载可配置，并且仅在 Linux 主机上可配置。绑定传播是一个高级主题，许多用户永远不需要配置它。

绑定传播是指在给定绑定挂载内创建的挂载是否可以传播到该挂载的副本。考虑一个挂载点 `/mnt`，它也挂载在 `/tmp` 上。传播设置控制 `/tmp/a` 上的挂载是否也在 `/mnt/a` 上可用。每个传播设置都有一个递归对应项。在递归的情况下，考虑 `/tmp/a` 也挂载为 `/foo`。传播设置控制 `/mnt/a` 和/或 `/tmp/a` 是否存在。

> [!NOTE]
> 挂载传播不适用于 Docker Desktop。

| 传播设置            | 描述                                                                                                                       |
| :------------------ | :------------------------------------------------------------------------------------------------------------------------- |
| `shared`            | 原始挂载的子挂载暴露给副本挂载，副本挂载的子挂载也传播到原始挂载。                                                         |
| `slave`             | 类似于共享挂载，但只在一个方向上。如果原始挂载暴露子挂载，副本挂载可以看到它。但是，如果副本挂载暴露子挂载，原始挂载无法看到它。 |
| `private`           | 挂载是私有的。其中的子挂载不会暴露给副本挂载，副本挂载的子挂载也不会暴露给原始挂载。                                       |
| `rshared`           | 与 shared 相同，但传播也扩展到原始或副本挂载点内嵌套的挂载点，并从中扩展。                                                 |
| `rslave`            | 与 slave 相同，但传播也扩展到原始或副本挂载点内嵌套的挂载点，并从中扩展。                                                  |
| `rprivate`          | 默认值。与 private 相同，意味着原始或副本挂载点内的任何挂载点都不会向任何方向传播。                                        |

在可以在挂载点上设置绑定传播之前，主机文件系统需要已经支持绑定传播。

有关绑定传播的更多信息，请参见
[Linux 内核共享子树文档](https://www.kernel.org/doc/Documentation/filesystems/sharedsubtree.txt)。

以下示例将 `target/` 目录两次挂载到容器中，第二次挂载同时设置 `ro` 选项和 `rslave` 绑定传播选项。

`--mount` 和 `-v` 示例具有相同的结果。

<Tabs :tabs="[{label:'`--mount`',value:'`--mount`'},{label:'`-v`',value:'`-v`'}]">

<TabItem value="`--mount`">

```console
$ docker run -d \
  -it \
  --name devtest \
  --mount type=bind,source="$(pwd)"/target,target=/app \
  --mount type=bind,source="$(pwd)"/target,target=/app2,readonly,bind-propagation=rslave \
  nginx:latest
```

</TabItem>

<TabItem value="`-v`">

```console
$ docker run -d \
  -it \
  --name devtest \
  -v "$(pwd)"/target:/app \
  -v "$(pwd)"/target:/app2:ro,rslave \
  nginx:latest
```

</TabItem>

</Tabs>

现在，如果您创建 `/app/foo/`，`/app2/foo/` 也存在。

## 配置 SELinux 标签

如果您使用 SELinux，可以添加 `z` 或 `Z` 选项来修改挂载到容器中的主机文件或目录的 SELinux 标签。这会影响主机本身的文件或目录，并且可能会产生 Docker 范围之外的后果。

- `z` 选项表示绑定挂载内容在多个容器之间共享。
- `Z` 选项表示绑定挂载内容是私有的且不共享的。

对这些选项要格外小心。使用 `Z` 选项绑定挂载系统目录（如 `/home` 或 `/usr`）会使您的主机无法运行，您可能需要手动重新标记主机文件。

> [!IMPORTANT]
>
> 在服务中使用绑定挂载时，SELinux 标签（`:Z` 和 `:z`）以及 `:ro` 会被忽略。有关详细信息，请参见
> [moby/moby #32579](https://github.com/moby/moby/issues/32579)。

此示例设置 `z` 选项以指定多个容器可以共享绑定挂载的内容：

无法使用 `--mount` 标志修改 SELinux 标签。

```console
$ docker run -d \
  -it \
  --name devtest \
  -v "$(pwd)"/target:/app:z \
  nginx:latest
```

## 在 Docker Compose 中使用绑定挂载

具有绑定挂载的单个 Docker Compose 服务如下所示：

```yaml
services:
  frontend:
    image: node:lts
    volumes:
      - type: bind
        source: ./static
        target: /opt/app/static
volumes:
  myapp:
```

有关在 Compose 中使用 `bind` 类型的卷的更多信息，请参见
[Compose 有关卷顶级元素的参考](/reference/compose-file/volumes)
和
[Compose 有关卷属性的参考](/reference/compose-file/container-spec#volumes)。

## 下一步

- 了解[卷](/engine/storage/volumes)。
- 了解 [tmpfs 挂载](/engine/storage/tmpfs)。
- 了解[镜像挂载](/engine/storage/image-mounts)。
- 了解[存储驱动程序](/engine/storage/drivers/)。
