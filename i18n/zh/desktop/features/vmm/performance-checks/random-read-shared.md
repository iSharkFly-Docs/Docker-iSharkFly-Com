---
title: 计时共享文件夹中大文件的随机读取
description: 测量在从您机器共享的文件夹上对 1 GB 文件进行 25000 次随机 4 KB 读取所需的时间。
---

# 计时共享文件夹中大文件的随机读取

项目文件夹中的数据库、搜索索引或缓存以不特定顺序读取大文件的小片段。此检查通过引擎的文件共享来测量这一点。它使用 `fio` 在从您机器共享的 1 GB 文件中的随机位置进行 25000 次每次 4 KB 的读取。

您在计时开始之前写入文件,因此仅测量读取。结果是您机器上单个 `docker run` 命令的实际运行时间。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 设置

构建一个固定 `fio` 的镜像,以便安装不计入计时:

```console
$ mkdir -p ~/perfcheck/randread-shared && cd ~/perfcheck/randread-shared

$ printf 'FROM alpine:3.24.1\nRUN apk add --no-cache fio=~3.41\n' | docker build -t perfcheck/fio:3.41 -

$ docker run --rm perfcheck/fio:3.41 fio --version
fio-3.41
```

## 运行检查

1. 将一个新的 1 GB 文件写入空的共享文件夹。此步骤不计时。

   ```console
   $ rm -rf shared && mkdir shared && cd shared
   $ docker run --rm -v "$PWD:/work" -w /work alpine:3.24.1 \
     sh -c 'dd if=/dev/zero of=test.img bs=1M count=1024 conv=fsync'
   ```

2. 运行计时命令:

   ```console
   $ time docker run --rm -v "$PWD:/work" -w /work perfcheck/fio:3.41 \
     fio --name=randread --filename=test.img --rw=randread --bs=4k \
         --ioengine=psync --number_ios=25000 --invalidate=1
   ```

   记录已用时间。

3. 检查运行是否有效。在 `fio` 摘要中,`issued rwts:` 行必须以 `total=25000,0,0` 开头:25000 次读取,没有写入。

4. 清理:

   ```console
   $ cd ..
   $ rm -rf shared
   ```
