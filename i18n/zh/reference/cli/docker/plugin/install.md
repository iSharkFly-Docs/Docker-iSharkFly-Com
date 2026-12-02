---
title: docker plugin install
description: 安装插件
---

# docker plugin install

**描述:** 安装插件

**用法:** `docker plugin install [OPTIONS] PLUGIN [KEY=VALUE...]`

## 描述

安装并启用插件。Docker 首先在 Docker 主机上查找插件。如果插件在本地不存在,则从注册表拉取插件。请注意,分发插件所需的最低注册表版本为 2.3.0。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--alias` |  | 插件的本地名称 |
| `--disable` |  | 安装时不启用插件 |
| `--grant-all-permissions` |  | 授予运行插件所需的所有权限 |

## 示例

以下示例安装 `vieus/sshfs` 插件并[设置](/reference/cli/docker/plugin/set)其 `DEBUG` 环境变量为 `1`。在安装过程中,会从 Docker Hub `pull` 插件并提示用户接受插件所需的权限列表,设置插件参数并启用插件。

```console
$ docker plugin install vieux/sshfs DEBUG=1

Plugin "vieux/sshfs" is requesting the following privileges:
 - network: [host]
 - device: [/dev/fuse]
 - capabilities: [CAP_SYS_ADMIN]
Do you grant the above permissions? [y/N] y
vieux/sshfs
```

插件安装后,它会出现在插件列表中:

```console
$ docker plugin ls

ID             NAME                  DESCRIPTION                ENABLED
69553ca1d123   vieux/sshfs:latest    sshFS plugin for Docker    true
```
