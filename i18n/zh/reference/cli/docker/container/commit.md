---
title: docker container commit
description: 从容器的更改创建新镜像
---

# docker container commit

**描述：** 从容器的更改创建新镜像

**用法：** `docker container commit [OPTIONS] CONTAINER [REPOSITORY[:TAG]]`

**别名：** `docker commit`

## 描述

将容器的文件更改或设置提交到新镜像可能很有用。这使您可以通过运行交互式 shell 来调试容器，或将工作数据集导出到另一台服务器。

提交不包括挂载的卷中包含的任何数据。

默认情况下，在提交镜像时，正在提交的容器及其进程将被暂停。这减少了在创建提交的过程中遇到数据损坏的可能性。如果不希望出现这种行为，请将 `--pause` 选项设置为 false。

`--change` 选项将对创建的镜像应用 `Dockerfile` 指令。支持的 `Dockerfile` 指令：
`CMD`|`ENTRYPOINT`|`ENV`|`EXPOSE`|`LABEL`|`ONBUILD`|`USER`|`VOLUME`|`WORKDIR`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--author` |  | 作者（例如，`John Hannibal Smith <hannibal@a-team.com>`） |
| `-c`, `--change` |  | 对创建的镜像应用 Dockerfile 指令 |
| `-m`, `--message` |  | 提交消息 |
| `--no-pause` |  | 在提交期间禁用暂停容器 |

## 示例

### 提交容器

```console
$ docker ps

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS              NAMES
c3f279d17e0a        ubuntu:24.04        /bin/bash           7 days ago          Up 25 hours                            desperate_dubinsky
197387f1b436        ubuntu:24.04        /bin/bash           7 days ago          Up 25 hours                            focused_hamilton

$ docker commit c3f279d17e0a  svendowideit/testimage:version3

f5283438590d

$ docker images

REPOSITORY                        TAG                 ID                  CREATED             SIZE
svendowideit/testimage            version3            f5283438590d        16 seconds ago      335.7 MB
```

### 使用新配置提交容器 (--change) {#change}

```console
$ docker ps

CONTAINER ID       IMAGE               COMMAND             CREATED             STATUS              PORTS              NAMES
c3f279d17e0a       ubuntu:24.04        /bin/bash           7 days ago          Up 25 hours                            desperate_dubinsky
197387f1b436       ubuntu:24.04        /bin/bash           7 days ago          Up 25 hours                            focused_hamilton

$ docker inspect -f "{{ .Config.Env }}" c3f279d17e0a

[HOME=/ PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin]

$ docker commit --change "ENV DEBUG=true" c3f279d17e0a  svendowideit/testimage:version3

f5283438590d

$ docker inspect -f "{{ .Config.Env }}" f5283438590d

[HOME=/ PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin DEBUG=true]
```

### 使用新的 `CMD` 和 `EXPOSE` 指令提交容器

```console
$ docker ps

CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS              NAMES
c3f279d17e0a        ubuntu:24.04        /bin/bash           7 days ago          Up 25 hours                            desperate_dubinsky
197387f1b436        ubuntu:24.04        /bin/bash           7 days ago          Up 25 hours                            focused_hamilton

$ docker commit --change='CMD ["apachectl", "-DFOREGROUND"]' -c "EXPOSE 80" c3f279d17e0a  svendowideit/testimage:version4

f5283438590d

$ docker run -d svendowideit/testimage:version4

89373736e2e7f00bc149bd783073ac43d0507da250e999f3f1036e0db60817c0

$ docker ps

CONTAINER ID        IMAGE               COMMAND                 CREATED             STATUS              PORTS              NAMES
89373736e2e7        testimage:version4  "apachectl -DFOREGROU"  3 seconds ago       Up 2 seconds        80/tcp             distracted_fermat
c3f279d17e0a        ubuntu:24.04        /bin/bash               7 days ago          Up 25 hours                            desperate_dubinsky
197387f1b436        ubuntu:24.04        /bin/bash               7 days ago          Up 25 hours                            focused_hamilton
```
