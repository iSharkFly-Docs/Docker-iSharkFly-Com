---
title: docker image push
description: 将镜像上传到仓库
---

# docker image push

**描述：** 将镜像上传到仓库

**用法：** `docker image push [OPTIONS] NAME[:TAG]`

**别名：** `docker push`

## 描述

使用 `docker image push` 将您的镜像共享到 [Docker Hub](https://hub.docker.com) 仓库或自托管仓库。

有关有效镜像和标签名称的更多信息，请参阅 [`docker image tag`](/reference/cli/docker/image/tag) 参考。

终止 `docker image push` 进程，例如在终端中运行时按 `CTRL-c`，会终止推送操作。

docker push 期间会显示进度条，显示未压缩的大小。推送之前将压缩实际数据量，因此上传的大小不会反映在进度条中。

仓库凭据由 [docker login](/reference/cli/docker/login) 管理。

### 并发上传

默认情况下，Docker 守护进程一次推送镜像的五层。如果您的带宽连接较低，这可能会导致超时问题，您可能希望通过 `--max-concurrent-uploads` 守护进程选项降低此值。有关更多详细信息，请参阅[守护进程文档](/reference/cli/dockerd)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-a`, `--all-tags` |  | 将镜像的所有标签推送到仓库 |
| `--platform` |  | API 1.46+ 将平台特定的清单作为单平台镜像推送到仓库。<br>不会推送镜像索引，这意味着不会保留其他清单，包括证明。<br>'os[/arch[/variant]]': 明确的平台（例如 linux/amd64） |
| `-q`, `--quiet` |  | 抑制详细输出 |

## 示例

### 推送新镜像到仓库

首先通过查找容器 ID（使用 [`docker container ls`](/reference/cli/docker/container/ls)）保存新镜像，然后将其提交到新镜像名称。请注意，命名镜像时仅允许 `a-z0-9-_.`：

```console
$ docker container commit c16378f943fe rhel-httpd:latest
```

现在，使用镜像 ID 将镜像推送到仓库。在此示例中，仓库位于名为 `registry-host` 的主机上，并侦听端口 `5000`。为此，使用主机名或 IP 地址以及仓库的端口标记镜像：

```console
$ docker image tag rhel-httpd:latest registry-host:5000/myadmin/rhel-httpd:latest

$ docker image push registry-host:5000/myadmin/rhel-httpd:latest
```

通过运行以下命令检查这是否有效：

```console
$ docker image ls
```

您应该看到列出的 `rhel-httpd` 和 `registry-host:5000/myadmin/rhel-httpd`。

### 推送镜像的所有标签（-a, --all-tags） {#all-tags}

使用 `-a`（或 `--all-tags`）选项推送本地镜像的所有标签。

以下示例为镜像创建多个标签，并将所有这些标签推送到 Docker Hub。


```console
$ docker image tag myimage registry-host:5000/myname/myimage:latest
$ docker image tag myimage registry-host:5000/myname/myimage:v1.0.1
$ docker image tag myimage registry-host:5000/myname/myimage:v1.0
$ docker image tag myimage registry-host:5000/myname/myimage:v1
```

镜像现在在多个名称下标记：

```console
$ docker image ls

REPOSITORY                          TAG        IMAGE ID       CREATED      SIZE
myimage                             latest     6d5fcfe5ff17   2 hours ago  1.22MB
registry-host:5000/myname/myimage   latest     6d5fcfe5ff17   2 hours ago  1.22MB
registry-host:5000/myname/myimage   v1         6d5fcfe5ff17   2 hours ago  1.22MB
registry-host:5000/myname/myimage   v1.0       6d5fcfe5ff17   2 hours ago  1.22MB
registry-host:5000/myname/myimage   v1.0.1     6d5fcfe5ff17   2 hours ago  1.22MB
```

使用 `--all-tags` 选项推送时，`registry-host:5000/myname/myimage` 镜像的所有标签都会被推送：


```console
$ docker image push --all-tags registry-host:5000/myname/myimage

The push refers to repository [registry-host:5000/myname/myimage]
195be5f8be1d: Pushed
latest: digest: sha256:edafc0a0fb057813850d1ba44014914ca02d671ae247107ca70c94db686e7de6 size: 4527
195be5f8be1d: Layer already exists
v1: digest: sha256:edafc0a0fb057813850d1ba44014914ca02d671ae247107ca70c94db686e7de6 size: 4527
195be5f8be1d: Layer already exists
v1.0: digest: sha256:edafc0a0fb057813850d1ba44014914ca02d671ae247107ca70c94db686e7de6 size: 4527
195be5f8be1d: Layer already exists
v1.0.1: digest: sha256:edafc0a0fb057813850d1ba44014914ca02d671ae247107ca70c94db686e7de6 size: 4527
```
