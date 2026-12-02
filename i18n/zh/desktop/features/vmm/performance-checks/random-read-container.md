---
title: 计时容器中大文件的随机读取
description: 测量在容器自己的存储上对 1 GB 文件进行 25000 次随机 4 KB 读取所需的时间。
---

# 计时容器中大文件的随机读取

此检查进行与[共享文件夹中的随机读取](/desktop/features/vmm/performance-checks/random-read-shared)相同的随机读取,但在容器自己的存储上进行。它代表将数据保存在容器内的数据库或缓存。`fio` 写入一个 1 GB 的文件,然后在随机位置进行 25000 次每次 4 KB 的读取。

写入文件是计时命令的一部分,就像发布的数字一样。结果是您机器上单个 `docker run` 命令的实际运行时间。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 设置

```console
$ mkdir -p ~/perfcheck/randread-container && cd ~/perfcheck/randread-container

$ printf 'FROM alpine:3.24.1\nRUN apk add --no-cache fio=~3.41\n' | docker build -t perfcheck/fio:3.41 -

$ docker run --rm perfcheck/fio:3.41 fio --version
fio-3.41
```

## 运行检查

1. 运行计时命令:

   ```console
   $ time docker run --rm perfcheck/fio:3.41 \
     fio --name=randread --filename=/tmp/test.img --rw=randread --bs=4k \
         --ioengine=psync --number_ios=25000 --size=1G --invalidate=1
   ```

   记录已用时间。

2. 检查运行是否有效。`issued rwts:` 行必须以 `total=25000,0,0` 开头。Docker 在容器退出时删除容器及其文件,因此没有需要清理的内容。
