---
title: docker node ls
description: 列出 Swarm 中的节点
---

# docker node ls

**描述：** 列出 Swarm 中的节点

**用法：** `docker node ls [OPTIONS]`

**别名：** `docker node list`

**编排器：** Swarm

## 描述

列出 Docker Swarm 管理节点知道的所有节点。您可以使用 `-f` 或 `--filter` 标志进行过滤。有关可用过滤选项的更多信息，请参阅[过滤](#filter)部分。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的 [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--filter` |  | 根据提供的条件过滤输出 |
| `--format` |  | 使用自定义模板格式化输出：<br>'table'：以带有列标题的表格格式打印输出（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-q`, `--quiet` |  | 仅显示 ID |

## 示例

```console
$ docker node ls

ID                           HOSTNAME        STATUS  AVAILABILITY  MANAGER STATUS
1bcef6utixb0l0ca7gxuivsj0    swarm-worker2   Ready   Active
38ciaotwjuritcdtn9npbnkuz    swarm-worker1   Ready   Active
e216jshn25ckzbvmwlnh5jr3g *  swarm-manager1  Ready   Active        Leader
```

> [!NOTE]
> 在上面的示例输出中，有一个隐藏的 `.Self` 列，指示该节点是否与当前 docker 守护进程相同的节点。`*`（例如 `e216jshn25ckzbvmwlnh5jr3g *`）表示此节点是当前 docker 守护进程。


### 过滤 (--filter) {#filter}

过滤标志（`-f` 或 `--filter`）格式为 "key=value"。如果有多个过滤器，则传递多个标志（例如 `--filter "foo=bar" --filter "bif=baz"`）

当前支持的过滤器：

* [id](#id)
* [label](#label)
* [node.label](#nodelabel)
* [membership](#membership)
* [name](#name)
* [role](#role)

#### id

`id` 过滤器匹配节点 ID 的全部或部分。

```console
$ docker node ls -f id=1

ID                         HOSTNAME       STATUS  AVAILABILITY  MANAGER STATUS
1bcef6utixb0l0ca7gxuivsj0  swarm-worker2  Ready   Active
```

#### label

`label` 过滤器根据引擎标签和是否存在 `label` 或 `label` 及其值来匹配节点。引擎标签在[守护进程配置](/reference/cli/dockerd#daemon-configuration-file)中配置。要过滤 Swarm `node` 标签，请改用 [`node.label`](#nodelabel)。

以下过滤器匹配具有 `foo` 标签的节点，无论其值如何。

```console
$ docker node ls -f "label=foo"

ID                         HOSTNAME       STATUS  AVAILABILITY  MANAGER STATUS
1bcef6utixb0l0ca7gxuivsj0  swarm-worker2  Ready   Active
```

#### node.label

`node.label` 过滤器根据节点标签和是否存在 `node.label` 或 `node.label` 及其值来匹配节点。

以下过滤器更新节点以添加 `region` 节点标签：

```console
$ docker node update --label-add region=region-a swarm-test-01
$ docker node update --label-add region=region-a swarm-test-02
$ docker node update --label-add region=region-b swarm-test-03
$ docker node update --label-add region=region-b swarm-test-04
```

显示所有设置了 `region` 节点标签的节点：

```console
$ docker node ls --filter node.label=region

ID                            HOSTNAME        STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION
yg550ettvsjn6g6t840iaiwgb *   swarm-test-01   Ready     Active         Leader           23.0.3
2lm9w9kbepgvkzkkeyku40e65     swarm-test-02   Ready     Active         Reachable        23.0.3
hc0pu7ntc7s4uvj4pv7z7pz15     swarm-test-03   Ready     Active         Reachable        23.0.3
n41b2cijmhifxxvz56vwrs12q     swarm-test-04   Ready     Active                          23.0.3
```

显示所有 `region` 节点标签值为 `region-a` 的节点：

```console
$ docker node ls --filter node.label=region=region-a

ID                            HOSTNAME        STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION
yg550ettvsjn6g6t840iaiwgb *   swarm-test-01   Ready     Active         Leader           23.0.3
2lm9w9kbepgvkzkkeyku40e65     swarm-test-02   Ready     Active         Reachable        23.0.3
```

#### membership

`membership` 过滤器根据是否存在 `membership` 及其值 `accepted` 或 `pending` 来匹配节点。

以下过滤器匹配 `membership` 为 `accepted` 的节点。

```console
$ docker node ls -f "membership=accepted"

ID                           HOSTNAME        STATUS  AVAILABILITY  MANAGER STATUS
1bcef6utixb0l0ca7gxuivsj0    swarm-worker2   Ready   Active
38ciaotwjuritcdtn9npbnkuz    swarm-worker1   Ready   Active
```

#### name

`name` 过滤器匹配节点主机名的全部或部分。

以下过滤器匹配名称等于 `swarm-manager1` 字符串的节点。

```console
$ docker node ls -f name=swarm-manager1

ID                           HOSTNAME        STATUS  AVAILABILITY  MANAGER STATUS
e216jshn25ckzbvmwlnh5jr3g *  swarm-manager1  Ready   Active        Leader
```

#### role

`role` 过滤器根据是否存在 `role` 及其值 `worker` 或 `manager` 来匹配节点。

以下过滤器匹配 `manager` 角色的节点。

```console
$ docker node ls -f "role=manager"

ID                           HOSTNAME        STATUS  AVAILABILITY  MANAGER STATUS
e216jshn25ckzbvmwlnh5jr3g *  swarm-manager1  Ready   Active        Leader
```

### 格式化输出 (--format) {#format}

格式化选项（`--format`）使用 Go 模板美化打印节点输出。

Go 模板的有效占位符如下所列：

| 占位符 | 描述 |
|------------------|-------------------------------------------------------------------------------------------------------|
| `.ID` | 节点 ID |
| `.Self` | 守护进程的节点（`true/false`，`true` 表示该节点与当前 docker 守护进程相同） |
| `.Hostname` | 节点主机名 |
| `.Status` | 节点状态 |
| `.Availability` | 节点可用性（"active"、"pause" 或 "drain"） |
| `.ManagerStatus` | 节点的管理状态 |
| `.TLSStatus` | 节点的 TLS 状态（"Ready" 或 "Needs Rotation" 表示 TLS 证书由旧 CA 签名） |
| `.EngineVersion` | 引擎版本 |

使用 `--format` 选项时，`node ls` 命令将按模板声明的方式精确输出数据，或者当使用 `table` 指令时，也包含列标题。

以下示例使用不带标题的模板，输出所有节点的 `ID`、`Hostname` 和 `TLS Status` 条目，用冒号（`:`）分隔：

```console
$ docker node ls --format "{{.ID}}: {{.Hostname}} {{.TLSStatus}}"

e216jshn25ckzbvmwlnh5jr3g: swarm-manager1 Ready
35o6tiywb700jesrt3dmllaza: swarm-worker1 Needs Rotation
```

要以 JSON 格式列出所有节点，请使用 `json` 指令：
```console
$ docker node ls --format json
{"Availability":"Active","EngineVersion":"23.0.3","Hostname":"docker-desktop","ID":"k8f4w7qtzpj5sqzclcqafw35g","ManagerStatus":"Leader","Self":true,"Status":"Ready","TLSStatus":"Ready"}
```
