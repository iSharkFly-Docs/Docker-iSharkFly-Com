---
title: Docker 卷插件
description: 如何使用外部卷插件管理数据
---

# Docker 卷插件

Docker Engine 卷插件使 Engine 部署能够与外部存储系统(如 Amazon EBS)集成，
并使数据卷能够持久化超越单个 Docker 主机的生命周期。
有关更多信息，请参阅[插件文档](/engine/extend/legacy_plugins)。

## 更新日志

### 1.13.0

- 如果用作 v2 插件架构的一部分，作为插件返回路径一部分的挂载点必须挂载在
  插件配置中由 `PropagatedMount` 指定的目录下
  ([#26398](https://github.com/docker/docker/pull/26398))

### 1.12.0

- 向 `VolumeDriver.Get` 响应添加 `Status` 字段
  ([#21006](https://github.com/docker/docker/pull/21006#))
- 添加 `VolumeDriver.Capabilities` 以获取卷驱动的功能
  ([#22077](https://github.com/docker/docker/pull/22077))

### 1.10.0

- 添加 `VolumeDriver.Get`，它获取有关卷的详细信息
  ([#16534](https://github.com/docker/docker/pull/16534))
- 添加 `VolumeDriver.List`，它列出驱动拥有的所有卷
  ([#16534](https://github.com/docker/docker/pull/16534))

### 1.8.0

- 初始支持卷驱动插件
  ([#14659](https://github.com/docker/docker/pull/14659))

## 命令行更改

要让容器访问卷，请在 `docker container run` 命令上使用 `--volume` 和 `--volume-driver` 标志。
`--volume`(或 `-v`)标志接受卷名称和主机上的路径，`--volume-driver` 标志接受驱动类型。

```console
$ docker volume create --driver=myplugin volumename

$ docker container run -it --volume volumename:/data busybox sh
```

### `--volume`

`--volume`(或 `-v`)标志接受格式为 `<volume_name>:<mountpoint>` 的值。
值的两部分由冒号(`:`)字符分隔。

- 卷名称是卷的人类可读名称，不能以 `/` 字符开头。
  在本主题的其余部分中称为 `volume_name`。
- `Mountpoint` 是主机(v1)或插件(v2)中卷已可用的路径。

### `--volume-driver`

将 `--volume-driver` 标志与卷名称(使用 `--volume`)一起指定，
允许您使用插件为容器管理卷。

`--volume-driver` 标志用作为容器创建的所有卷的默认值，包括匿名卷。
使用带有 [`volume-driver`] 选项的 [`--mount`] 标志为每个卷单独指定要使用的驱动程序。

[`--mount`]: https://docs.docker.com/reference/cli/docker/container/run/#mount
[`volume-driver`]: https://docs.docker.com/engine/storage/volumes/#start-a-container-which-creates-a-volume-using-a-volume-driver

## 创建 VolumeDriver

容器创建端点(`/containers/create`)接受类型为 `string` 的 `VolumeDriver` 字段，
允许指定驱动的名称。如果未指定，则默认为 `"local"`(本地卷的默认驱动)。

## 卷插件协议

如果插件在激活时将自己注册为 `VolumeDriver`，
它必须向 Docker 守护进程提供主机文件系统上的可写路径。
Docker 守护进程将这些路径提供给容器使用。Docker 守护进程通过将提供的路径
绑定挂载到容器中来使卷可用。

> [!NOTE]
> 卷插件*不应*将数据写入 `/var/lib/docker/` 目录，
> 包括 `/var/lib/docker/volumes`。`/var/lib/docker/` 目录为 Docker 保留。

### `/VolumeDriver.Create`

请求:

```json
{
    "Name": "volume_name",
    "Opts": {}
}
```

指示插件用户想要创建一个卷，给定用户指定的卷名称。
插件实际上不需要在文件系统上显示卷(直到调用 `Mount`)。
`Opts` 是从用户请求传递的驱动特定选项的映射。

响应:

```json
{
    "Err": ""
}
```

如果发生错误，请使用字符串错误进行响应。

### `/VolumeDriver.Remove`

请求:

```json
{
    "Name": "volume_name"
}
```

从磁盘删除指定的卷。当用户调用 `docker rm -v` 删除与容器关联的卷时，会发出此请求。

响应:

```json
{
    "Err": ""
}
```

如果发生错误，请使用字符串错误进行响应。

### `/VolumeDriver.Mount`

请求:

```json
{
    "Name": "volume_name",
    "ID": "b87d7442095999a92b65b3d9691e697b61713829cc0ffd1bb72e4ccd51aa4d6c"
}
```

Docker 要求插件提供一个卷，给定用户指定的卷名称。
每次容器启动时调用一次 `Mount`。如果多次请求相同的 `volume_name`，
插件可能需要跟踪每个新的挂载请求，并在第一个挂载请求时配置，
在最后一个相应的卸载请求时取消配置。

`ID` 是请求挂载的调用者的唯一 ID。

响应:

- v1

  ```json
  {
      "Mountpoint": "/path/to/directory/on/host",
      "Err": ""
  }
  ```

- v2

  ```json
  {
      "Mountpoint": "/path/under/PropagatedMount",
      "Err": ""
  }
  ```

`Mountpoint` 是主机(v1)或插件(v2)中卷已可用的路径。

`Err` 要么为空，要么包含错误字符串。

### `/VolumeDriver.Path`

请求:

```json
{
    "Name": "volume_name"
}
```

请求具有给定 `volume_name` 的卷的路径。

响应:

- v1

  ```json
  {
      "Mountpoint": "/path/to/directory/on/host",
      "Err": ""
  }
  ```

- v2

  ```json
  {
      "Mountpoint": "/path/under/PropagatedMount",
      "Err": ""
  }
  ```

响应主机(v1)或插件(v2)内部卷已可用的路径，和/或如果发生错误则返回字符串错误。

`Mountpoint` 是可选的。但是，如果未提供，插件可能会在稍后再次查询。

### `/VolumeDriver.Unmount`

请求:

```json
{
    "Name": "volume_name",
    "ID": "b87d7442095999a92b65b3d9691e697b61713829cc0ffd1bb72e4ccd51aa4d6c"
}
```

Docker 不再使用命名卷。每次容器停止时调用一次 `Unmount`。
插件可能会推断此时取消配置卷是安全的。

`ID` 是请求挂载的调用者的唯一 ID。

响应:

```json
{
    "Err": ""
}
```

如果发生错误，请使用字符串错误进行响应。

### `/VolumeDriver.Get`

请求:

```json
{
    "Name": "volume_name"
}
```

获取有关 `volume_name` 的信息。

响应:

- v1

  ```json
  {
    "Volume": {
      "Name": "volume_name",
      "Mountpoint": "/path/to/directory/on/host",
      "Status": {}
    },
    "Err": ""
  }
  ```

- v2

  ```json
  {
    "Volume": {
      "Name": "volume_name",
      "Mountpoint": "/path/under/PropagatedMount",
      "Status": {}
    },
    "Err": ""
  }
  ```

如果发生错误，请使用字符串错误进行响应。`Mountpoint` 和 `Status` 是可选的。


### /VolumeDriver.List

请求:

```json
{}
```

获取向插件注册的卷列表。

响应:

- v1

  ```json
  {
    "Volumes": [
      {
        "Name": "volume_name",
        "Mountpoint": "/path/to/directory/on/host"
      }
    ],
    "Err": ""
  }
  ```

- v2

  ```json
  {
    "Volumes": [
      {
        "Name": "volume_name",
        "Mountpoint": "/path/under/PropagatedMount"
      }
    ],
    "Err": ""
  }
  ```

如果发生错误，请使用字符串错误进行响应。`Mountpoint` 是可选的。

### /VolumeDriver.Capabilities

请求:

```json
{}
```

获取驱动支持的功能列表。

驱动不需要实现 `Capabilities`。如果未实现，则使用默认值。

响应:

```json
{
  "Capabilities": {
    "Scope": "global"
  }
}
```

支持的范围是 `global` 和 `local`。`Scope` 中的任何其他值将被忽略，并使用 `local`。
`Scope` 允许集群管理器以不同的方式处理卷。例如，`global` 范围向集群管理器发出信号，
表示它只需要创建一次卷，而不是在每个 Docker 主机上创建。将来可能会添加更多功能。
