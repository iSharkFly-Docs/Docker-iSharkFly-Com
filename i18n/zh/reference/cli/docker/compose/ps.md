---
title: docker compose ps
description: 列出容器
---

# docker compose ps

**描述：** 列出容器

**用法：** `docker compose ps [OPTIONS] [SERVICE...]`

## 描述

列出 Compose 项目的容器，显示当前状态和暴露的端口。

```console
$ docker compose ps
NAME            IMAGE     COMMAND           SERVICE    CREATED         STATUS          PORTS
example-foo-1   alpine    "/entrypoint.…"   foo        4 seconds ago   Up 2 seconds    0.0.0.0:8080->80/tcp
```

默认情况下，只显示运行中的容器。可以使用 `--all` 标志来包含已停止的容器。

```console
$ docker compose ps --all
NAME            IMAGE     COMMAND           SERVICE    CREATED         STATUS          PORTS
example-foo-1   alpine    "/entrypoint.…"   foo        4 seconds ago   Up 2 seconds    0.0.0.0:8080->80/tcp
example-bar-1   alpine    "/entrypoint.…"   bar        4 seconds ago   exited (0)
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all` |  | 显示所有已停止的容器（包括由 run 命令创建的容器） |
| `--filter` |  | 按属性过滤服务（支持的过滤器：status） |
| `--format` |  | 使用自定义模板格式化输出：<br>'table'：以表格格式打印输出，带列标题（默认）<br>'table TEMPLATE'：使用给定的 Go 模板以表格格式打印输出<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `--no-trunc` |  | 不截断输出 |
| `--orphans` | `true` | 包含孤立服务（未由项目声明的服务） |
| `-q`, `--quiet` |  | 只显示 ID |
| `--services` |  | 显示服务 |
| `--status` |  | 按状态过滤服务。值：[paused \| restarting \| removing \| running \| dead \| created \| exited] |

## 示例

### 格式化输出（--format）{#format}

默认情况下，`docker compose ps` 命令使用表格（"pretty"）格式显示容器。
`--format` 标志允许您为输出指定其他展示方式。目前支持的选项有 `pretty`（默认）
和 `json`，它以 JSON Lines 格式输出容器信息（每行一个 JSON 对象），
与 `docker ps --format json` 的输出对齐：

```console
$ docker compose ps --format json
{"ID":"1553b0236cf4d2715845f053a4ee97042c4f9a2ef655731ee34f1f7940eaa41a","Name":"example-bar-1","Command":"/docker-entrypoint.sh nginx -g 'daemon off;'","Project":"example","Service":"bar","State":"exited","Health":"","ExitCode":0,"Publishers":null}
{"ID":"f02a4efaabb67416e1ff127d51c4b5578634a0ad5743bd65225ff7d1909a3fa0","Name":"example-foo-1","Command":"/docker-entrypoint.sh nginx -g 'daemon off;'","Project":"example","Service":"foo","State":"running","Health":"","ExitCode":0,"Publishers":[{"URL":"0.0.0.0","TargetPort":80,"PublishedPort":8080,"Protocol":"tcp"}]}
```

JSON 输出允许您在其他工具中使用这些信息进行进一步处理，例如，
使用 [`jq` 实用程序](https://stedolan.github.io/jq/) 美化打印每个对象：

```console
$ docker compose ps --format json | jq .
{
  "ID": "1553b0236cf4d2715845f053a4ee97042c4f9a2ef655731ee34f1f7940eaa41a",
  "Name": "example-bar-1",
  "Command": "/docker-entrypoint.sh nginx -g 'daemon off;'",
  "Project": "example",
  "Service": "bar",
  "State": "exited",
  "Health": "",
  "ExitCode": 0,
  "Publishers": null
}
{
  "ID": "f02a4efaabb67416e1ff127d51c4b5578634a0ad5743bd65225ff7d1909a3fa0",
  "Name": "example-foo-1",
  "Command": "/docker-entrypoint.sh nginx -g 'daemon off;'",
  "Project": "example",
  "Service": "foo",
  "State": "running",
  "Health": "",
  "ExitCode": 0,
  "Publishers": [
    {
      "URL": "0.0.0.0",
      "TargetPort": 80,
      "PublishedPort": 8080,
      "Protocol": "tcp"
    }
  ]
}
```

### 按状态过滤容器（--status）{#status}

使用 `--status` 标志按状态过滤容器列表。例如，
只显示正在运行的容器或只显示已退出的容器：

```console
$ docker compose ps --status=running
NAME            IMAGE     COMMAND           SERVICE    CREATED         STATUS          PORTS
example-foo-1   alpine    "/entrypoint.…"   foo        4 seconds ago   Up 2 seconds    0.0.0.0:8080->80/tcp

$ docker compose ps --status=exited
NAME            IMAGE     COMMAND           SERVICE    CREATED         STATUS          PORTS
example-bar-1   alpine    "/entrypoint.…"   bar        4 seconds ago   exited (0)
```

### 按状态过滤容器（--filter）{#filter}

[`--status` 标志](#status)是 `--filter status=<status>` 标志的便捷简写。
下面的示例与上一节中的示例等效，这次使用 `--filter` 标志：

```console
$ docker compose ps --filter status=running
NAME            IMAGE     COMMAND           SERVICE    CREATED         STATUS          PORTS
example-foo-1   alpine    "/entrypoint.…"   foo        4 seconds ago   Up 2 seconds    0.0.0.0:8080->80/tcp
```

`docker compose ps` 命令目前只支持 `--filter status=<status>` 选项，
但将来可能会添加额外的过滤选项。
