---
title: docker system events
description: 从服务器获取实时事件
---

# docker system events

**描述：** 从服务器获取实时事件

**用法：** `docker system events [OPTIONS]`

**别名：** `docker events`

## 描述

使用 `docker events` 从服务器获取实时事件。这些事件因 Docker 对象类型而异。不同的事件类型具有不同的作用域。本地作用域的事件仅在发生它们的节点上可见，而 Swarm 作用域的事件在所有管理器上都可见。

仅返回最后 256 个日志事件。您可以使用过滤器进一步限制返回的事件数量。

### 对象类型

#### 容器

Docker 容器报告以下事件：

- \`attach\`
- \`commit\`
- \`copy\`
- \`create\`
- \`destroy\`
- \`detach\`
- \`die\`
- \`exec_create\`
- \`exec_detach\`
- \`exec_die\`
- \`exec_start\`
- \`export\`
- \`health_status\`
- \`kill\`
- \`oom\`
- \`pause\`
- \`rename\`
- \`resize\`
- \`restart\`
- \`start\`
- \`stop\`
- \`top\`
- \`unpause\`
- \`update\`

#### 镜像

Docker 镜像报告以下事件：

- \`delete\`
- \`import\`
- \`load\`
- \`pull\`
- \`push\`
- \`save\`
- \`tag\`
- \`untag\`

#### 插件

Docker 插件报告以下事件：

- \`enable\`
- \`disable\`
- \`install\`
- \`remove\`

#### 卷

Docker 卷报告以下事件：

- \`create\`
- \`destroy\`
- \`mount\`
- \`unmount\`

#### 网络

Docker 网络报告以下事件：

- \`create\`
- \`connect\`
- \`destroy\`
- \`disconnect\`
- \`remove\`

#### 守护进程

Docker 守护进程报告以下事件：

- \`reload\`

#### 服务

Docker 服务报告以下事件：

- \`create\`
- \`remove\`
- \`update\`

#### 节点

Docker 节点报告以下事件：

- \`create\`
- \`remove\`
- \`update\`

#### 密钥

Docker 密钥报告以下事件：

- \`create\`
- \`remove\`
- \`update\`

#### 配置

Docker 配置报告以下事件：

- \`create\`
- \`remove\`
- \`update\`

### 限制、过滤和格式化输出

#### 按时间限制事件（--since, --until）{#since}

\`--since\` 和 \`--until\` 参数可以是 Unix 时间戳、日期格式化的时间戳，或 [ParseDuration](https://pkg.go.dev/time#ParseDuration) 支持的 Go 持续时间字符串（例如 \`10m\`、\`1h30m\`），相对于客户端机器的时间计算。如果您不提供 \`--since\` 选项，该命令仅返回新的和/或实时事件。日期格式化时间戳支持的格式包括 RFC3339Nano、RFC3339、\`2006-01-02T15:04:05\`、\`2006-01-02T15:04:05.999999999\`、\`2006-01-02T07:00\` 和 \`2006-01-02\`。如果您在时间戳末尾不提供 \`Z\` 或 \`+-00:00\` 时区偏移，将使用客户端上的本地时区。在提供 Unix 时间戳时，输入 seconds[.nanoseconds]，其中 seconds 是自 1970 年 1 月 1 日（UTC/GMT 午夜）以来经过的秒数，不计闰秒（也称为 Unix epoch 或 Unix 时间），可选的 .nanoseconds 字段是不超过九位数的秒的小数部分。

仅返回最后 256 个日志事件。您可以使用过滤器进一步限制返回的事件数量。

#### 过滤（--filter）{#filter}

过滤标志（\`-f\` 或 \`--filter\`）的格式为 "key=value"。如果您想使用多个过滤器，请传递多个标志（例如，\`--filter "foo=bar" --filter "bif=baz"\`）

多次使用相同的过滤器被解释为逻辑 \`OR\`；例如，\`--filter container=588a23dac085 --filter container=a8f7720b8c22\` 显示容器 \`588a23dac085\` 或容器 \`a8f7720b8c22\` 的事件。

使用多个不同的过滤器被解释为逻辑 \`AND\`；例如，\`--filter container=588a23dac085 --filter event=start\` 显示容器 \`588a23dac085\` 且事件类型为 \`start\` 的事件。

当前支持的过滤器有：

- config (\`config=<name or id>\`)
- container (\`container=<name or id>\`)
- daemon (\`daemon=<name or id>\`)
- event (\`event=<event action>\`)
- image (\`image=<repository or tag>\`)
- label (\`label=<key>\` 或 \`label=<key>=<value>\`)
- network (\`network=<name or id>\`)
- node (\`node=<id>\`)
- plugin (\`plugin=<name or id>\`)
- scope (\`scope=<local or swarm>\`)
- secret (\`secret=<name or id>\`)
- service (\`service=<name or id>\`)
- type (\`type=<container or image or volume or network or daemon or plugin or service or node or secret or config>\`)
- volume (\`volume=<name>\`)

#### 格式化输出（--format）{#format}

如果您指定格式（\`--format\`），将执行给定的模板，而不是默认格式。Go 的 [text/template](https://pkg.go.dev/text/template) 包描述了格式的所有详细信息。

如果格式设置为 \`{{json .}}\`，事件将以 JSON Lines 格式流式传输。有关 JSON Lines 的信息，请参见 <https://jsonlines.org/>。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| \`-f\`, \`--filter\` |  | 根据提供的条件过滤输出 |
| \`--format\` |  | 使用自定义模板格式化输出：<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参考 https://docs.docker.com/go/formatting/ |
| \`--since\` |  | 显示自时间戳以来创建的所有事件 |
| \`--until\` |  | 流式传输事件直到此时间戳 |

## 示例

### 基本示例

此示例需要两个 shell。

**Shell 1：监听事件：**

\`\`\`console
$ docker events
\`\`\`

**Shell 2：启动和停止容器：**

\`\`\`console
$ docker create --name test alpine:latest top
$ docker start test
$ docker stop test
\`\`\`

**Shell 1：（再次...现在显示事件）：**

\`\`\`console
2017-01-05T00:35:58.859401177+08:00 container create 0fdb48addc82871eb34eb23a847cfd033dedd1a0a37bef2e6d9eb3870fc7ff37 (image=alpine:latest, name=test)
2017-01-05T00:36:04.703631903+08:00 network connect e2e1f5ceda09d4300f3a846f0acfaa9a8bb0d89e775eb744c5acecd60e0529e2 (container=0fdb...ff37, name=bridge, type=bridge)
2017-01-05T00:36:04.795031609+08:00 container start 0fdb...ff37 (image=alpine:latest, name=test)
2017-01-05T00:36:09.830268747+08:00 container kill 0fdb...ff37 (image=alpine:latest, name=test, signal=15)
2017-01-05T00:36:09.840186338+08:00 container die 0fdb...ff37 (exitCode=143, image=alpine:latest, name=test)
2017-01-05T00:36:09.880113663+08:00 network disconnect e2e...29e2 (container=0fdb...ff37, name=bridge, type=bridge)
2017-01-05T00:36:09.890214053+08:00 container stop 0fdb...ff37 (image=alpine:latest, name=test)
\`\`\`

要退出 \`docker events\` 命令，请使用 \`CTRL+C\`。

### 按时间过滤事件

您可以使用以下不同的时间格式在主机上按绝对时间戳或相对时间过滤输出：

\`\`\`console
$ docker events --since 1483283804
2017-01-05T00:35:41.241772953+08:00 volume create testVol (driver=local)
[...]

$ docker events --since '2017-01-05'
2017-01-05T00:35:41.241772953+08:00 volume create testVol (driver=local)
[...]

$ docker events --since '2013-09-03T15:49:29'
2017-01-05T00:35:41.241772953+08:00 volume create testVol (driver=local)
[...]

$ docker events --since '10m'
2017-01-05T00:35:41.241772953+08:00 volume create testVol (driver=local)
[...]

$ docker events --since '2017-01-05T00:35:30' --until '2017-01-05T00:36:05'
2017-01-05T00:35:41.241772953+08:00 volume create testVol (driver=local)
2017-01-05T00:35:58.859401177+08:00 container create d9cd...4d70 (image=alpine:latest, name=test)
2017-01-05T00:36:04.703631903+08:00 network connect e2e1...29e2 (container=0fdb...ff37, name=bridge, type=bridge)
2017-01-05T00:36:04.795031609+08:00 container start 0fdb...ff37 (image=alpine:latest, name=test)
\`\`\`

### 按条件过滤事件

以下命令显示了过滤 \`docker event\` 输出的几种不同方法。

\`\`\`console
$ docker events --filter 'event=stop'

2017-01-05T00:40:22.880175420+08:00 container stop 0fdb...ff37 (image=alpine:latest, name=test)
2017-01-05T00:41:17.888104182+08:00 container stop 2a8f...4e78 (image=alpine, name=kickass_brattain)

$ docker events --filter 'image=alpine'

2017-01-05T00:41:55.784240236+08:00 container create d9cd...4d70 (image=alpine, name=happy_meitner)
2017-01-05T00:41:55.913156783+08:00 container start d9cd...4d70 (image=alpine, name=happy_meitner)
[...]
\`\`\`

### 格式化输出

\`\`\`console
$ docker events --filter 'type=container' --format 'Type={{.Type}}  Status={{.Status}}  ID={{.ID}}'

Type=container  Status=create  ID=2ee349dac409e97974ce8d01b70d250b85e0ba8189299c126a87812311951e26
Type=container  Status=attach  ID=2ee349dac409e97974ce8d01b70d250b85e0ba8189299c126a87812311951e26
Type=container  Status=start  ID=2ee349dac409e97974ce8d01b70d250b85e0ba8189299c126a87812311951e26
Type=container  Status=resize  ID=2ee349dac409e97974ce8d01b70d250b85e0ba8189299c126a87812311951e26
Type=container  Status=die  ID=2ee349dac409e97974ce8d01b70d250b85e0ba8189299c126a87812311951e26
Type=container  Status=destroy  ID=2ee349dac409e97974ce8d01b70d250b85e0ba8189299c126a87812311951e26
\`\`\`

#### 格式化为 JSON

要以 JSON 格式列出事件，请使用 \`json\` 指令，它与 \`--format '{{ json . }}'\` 相同。

\`\`\`console
$ docker events --format json

{"status":"create","id":"196016a57679bf42424484918746a9474cd905dd993c4d0f4..
{"status":"attach","id":"196016a57679bf42424484918746a9474cd905dd993c4d0f4..
{"Type":"network","Action":"connect","Actor":{"ID":"1b50a5bf755f6021dfa78e..
{"status":"start","id":"196016a57679bf42424484918746a9474cd905dd993c4d0f42..
{"status":"resize","id":"196016a57679bf42424484918746a9474cd905dd993c4d0f4..
\`\`\`
