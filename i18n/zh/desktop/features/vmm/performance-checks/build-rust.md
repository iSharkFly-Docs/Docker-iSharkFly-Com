---
title: 计时镜像构建中的 Rust 编译
description: 测量 docker build 使用 cargo build --release 编译 ripgrep 所需的时间。
---

# 计时镜像构建中的 Rust 编译

此检查按照许多 Docker 构建的方式运行真实的编译:它将源代码树复制到镜像中并运行 `cargo build --release`。与其他构建检查不同,该工作主要是引擎虚拟机内的 CPU 时间,因此结果取决于引擎拥有的核心数量和速度。

程序是在固定提交处的 `ripgrep`,使用固定的 Rust 镜像构建。结果是在您的机器上没有任何缓存的情况下,单个 `docker build` 命令的实际运行时间。

有关如何获取持续时间以及如何重复检查的信息,请参阅
[性能检查](/desktop/features/vmm/performance-checks/)。

> [!WARNING]
>
> 步骤 3 运行 `docker buildx prune -a -f`,这将删除您的整个本地构建缓存。如果您需要该缓存,请不要在该机器上运行此检查。

## 设置

```console
$ mkdir -p ~/perfcheck/rust-build && cd ~/perfcheck/rust-build

$ git init --bare -q ripgrep-mirror.git
$ git -C ripgrep-mirror.git remote add origin https://github.com/BurntSushi/ripgrep.git
$ git -C ripgrep-mirror.git fetch -q --depth=1 origin 4649aa9700619f94cf9c66876e9549d83420e16c
$ git -C ripgrep-mirror.git update-ref refs/heads/pinned FETCH_HEAD

$ docker pull rust:1.83-slim-bookworm
```

拉取 Rust 镜像可以将其下载排除在计时构建之外。

## 运行检查

1. 创建一个新的检出。此步骤不计时。

   ```console
   $ rm -rf fixture && mkdir fixture
   $ git clone -q --no-local --no-checkout ripgrep-mirror.git fixture/repo
   $ git -C fixture/repo checkout -q --detach 4649aa9700619f94cf9c66876e9549d83420e16c
   $ cd fixture/repo
   ```

2. 编写构建文件。`# syntax=` 行必须是第一行。

   ```console
   $ cat > Dockerfile.rust <<'EOF'
   # syntax=docker/dockerfile:1
   FROM rust:1.83-slim-bookworm
   WORKDIR /src
   COPY . .
   RUN cargo build --release --locked
   EOF
   ```

3. 清空构建缓存,使编译没有可重用的内容。此步骤不计时。

   ```console
   $ docker buildx prune -a -f
   ```

4. 运行计时命令:

   ```console
   $ time docker build --no-cache --pull=false \
     -f Dockerfile.rust -t perfcheck-rust-build:ripgrep .
   ```

   记录已用时间。

   由于缓存为空且构建使用 `--no-cache`,构建可以获取 `# syntax=` 行指定的小型辅助镜像。不要提前下载它。这是从零开始构建的成本的一部分。

5. 检查运行是否有效。编译器必须已生成程序:

   ```console
   $ docker run --rm --entrypoint /src/target/release/rg perfcheck-rust-build:ripgrep --version
   ripgrep 14.1.1
   ```

6. 清理:

   ```console
   $ cd ../..
   $ rm -rf fixture
   ```
