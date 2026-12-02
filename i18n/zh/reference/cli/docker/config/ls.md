---
title: docker config ls
description: 列出配置
---

# docker config ls

**描述：** 列出配置

**用法：** `docker config ls [OPTIONS]`

**别名：** `docker config list`

**编排器：** Swarm

## 描述

在管理节点上运行此命令以列出 Swarm 中的配置。

有关使用配置的详细信息，请参阅[使用 Docker 配置存储配置数据](/engine/swarm/configs)。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的
> [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--filter` |  | 根据提供的条件过滤输出 |
| `--format` |  | 使用自定义模板格式化输出：<br>'table':            以带列标题的表格式打印输出（默认）<br>'table TEMPLATE':   使用给定的 Go 模板以表格式打印输出<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `-q`, `--quiet` |  | 仅显示 ID |

## 示例

```console
$ docker config ls

ID                          NAME                        CREATED             UPDATED
6697bflskwj1998km1gnnjr38   q5s5570vtvnimefos1fyeo2u2   6 weeks ago         6 weeks ago
9u9hk4br2ej0wgngkga6rp4hq   my_config                   5 weeks ago         5 weeks ago
mem02h8n73mybpgqjf0kfi1n0   test_config                 3 seconds ago       3 seconds ago
```

### 过滤 (-f, --filter) {#filter}

过滤标志（`-f` 或 `--filter`）的格式为 `key=value` 对。如果有多个过滤器，则传递多个标志（例如，`--filter "foo=bar" --filter "bif=baz"`）

当前支持的过滤器有：

- [id](#id)（配置的 ID）
- [label](#label)（`label=<key>` 或 `label=<key>=<value>`）
- [name](#name)（配置的名称）

#### id

`id` 过滤器匹配配置 ID 的全部或前缀。

```console
$ docker config ls -f "id=6697bflskwj1998km1gnnjr38"

ID                          NAME                        CREATED             UPDATED
6697bflskwj1998km1gnnjr38   q5s5570vtvnimefos1fyeo2u2   6 weeks ago         6 weeks ago
```

#### label

`label` 过滤器根据单独的 `label` 或 `label` 和值的存在来匹配配置。

以下过滤器匹配所有带有 `project` 标签的配置，无论其值如何：

```console
$ docker config ls --filter label=project

ID                          NAME                        CREATED             UPDATED
mem02h8n73mybpgqjf0kfi1n0   test_config                 About an hour ago   About an hour ago
```

以下过滤器仅匹配带有 `project` 标签且值为 `project-a` 的服务。

```console
$ docker config ls --filter label=project=project-a

ID                          NAME                        CREATED             UPDATED
mem02h8n73mybpgqjf0kfi1n0   test_config                 About an hour ago   About an hour ago
```

#### name

`name` 过滤器匹配配置名称的全部或前缀。

以下过滤器匹配名称包含 `test` 前缀的配置。

```console
$ docker config ls --filter name=test

ID                          NAME                        CREATED             UPDATED
mem02h8n73mybpgqjf0kfi1n0   test_config                 About an hour ago   About an hour ago
```

### 格式化输出 (--format) {#format}

格式化选项（`--format`）使用 Go 模板美化打印配置输出。

下面列出了 Go 模板的有效占位符：

| 占位符  | 描述                                                                          |
|--------------|--------------------------------------------------------------------------------------|
| `.ID`        | 配置 ID                                                                            |
| `.Name`      | 配置名称                                                                          |
| `.CreatedAt` | 配置创建时间                                                     |
| `.UpdatedAt` | 配置更新时间                                                     |
| `.Labels`    | 分配给配置的所有标签                                                    |
| `.Label`     | 此配置的特定标签的值。例如 `{{.Label "my-label"}}`       |

使用 `--format` 选项时，`config ls` 命令将完全按照模板声明的方式输出数据，或者在使用 `table` 指令时，也将包含列标题。

以下示例使用不带标题的模板，并输出由冒号（`:`）分隔的 `ID` 和 `Name` 条目：

```console
$ docker config ls --format "{{.ID}}: {{.Name}}"

77af4d6b9913: config-1
b6fa739cedf5: config-2
78a85c484f71: config-3
```

要以表格格式列出所有配置及其名称和创建日期，您可以使用：

```console
$ docker config ls --format "table {{.ID}}\t{{.Name}}\t{{.CreatedAt}}"

ID                  NAME                      CREATED
77af4d6b9913        config-1                  5 minutes ago
b6fa739cedf5        config-2                  3 hours ago
78a85c484f71        config-3                  10 days ago
```
