---
title: 测量共享文件夹中的随机读写
description: 使用 stress-ng 测量从您机器共享的文件夹上的随机读写吞吐量。
---

# 测量共享文件夹中的随机读写

在源代码树上工作的构建或测试运行会同时读取和写入其文件。此检查对从您机器共享的文件夹施加该负载。两个工作进程各在随机位置写入 2 GB,并在随机位置读回它,持续 5 秒,使用 `stress-ng`。

结果是速率,而不是持续时间。`stress-ng` 计算它在 5 秒内完成的操作。越高越好。读取 `bogo-ops-per-second-real-time` 值。

使用 `stress-ng` 0.21.02,即 Alpine 3.24 安装的版本。其他版本对相同工作的计数方式不同,因此它们的数字不可比较。在容器内安装该工具不会影响结果,因为 `stress-ng` 仅测量其自己的 5 秒。

有关如何重复检查的信息,请参阅[性能检查](/desktop/features/vmm/performance-checks/)。

> [!NOTE]
> 此检查在使用 gRPC-FUSE 文件共享的 Docker Desktop 上失败,因为该实现不允许程序查看它已删除的文件。请使用 VirtioFS。

## 运行检查

1. 从空的共享文件夹开始:

   ```console
   $ mkdir -p ~/perfcheck/stress-shared && cd ~/perfcheck/stress-shared
   $ rm -rf shared && mkdir shared
   ```

2. 运行测量并打印速率:

   ```console
   $ docker run --rm -v "$PWD/shared:/bench" -w /bench alpine:3.24.1 sh -c '
     apk add -q --no-cache stress-ng && stress-ng --hdd 2 --hdd-bytes 2G --hdd-opts wr-rnd,rd-rnd --timeout 5s --metrics-brief --yaml /tmp/metrics.yaml &&
     grep -E "stressor:|bogo-ops-per-second-real-time:" /tmp/metrics.yaml
   '
   ```

   输出具有这种形状,带有您自己的数字:

   ```text
       - stressor: hdd
         bogo-ops-per-second-real-time: 64821.661549
   ```

3. 检查运行是否有效。该命令必须在没有错误的情况下退出,并且恰好打印一行 `stressor: hdd`。

4. 清理:

   ```console
   $ rm -rf shared
   ```

## 无效的结果

- 除 0.21.02 之外的任何 `stress-ng`。
- 使用 gRPC-FUSE 文件共享的 Docker Desktop。此检查在那里失败,因为该文件共享不允许程序查看它已删除的文件。请使用 VirtioFS。
