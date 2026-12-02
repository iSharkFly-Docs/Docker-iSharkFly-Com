---
title: 构建缓存失效
description: 深入了解 Docker 构建缓存失效的工作原理详细信息
---

# 构建缓存失效

在构建镜像时,Docker 会逐步执行 Dockerfile 中的指令,按照指定的顺序执行每条指令。对于每条指令,[构建器](/build/builders/)会检查是否可以从构建缓存中重用该指令。

## 一般规则

构建缓存失效的基本规则如下:

- 构建器首先检查基础镜像是否已经缓存。每条后续指令都会与缓存的层进行比较。如果没有缓存的层与指令完全匹配,则缓存失效。

- 在大多数情况下,将 Dockerfile 指令与相应的缓存层进行比较就足够了。但是,某些指令需要额外的检查和说明。

- 对于 `ADD` 和 `COPY` 指令,以及带有绑定挂载的 `RUN` 指令(`RUN --mount=type=bind`),构建器会从文件元数据计算缓存校验和,以确定缓存是否有效。在缓存查找期间,如果任何相关文件的文件元数据已更改,则缓存失效。

  文件的修改时间(`mtime`)在计算缓存校验和时不被考虑。如果只是复制的文件的 `mtime` 发生了变化,缓存不会失效。

- 除了 `ADD` 和 `COPY` 命令之外,缓存检查不会查看容器中的文件来确定缓存匹配。例如,在处理 `RUN apt-get -y update` 命令时,不会检查容器中更新的文件以确定是否存在缓存命中。在这种情况下,仅使用命令字符串本身来查找匹配。

一旦缓存失效,所有后续的 Dockerfile 命令都会生成新镜像,并且不会使用缓存。

如果您的构建包含多个层,并且您希望确保构建缓存可重用,请尽可能将指令从较少更改到更频繁更改进行排序。

## WORKDIR 和 SOURCE_DATE_EPOCH

`WORKDIR` 指令在确定缓存有效性时会考虑 `SOURCE_DATE_EPOCH` 构建参数。在构建之间更改 `SOURCE_DATE_EPOCH` 会使 `WORKDIR` 和所有后续指令的缓存失效。

`SOURCE_DATE_EPOCH` 为构建期间创建的文件设置时间戳。如果您将其设置为动态值(如 Git 提交时间戳),则每次提交时缓存都会失效。这是跟踪构建来源时的预期行为。

对于可重现的构建而不频繁失效缓存,请使用固定时间戳:

```console
$ docker build --build-arg SOURCE_DATE_EPOCH=0 .
```

## RUN 指令

`RUN` 指令的缓存在构建之间不会自动失效。假设您的 Dockerfile 中有一个安装 `curl` 的步骤:

```dockerfile
FROM alpine:3.23 AS install
RUN apk add curl
```

这并不意味着镜像中的 `curl` 版本始终是最新的。一周后重新构建镜像仍然会获得与之前相同的包。要强制重新执行 `RUN` 指令,您可以:

- 确保它之前的层已更改
- 在构建之前使用 [`docker builder prune`](/reference/cli/docker/builder/prune) 清除构建缓存
- 使用 `--no-cache` 或 `--no-cache-filter` 选项

`--no-cache-filter` 选项允许您指定特定的构建阶段来使缓存失效:

```console
$ docker build --no-cache-filter install .
```

## 构建密钥

构建密钥的内容不是构建缓存的一部分。更改密钥的值不会导致缓存失效。

如果您想在更改密钥值后强制缓存失效,可以传递一个带有任意值的构建参数,在更改密钥时也更改该参数。构建参数确实会导致缓存失效。

```dockerfile
FROM alpine
ARG CACHEBUST
RUN --mount=type=secret,id=TOKEN,env=TOKEN \
    some-command ...
```

```console
$ TOKEN="tkn_pat123456" docker build --secret id=TOKEN --build-arg CACHEBUST=1 .
```

密钥的属性(如 ID 和挂载路径)会参与缓存校验和,如果更改会导致缓存失效。
