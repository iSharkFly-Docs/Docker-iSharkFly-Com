---
title: docker container cp
description: 在容器和本地文件系统之间复制文件/文件夹
---

# docker container cp

**描述：** 在容器和本地文件系统之间复制文件/文件夹

**用法：** `docker container cp [OPTIONS] CONTAINER:SRC_PATH DEST_PATH|-
	docker cp [OPTIONS] SRC_PATH|- CONTAINER:DEST_PATH`

**别名：** `docker cp`

## 描述

`docker cp` 实用程序将 `SRC_PATH` 的内容复制到 `DEST_PATH`。您可以从容器的文件系统复制到本地机器，或者反过来，从本地文件系统复制到容器。如果为 `SRC_PATH` 或 `DEST_PATH` 指定了 `-`，您还可以从 `STDIN` 流式传输 tar 归档或流式传输到 `STDOUT`。`CONTAINER` 可以是正在运行或已停止的容器。`SRC_PATH` 或 `DEST_PATH` 可以是文件或目录。

`docker cp` 命令假定容器路径相对于容器的 `/`（根）目录。这意味着提供初始正斜杠是可选的；该命令将 `compassionate_darwin:/tmp/foo/myfile.txt` 和 `compassionate_darwin:tmp/foo/myfile.txt` 视为相同。本地机器路径可以是绝对值或相对值。该命令将本地机器的相对路径解释为相对于运行 `docker cp` 的当前工作目录。

`cp` 命令的行为类似于 Unix `cp -a` 命令，因为目录被递归复制，并且权限尽可能保留。所有权设置为目标处的用户和主组。例如，复制到容器的文件是使用根用户的 `UID:GID` 创建的。复制到本地机器的文件是使用调用 `docker cp` 命令的用户的 `UID:GID` 创建的。但是，如果您指定 `-a` 选项，`docker cp` 会将所有权设置为源处的用户和主组。如果您指定 `-L` 选项，`docker cp` 会跟随 `SRC_PATH` 中的任何符号链接。如果 `DEST_PATH` 的父目录不存在，`docker cp` 不会创建它们。

假设路径分隔符为 `/`，第一个参数为 `SRC_PATH`，第二个参数为 `DEST_PATH`，则行为如下：

- `SRC_PATH` 指定文件
    - `DEST_PATH` 不存在
        - 文件保存到在 `DEST_PATH` 处创建的文件
    - `DEST_PATH` 不存在并以 `/` 结尾
        - 错误条件：目标目录必须存在。
    - `DEST_PATH` 存在且是文件
        - 目标被源文件的内容覆盖
    - `DEST_PATH` 存在且是目录
        - 文件使用来自 `SRC_PATH` 的基本名称复制到此目录中
- `SRC_PATH` 指定目录
    - `DEST_PATH` 不存在
        - `DEST_PATH` 被创建为目录，源目录的*内容*被复制到此目录中
    - `DEST_PATH` 存在且是文件
        - 错误条件：无法将目录复制到文件
    - `DEST_PATH` 存在且是目录
        - `SRC_PATH` 不以 `/.` 结尾（即：_斜杠_后跟_点_）
            - 源目录被复制到此目录中
        - `SRC_PATH` 以 `/.` 结尾（即：_斜杠_后跟_点_）
            - 源目录的*内容*被复制到此目录中

该命令要求 `SRC_PATH` 和 `DEST_PATH` 根据上述规则存在。如果 `SRC_PATH` 是本地的并且是符号链接，则默认情况下复制符号链接而不是目标。要复制链接目标而不是链接，请指定 `-L` 选项。

冒号（`:`）用作 `CONTAINER` 与其路径之间的分隔符。在指定本地机器上的 `SRC_PATH` 或 `DEST_PATH` 的路径时，您也可以使用 `:`，例如 `file:name.txt`。如果您在本地机器路径中使用 `:`，则必须使用相对或绝对路径明确，例如：

    `/path/to/file:name.txt` 或 `./file:name.txt`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--archive` |  | 归档模式（复制所有 uid/gid 信息） |
| `-L`, `--follow-link` |  | 始终跟随 SRC_PATH 中的符号链接 |
| `-q`, `--quiet` |  | 在复制期间禁止进度输出。如果没有连接终端，则自动禁止进度输出 |

## 示例

将本地文件复制到容器中

```console
$ docker cp ./some_file CONTAINER:/work
```

从容器复制文件到本地路径

```console
$ docker cp CONTAINER:/var/logs/ /tmp/app_logs
```

将文件从容器复制到标准输出。注意 `cp` 命令产生 tar 流

```console
$ docker cp CONTAINER:/var/logs/app.log - | tar x -O | grep "ERROR"
```

### 特殊情况

无法复制某些系统文件，例如 `/proc`、`/sys`、`/dev`、[tmpfs](/reference/cli/docker/container/run#tmpfs) 下的资源以及用户在容器中创建的挂载。但是，您仍然可以通过在 `docker exec` 中手动运行 `tar` 来复制此类文件。以下两个示例以不同的方式做同样的事情（考虑 `SRC_PATH` 和 `DEST_PATH` 是目录）：

```console
$ docker exec CONTAINER tar Ccf $(dirname SRC_PATH) - $(basename SRC_PATH) | tar Cxf DEST_PATH -
```

```console
$ tar Ccf $(dirname SRC_PATH) - $(basename SRC_PATH) | docker exec -i CONTAINER tar Cxf DEST_PATH -
```

使用 `-` 作为 `SRC_PATH` 将 `STDIN` 的内容流式传输为 tar 归档。该命令将 tar 的内容提取到容器文件系统中的 `DEST_PATH`。在这种情况下，`DEST_PATH` 必须指定目录。使用 `-` 作为 `DEST_PATH` 将资源的内容作为 tar 归档流式传输到 `STDOUT`。
