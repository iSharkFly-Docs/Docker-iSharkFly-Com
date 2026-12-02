---
title: 基础镜像
description: 了解基础镜像及其创建方法
---

# 基础镜像

所有 Dockerfile 都从基础镜像开始。
基础镜像是您的镜像所扩展的镜像。
它指的是 Dockerfile 中 `FROM` 指令的内容。

```dockerfile
FROM debian
```

对于大多数情况，您不需要创建自己的基础镜像。Docker Hub
包含大量的 Docker 镜像，适合用作构建中的基础镜像。[Docker 官方镜像](/docker-hub/image-library/trusted-content#docker-official-images)
具有清晰的文档，推广最佳实践，并定期更新。
还有 [Docker 认证发布者](/docker-hub/image-library/trusted-content#verified-publisher-images)
镜像，由受信任的发布合作伙伴创建，经过 Docker 验证。

## 创建基础镜像

如果您需要完全控制镜像的内容，可以从您选择的 Linux 发行版创建自己的基础镜像，
或者使用特殊的 `FROM scratch` 基础镜像:

```dockerfile
FROM scratch
```

`scratch` 镜像通常用于创建仅包含应用程序所需内容的最小镜像。
请参阅[使用 scratch 创建最小基础镜像](#create-a-minimal-base-image-using-scratch)。

要创建发行版基础镜像，可以使用根文件系统，将其打包为 `tar` 文件，
并使用 `docker import` 导入到 Docker。创建自己的基础镜像的过程取决于
您想要打包的 Linux 发行版。请参阅[使用 tar 创建完整镜像](#create-a-full-image-using-tar)。

## 使用 scratch 创建最小基础镜像

保留的最小 `scratch` 镜像用作构建容器的起点。使用 `scratch` 镜像
向构建过程发出信号，表明您希望 `Dockerfile` 中的下一个命令成为镜像中的
第一个文件系统层。

虽然 `scratch` 出现在 Docker 的 [Docker Hub 仓库](https://hub.docker.com/_/scratch)中，
但您无法拉取它、运行它或使用名称 `scratch` 标记任何镜像。
相反，您可以在 `Dockerfile` 中引用它。
例如，要使用 `scratch` 创建最小容器:

```dockerfile
# syntax=docker/dockerfile:1
FROM scratch
ADD hello /
CMD ["/hello"]
```

假设在[构建上下文](/build/concepts/context)的根目录中存在一个名为 `hello` 的可执行二进制文件。
您可以使用以下 `docker build` 命令构建此 Docker 镜像:

```console
$ docker build --tag hello .
```

要运行新镜像，请使用 `docker run` 命令:

```console
$ docker run --rm hello
```

只要 `hello` 二进制文件没有任何运行时依赖项，此示例镜像就可以成功执行。
计算机程序往往依赖于运行时环境中存在的某些其他程序或资源。例如:

- 编程语言运行时
- 动态链接的 C 库
- CA 证书

在构建基础镜像或任何镜像时，这是一个需要考虑的重要方面。
这就是为什么使用 `FROM scratch` 创建基础镜像可能很困难，
除了小型、简单的程序之外。另一方面，在镜像中仅包含您需要的内容也很重要，
以减小镜像大小和攻击面。

## 使用 tar 创建完整镜像

通常，从运行您想要打包为基础镜像的发行版的工作机器开始，
尽管对于某些工具（如 Debian 的 [Debootstrap](https://wiki.debian.org/Debootstrap)）
来说这不是必需的，您也可以使用它来构建 Ubuntu 镜像。

例如，要使用 Ubuntu 24.04 的代号 `noble` 创建 Ubuntu 基础镜像，
请运行以下命令。将 `noble` 替换为您想要导入的 Ubuntu 发行版的代号:

```dockerfile
$ sudo debootstrap noble noble > /dev/null
$ sudo tar -C noble -c . | docker import - noble

sha256:81ec9a55a92a5618161f68ae691d092bf14d700129093158297b3d01593f4ee3

$ docker run noble cat /etc/lsb-release

DISTRIB_ID=Ubuntu
DISTRIB_RELEASE=24.04
DISTRIB_CODENAME=noble
DISTRIB_DESCRIPTION="Ubuntu 24.04.2 LTS"
```

在 [Moby GitHub 仓库](https://github.com/moby/moby/blob/master/contrib)中
有更多创建基础镜像的示例脚本。

## 更多资源

有关构建镜像和编写 Dockerfile 的更多信息，请参阅:

* [Dockerfile 参考](/reference/dockerfile)
* [Dockerfile 最佳实践](/build/building/best-practices)
* [Docker 官方镜像](/docker-hub/image-library/trusted-content#docker-official-images)
