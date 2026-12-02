---
title: 计时共享仓库中的首次文本搜索
description: 测量在从您机器共享的大型仓库的容器中进行 ripgrep 搜索所需的时间。
---

# 计时共享仓库中的首次文本搜索

此检查测量在从您的机器共享的新创建的 PostHog 检出中对固定字符串进行一次 `ripgrep` 搜索。检出包含约 47000 个文件,大小为 589 MB。搜索之前,没有任何内容通过容器读取文件。

结果是容器内单个搜索命令的持续时间(以毫秒为单位)。`ripgrep` 自行选择其线程数。引擎为容器提供的并行性是您测量的一部分。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

## 获取源代码

```console
$ mkdir -p ~/perfcheck/code-search && cd ~/perfcheck/code-search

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

2. 启动一个共享检出的容器,并安装 `ripgrep`。这两个命令都不会读取检出。

   ```console
   $ docker run -d --rm --name perfcheck-code-search \
     -v "$PWD/fixture/repo:/work" -w /work \
     alpine:3.24.1 sleep infinity

   $ docker exec perfcheck-code-search apk add --no-cache ripgrep=~15.1.0 coreutils
   ```

3. 确认版本。不同的 `ripgrep` 版本搜索速度不同。

   ```console
   $ docker exec perfcheck-code-search sh -c 'rg --version | head -1'
   ripgrep 15.1.0
   ```

4. 运行计时命令:

   ```console
   $ docker exec perfcheck-code-search sh -c '
     set -e
     start=$(date +%s%3N)
     rg --no-config --hidden --glob "!.git/**" --fixed-strings posthog . >/dev/null
     end=$(date +%s%3N)
     printf "search_ms=%s\n" "$((end - start))"
   '
   ```

   `search_ms` 的值就是结果。

5. 检查运行是否有效。再次运行相同的搜索,不计时,并将输出与预期值进行比较:

   ```console
   $ docker exec perfcheck-code-search sh -c '
     rg --no-config --hidden --glob "!.git/**" --fixed-strings posthog . > /tmp/search.out
     printf "lines=%s\n"  "$(wc -l < /tmp/search.out | tr -d " ")"
     printf "digest=%s\n" "$(sed "s/\r$//" /tmp/search.out | LC_ALL=C sort | sha256sum | cut -d " " -f 1)"
   '
   ```

   预期输出:

   ```text
   lines=177556
   digest=7b8e6be6abc6421718afda2e33a16b59b137f300895b75a2cea42ce98a9de996
   ```

   任何其他输出意味着您搜索了不同的文件集或使用了不同的 `ripgrep` 版本。持续时间不可比较。

6. 清理:

   ```console
   $ docker rm -f perfcheck-code-search
   $ rm -rf fixture
   ```
