---
title: 计时共享仓库中的首次 git status
description: 测量在从您机器共享的大型仓库的容器中首次执行 git status 所需的时间。
---

# 计时共享仓库中的首次 git status

此检查测量容器内的首次 `git status`,在从您的机器共享的新创建的 PostHog 检出上进行。检出包含约 47000 个文件,大小为 589 MB。结果是容器内单个 `git status` 命令的持续时间(以毫秒为单位)。在计时命令之前,没有任何内容通过容器读取文件。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 获取源代码

下载固定提交一次。

```console
$ mkdir -p ~/perfcheck/git-status && cd ~/perfcheck/git-status

$ git init --bare -q posthog-mirror.git
$ git -C posthog-mirror.git remote add origin https://github.com/PostHog/posthog.git
$ git -C posthog-mirror.git fetch -q --depth=1 origin 4fa8e10ae2e988fd64ce93c8408856100af16c4f
$ git -C posthog-mirror.git update-ref refs/heads/pinned FETCH_HEAD
```

确认提交:

```console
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

2. 等待,然后在您的机器上刷新 Git 索引。如果文件具有与索引相同的时间戳,Git 会重新读取其内容,这会改变检查测量的内容。

   ```console
   $ sleep 2
   $ (cd fixture/repo && git update-index --really-refresh)
   ```

3. 启动一个共享检出的容器,并安装 Git。这两个命令都不会读取检出。

   ```console
   $ docker run -d --rm --name perfcheck-git-status \
     -v "$PWD/fixture/repo:/work" -w /work \
     alpine:3.24.1 sleep infinity

   $ docker exec perfcheck-git-status apk add --no-cache git=~2.54.0 coreutils
   ```

4. 确认固定版本,因为不同的 Git 版本执行不同的工作量:

   ```console
   $ docker exec perfcheck-git-status git --version
   git version 2.54.0
   ```

5. 运行计时命令。`-c` 选项关闭 Git 的可选加速功能,这样您的全局 Git 配置就不会改变结果。

   ```console
   $ docker exec perfcheck-git-status sh -c '
     set -e
     start=$(date +%s%3N)
     git -c safe.directory=/work \
         -c core.preloadindex=true \
         -c core.fsmonitor=false \
         -c core.untrackedCache=false \
         status --porcelain=v1 --untracked-files=all > /tmp/status.out
     end=$(date +%s%3N)
     printf "git_status_ms=%s\n" "$((end - start))"
     if [ -s /tmp/status.out ]; then echo "INVALID: the checkout is not clean"; fi
   '
   ```

   `git_status_ms` 的值就是结果。

6. 检查运行是否有效。该命令必须在没有错误的情况下退出,并且不打印 `INVALID` 行。非空状态意味着检出已被修改或文件共享以使 Git 认为文件已更改的方式报告文件信息。放弃此次运行。

7. 清理:

   ```console
   $ docker rm -f perfcheck-git-status
   $ rm -rf fixture
   ```

## 无效的结果

- 您在同一检出上运行了两次 `git status`。第二次运行使用热索引,是不同的测量。
- 您的机器具有非默认的 Git 配置,例如全局 `core.autocrlf`、文件系统监视器或 clean 或 smudge 过滤器。
- 编辑器或文件索引器打开了检出。
