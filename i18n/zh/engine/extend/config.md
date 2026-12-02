---
title: Plugin V2 的 Plugin Config Version 1
description: 如何使用托管插件系统开发和使用插件
---

# Plugin V2 的 Plugin Config Version 1

本文档概述了 V0 插件配置的格式。

插件配置描述了 Docker engine 插件的各个组成部分。
插件配置可以序列化为具有以下媒体类型的 JSON 格式:

| 配置类型 | 媒体类型                                |
|----------|----------------------------------------|
| config   | `application/vnd.docker.plugin.v1+json` |

## 配置字段描述

Config 提供了在仓库中使用 V0 插件格式的基本可访问字段。

- `description` string

  插件的描述

- `documentation` string

  指向插件文档的链接

- `interface` PluginInterface

  插件实现的接口，由以下字段组成的结构:

  - `types` string array

    Types 指示插件当前实现的接口。

    支持的类型:

    - `docker.volumedriver/1.0`

    - `docker.networkdriver/1.0`

    - `docker.ipamdriver/1.0`

    - `docker.authz/1.0`

    - `docker.logdriver/1.0`

    - `docker.metricscollector/1.0`

  - `socket` string

    Socket 是引擎应该用来与插件通信的套接字名称。
    套接字将在 `/run/docker/plugins` 中创建。

- `entrypoint` string array

   插件的入口点，请参阅 [`ENTRYPOINT`](/reference/dockerfile#entrypoint)

- `workdir` string

   插件的工作目录，请参阅 [`WORKDIR`](/reference/dockerfile#workdir)

- `network` PluginNetwork

  插件的网络，由以下字段组成的结构:

  - `type` string

    网络类型。

    支持的类型:

    - `bridge`
    - `host`
    - `none`

- `mounts` PluginMount array

  插件的挂载，由以下字段组成的结构。
  请参阅 [`MOUNTS`](https://github.com/opencontainers/runtime-spec/blob/master/config.md#mounts)。

  - `name` string

    挂载的名称。

  - `description` string

    挂载的描述。

  - `source` string

    挂载的源。

  - `destination` string

    挂载的目标。

  - `type` string

    挂载类型。

  - `options` string array

    挂载的选项。

- `ipchost` Boolean

   访问主机 ipc 命名空间。

- `pidhost` Boolean

   访问主机 PID 命名空间。

- `propagatedMount` string

   要作为 rshared 挂载的路径，以便该路径下的挂载对 Docker 可见。
   这对卷插件很有用。此路径将在插件 rootfs 外部绑定挂载，
   因此其内容在升级时会保留。

- `env` PluginEnv array

  插件的环境变量，由以下字段组成的结构:

  - `name` string

    环境变量的名称。

  - `description` string

    环境变量的描述。

  - `value` string

    环境变量的值。

- `args` PluginArgs

  插件的参数，由以下字段组成的结构:

  - `name` string

    参数的名称。

  - `description` string

    参数的描述。

  - `value` string array

    参数的值。

- `linux` PluginLinux

  - `capabilities` string array

    插件的权限(仅限 Linux)，请参阅[这里](https://github.com/opencontainers/runc/blob/master/libcontainer/SPEC.md#security)的列表

  - `allowAllDevices` Boolean

    如果 `/dev` 从主机绑定挂载，并且 allowAllDevices 设置为 true，插件将对主机上的所有设备具有 `rwm` 访问权限。

  - `devices` PluginDevice array

    插件的设备(仅限 Linux)，由以下字段组成的结构。
    请参阅 [`DEVICES`](https://github.com/opencontainers/runtime-spec/blob/master/config-linux.md#devices)。

    - `name` string

      设备的名称。

    - `description` string

      设备的描述。

    - `path` string

      设备的路径。

## 配置示例

以下示例显示了 'tiborvass/sample-volume-plugin' 插件配置。

```json
{
  "Args": {
    "Description": "",
    "Name": "",
    "Settable": null,
    "Value": null
  },
  "Description": "A sample volume plugin for Docker",
  "Documentation": "https://docs.docker.com/engine/extend/plugins/",
  "Entrypoint": [
    "/usr/bin/sample-volume-plugin",
    "/data"
  ],
  "Env": [
    {
      "Description": "",
      "Name": "DEBUG",
      "Settable": [
        "value"
      ],
      "Value": "0"
    }
  ],
  "Interface": {
    "Socket": "plugin.sock",
    "Types": [
      "docker.volumedriver/1.0"
    ]
  },
  "Linux": {
    "Capabilities": null,
    "AllowAllDevices": false,
    "Devices": null
  },
  "Mounts": null,
  "Network": {
    "Type": ""
  },
  "PropagatedMount": "/data",
  "User": {},
  "Workdir": ""
}
```
