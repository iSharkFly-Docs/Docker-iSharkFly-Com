---
title: 计时共享文件夹中的多个小文件操作
description: 测量在从您机器共享的文件夹中创建、统计、读取和删除 10000 个小文件所需的时间。
---

# 计时共享文件夹中的多个小文件操作

在项目文件夹中安装依赖项、解压存档或运行代码生成器会通过引擎的文件共享创建、检查、读取和删除许多小文件。此检查在从您机器共享的文件夹上分四个步骤执行相同操作:

1. 创建 10000 个单行文件。
2. 查找每个文件的大小。
3. 读取每个文件。
4. 删除每个文件。

每个步骤都在其自己的短期容器中运行,文件夹作为 `-v "$PWD:/bind"` 共享。结果是您机器上所有四个 `docker run` 命令的实际运行时间,包括容器启动。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 设置

拉取镜像,以便其下载不计入计时:

```console
$ mkdir -p ~/perfcheck/small-files && cd ~/perfcheck/small-files

$ docker pull alpine:3.24.1
```

## 运行检查

1. 从空的共享文件夹开始。此步骤不计时。

   ```console
   $ rm -rf shared && mkdir shared && cd shared
   ```

2. 运行计时命令:

   ```console
   $ time (
     docker run --rm -v "$PWD:/bind" alpine:3.24.1 sh -c 'cd /bind && i=1; while [ $i -le 10000 ]; do echo $i > f$i; i=$((i+1)); done' &&
     docker run --rm -v "$PWD:/bind" alpine:3.24.1 sh -c 'find /bind -type f -exec stat -c "%s" {} + > /dev/null' &&
     docker run --rm -v "$PWD:/bind" alpine:3.24.1 sh -c 'find /bind -type f -exec cat {} + > /dev/null' &&
     docker run --rm -v "$PWD:/bind" alpine:3.24.1 sh -c 'find /bind -type f -delete'
   )
   ```

   记录已用时间。

3. 检查运行是否有效。计时块必须完成且没有错误,并且最后一步必须删除每个文件:

   ```console
   $ ls -A | wc -l
   0
   ```

4. 清理:

   ```console
   $ cd ..
   $ rm -rf shared
   ```
