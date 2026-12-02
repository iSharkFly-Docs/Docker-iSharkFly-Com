---
title: 计时容器中大文件的随机写入
description: 测量在容器自己的存储上对 512 MB 文件进行 25000 次随机 4 KB 写入所需的时间。
---

# 计时容器中大文件的随机写入

容器内的数据库或缓存以不特定顺序更新其文件的小片段。此检查使用 `fio` 在容器自己存储上的 512 MB 文件中的随机位置进行 25000 次每次 4 KB 的写入。写入不会一次一个地强制刷入磁盘,这与大多数应用程序的写入方式相匹配。

结果是您机器上单个 `docker run` 命令的实际运行时间,包括 `fio` 创建文件所需的时间。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 设置

```console
$ mkdir -p ~/perfcheck/randwrite-container && cd ~/perfcheck/randwrite-container

$ printf 'FROM alpine:3.24.1\nRUN apk add --no-cache fio=~3.41\n' | docker build -t perfcheck/fio:3.41 -

$ docker run --rm perfcheck/fio:3.41 fio --version
fio-3.41
```

## 运行检查

1. 运行计时命令:

   ```console
   $ time docker run --rm perfcheck/fio:3.41 \
     fio --name=randwrite --filename=/tmp/test.img --rw=randwrite --bs=4k \
         --ioengine=psync --number_ios=25000 --size=512M --invalidate=1
   ```

   记录已用时间。

2. 检查运行是否有效。`issued rwts:` 行必须以 `total=0,25000,0` 开头:没有读取,25000 次写入。Docker 在容器退出时删除容器及其文件,因此没有需要清理的内容。
