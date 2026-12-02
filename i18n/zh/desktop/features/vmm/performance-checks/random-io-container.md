---
title: 测量容器存储上的随机读写
description: 使用 stress-ng 测量容器自己存储上的随机读写吞吐量。
---

# 测量容器存储上的随机读写

此检查对容器自己的存储施加与[共享文件夹中的随机读写](/desktop/features/vmm/performance-checks/random-io-shared)相同的负载。两个工作进程各在随机位置写入 2 GB,并在随机位置读回它,持续 5 秒。它代表容器中写入日志、临时文件和数据同时读取它们的应用程序。

结果是 `stress-ng` 报告的速率。越高越好。读取 `bogo-ops-per-second-real-time` 值。

使用 `stress-ng` 0.21.02,即 Alpine 3.24 安装的版本。其他版本对相同工作的计数方式不同,因此它们的数字不可比较。

有关如何重复检查的信息,请参阅[性能检查](/desktop/features/vmm/performance-checks/)。

## 运行检查

1. 运行测量并打印速率:

   ```console
   $ docker run --rm -w /bench alpine:3.24.1 sh -c '
     apk add -q --no-cache stress-ng && stress-ng --hdd 2 --hdd-bytes 2G --hdd-opts wr-rnd,rd-rnd --timeout 5s --metrics-brief --yaml /tmp/metrics.yaml &&
     grep -E "stressor:|bogo-ops-per-second-real-time:" /tmp/metrics.yaml
   '
   ```

   输出具有这种形状,带有您自己的数字:

   ```text
       - stressor: hdd
         bogo-ops-per-second-real-time: 64821.661549
   ```

2. 检查运行是否有效。该命令必须在没有错误的情况下退出,并且恰好打印一行 `stressor: hdd`。没有需要清理的内容。
