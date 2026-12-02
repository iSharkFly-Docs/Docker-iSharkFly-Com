---
title: 计时镜像构建的每步成本
description: 通过计时单行构建和 20 步构建来测量每个 Dockerfile 指令的固定成本。
---

# 计时镜像构建的每步成本

每个 Dockerfile 指令都会使构建器启动一个容器、运行一个命令并将结果保存为一个层。此检查通过计时两次构建并相减来测量每个指令的固定成本:

```text
(20 步构建 - 单行构建) / 20
```

第一次构建是单行 `FROM`。其持续时间是启动构建器、准备基础镜像和写入镜像的固定成本。第二次构建添加了 20 条指令,每条都写入一个小文件。从第二个持续时间中减去第一个持续时间并除以 20,可以去除固定成本。

两次构建都从空的构建缓存开始。每个持续时间是您机器上 `docker build` 命令的实际运行时间。每对构建产生一个结果。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

> [!WARNING]
>
> 此检查运行 `docker buildx prune --all --force`,这将删除您的整个本地构建缓存。如果您需要该缓存,请不要在该机器上运行它。

## 设置

```console
$ mkdir -p ~/perfcheck/twenty-steps && cd ~/perfcheck/twenty-steps

$ printf 'FROM alpine:3.24\n' > Dockerfile.baseline

$ printf 'FROM alpine:3.24\n' > Dockerfile.twentysteps
$ i=1
$ while [ "$i" -le 20 ]; do
  printf 'RUN mkdir -p /steps && printf "%02d" > /steps/%02d\n' "$i" "$i" >> Dockerfile.twentysteps
  i=$((i + 1))
done

$ printf 'Dockerfile.baseline\nDockerfile.twentysteps\n.dockerignore\n' > .dockerignore

$ docker pull alpine:3.24
```

拉取基础镜像可以将其下载排除在两次计时构建之外。保持在此目录中以进行运行。

确认 `Dockerfile.twentysteps` 恰好有 20 行 `RUN`:

```console
$ grep -c '^RUN ' Dockerfile.twentysteps
20
```

## 运行检查

1. 删除之前的镜像并清空构建缓存。此步骤不计时。在第一次运行时,删除会报告 `No such image`。这是预期的。

   ```console
   $ docker image rm --force perfcheck/twenty-baseline:current perfcheck/twenty-steps:current
   $ docker buildx prune --all --force
   ```

2. 计时单行构建:

   ```console
   $ time docker build --pull=false --progress=plain \
     -f Dockerfile.baseline -t perfcheck/twenty-baseline:current .
   ```

3. 删除该镜像并再次清空构建缓存,以便第二次构建也从零开始。此步骤不计时。

   ```console
   $ docker image rm --force perfcheck/twenty-baseline:current
   $ docker buildx prune --all --force
   ```

4. 计时 20 步构建:

   ```console
   $ time docker build --pull=false --progress=plain \
     -f Dockerfile.twentysteps -t perfcheck/twenty-steps:current .
   ```

5. 检查运行是否有效,然后清理:

   ```console
   $ docker image inspect --format '{{.Id}}' perfcheck/twenty-steps:current
   $ docker image rm --force perfcheck/twenty-steps:current
   ```

6. 以毫秒为单位计算结果:

   ```text
   (步骤 4 持续时间 - 步骤 2 持续时间) / 20
   ```

   负结果意味着出现了问题,最常见的情况是基础镜像在计时构建期间下载。

为每对构建计算一次结果。不要对多次构建求平均值然后除一次。
