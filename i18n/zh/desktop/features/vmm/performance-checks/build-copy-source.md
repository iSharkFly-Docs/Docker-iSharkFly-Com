---
title: 计时复制大型源代码树的镜像构建
description: 测量 docker build 发送和复制 589 MB 源代码树到镜像所需的时间。
---

# 计时复制大型源代码树的镜像构建

大多数 `docker build` 运行开始时会将源目录发送到构建器并将其复制到镜像中。此检查仅测量该步骤:一个完整内容为 589 MB 源代码树的镜像,不包含编译器和软件包下载。

结果是在您的机器上从空的构建缓存开始,单个 `docker build` 命令的实际运行时间。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

> [!WARNING]
>
> 步骤 3 运行 `docker buildx prune --all --force`,这将删除您的整个本地构建缓存。之后在该机器上的每次构建都将从头开始。如果您需要该缓存,请不要在该机器上运行此检查。

## 获取源代码

```console
$ mkdir -p ~/perfcheck/copy-build && cd ~/perfcheck/copy-build

$ git init --bare -q posthog-mirror.git
$ git -C posthog-mirror.git remote add origin https://github.com/PostHog/posthog.git
$ git -C posthog-mirror.git fetch -q --depth=1 origin 4fa8e10ae2e988fd64ce93c8408856100af16c4f
$ git -C posthog-mirror.git update-ref refs/heads/pinned FETCH_HEAD

$ git -C posthog-mirror.git rev-parse refs/heads/pinned
4fa8e10ae2e988fd64ce93c8408856100af16c4f
```

## 运行检查

1. 创建一个新的检出。此步骤不计时。

   ```console
   $ rm -rf fixture && mkdir fixture
   $ git clone -q --no-local --no-checkout posthog-mirror.git fixture/repo
   $ git -C fixture/repo checkout -q --detach 4fa8e10ae2e988fd64ce93c8408856100af16c4f
   ```

2. 将构建文件写入检出目录。`FROM scratch` 意味着镜像没有基础层要获取,因此构建不使用网络。`.dockerignore` 文件将 Git 的数据排除在构建上下文之外。

   ```console
   $ cd fixture/repo
   $ printf 'FROM scratch\nCOPY . /src\n' > Dockerfile.copy
   $ printf '.git\nDockerfile.copy\n.dockerignore\n' > .dockerignore
   ```

3. 删除之前的镜像并清空构建缓存。此步骤不计时。在第一次运行时,镜像删除会报告 `No such image`。这是预期的。

   ```console
   $ docker image rm --force perfcheck/posthog-copy:current
   $ docker buildx prune --all --force
   ```

4. 运行计时命令:

   ```console
   $ time docker build --pull=false --progress=plain \
     -f Dockerfile.copy -t perfcheck/posthog-copy:current .
   ```

   记录已用时间。

5. 检查运行是否有效。镜像必须存在:

   ```console
   $ docker image inspect --format '{{.Id}}' perfcheck/posthog-copy:current
   ```

6. 清理。删除 589 MB 的镜像,以免对磁盘造成压力并影响后续测量。

   ```console
   $ docker image rm --force perfcheck/posthog-copy:current
   $ cd ../..
   $ rm -rf fixture
   ```

报告引擎是否使用 containerd 镜像存储以及您的结果。这两种镜像存储以不同的方式写入镜像,这会影响此检查。
