---
title: 计时共享文件夹中的 git worktree add
description: 测量当仓库和新副本都在从您机器共享的文件夹中时,容器中 git worktree add 所需的时间。
---

# 计时共享文件夹中的 git worktree add

`git worktree add` 在第一个检出旁边创建仓库的第二个检出,写入数万个文件。此检查在容器内运行它,仓库和新副本都在从您机器共享的文件夹中,因此每次写入都通过引擎的文件共享。

仓库是固定提交处的 PostHog,包含约 47000 个文件,大小为 589 MB。结果是容器内单个 `git worktree add` 命令的持续时间(以毫秒为单位)。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 获取源代码

```console
$ mkdir -p ~/perfcheck/worktree && cd ~/perfcheck/worktree

$ git init --bare -q posthog-mirror.git
$ git -C posthog-mirror.git remote add origin https://github.com/PostHog/posthog.git
$ git -C posthog-mirror.git fetch -q --depth=1 origin 4fa8e10ae2e988fd64ce93c8408856100af16c4f
$ git -C posthog-mirror.git update-ref refs/heads/pinned FETCH_HEAD

$ git -C posthog-mirror.git rev-parse refs/heads/pinned
4fa8e10ae2e988fd64ce93c8408856100af16c4f
```

## 运行检查

1. 在空文件夹中创建一个新的检出。此步骤不计时。`fixture/` 必须只包含 `repo/`。计时命令创建 `posthog-worktree/`。

   ```console
   $ rm -rf fixture && mkdir fixture
   $ git clone -q --no-local --no-checkout posthog-mirror.git fixture/repo
   $ git -C fixture/repo checkout -q --detach 4fa8e10ae2e988fd64ce93c8408856100af16c4f
   ```

2. 将整个 `fixture` 文件夹共享到容器中并安装 Git。仓库和目标都必须位于共享路径上。容器自己存储中的目标会测量不同的文件系统。

   ```console
   $ docker run -d --rm --name perfcheck-worktree \
     -v "$PWD/fixture:/fixture" -w /fixture/repo \
     alpine:3.24.1 sleep infinity

   $ docker exec perfcheck-worktree apk add --no-cache git=~2.54.0 coreutils

   $ docker exec perfcheck-worktree git --version
   git version 2.54.0
   ```

3. 定义一个在容器中运行命令的辅助函数。在非 rootless 的 Linux 引擎上,辅助函数以您的用户身份运行命令,因此下一步创建的文件保持您的所有权。在 Mac、Windows 和 rootless Linux 引擎上,它运行命令不变。

   ```bash
   in_container() {
     if [ "$(uname -s)" = Linux ] &&
        ! docker info --format '{{.SecurityOptions}}' | grep -q name=rootless; then
       docker exec --user "$(id -u):$(id -g)" --env HOME=/tmp perfcheck-worktree "$@"
     else
       docker exec perfcheck-worktree "$@"
     fi
   }
   ```

4. 运行计时命令。`--detach` 标志将分支处理排除在测量之外,因此文件写入是正在计时的工作。

   ```console
   $ in_container sh -c '
     set -e
     start=$(date +%s%3N)
     git -c safe.directory=/fixture/repo -C /fixture/repo \
         worktree add --quiet --detach /fixture/posthog-worktree \
         4fa8e10ae2e988fd64ce93c8408856100af16c4f
     end=$(date +%s%3N)
     printf "worktree_add_ms=%s\n" "$((end - start))"
   '
   ```

   `worktree_add_ms` 的值就是结果。

5. 检查运行是否有效。此步骤不计时。新副本必须位于固定提交并且是干净的。

   ```console
   $ in_container sh -c '
     git -c safe.directory=/fixture/posthog-worktree -C /fixture/posthog-worktree rev-parse HEAD
     git -c safe.directory=/fixture/posthog-worktree -C /fixture/posthog-worktree \
         status --porcelain=v1 --untracked-files=all | head
   '
   ```

   第一个命令必须打印 `4fa8e10ae2e988fd64ce93c8408856100af16c4f`。第二个命令不能打印任何内容。

6. 清理:

   ```console
   $ docker rm -f perfcheck-worktree
   $ rm -rf fixture
   ```
