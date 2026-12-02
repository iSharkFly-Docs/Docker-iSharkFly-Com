---
title: 替代容器运行时
description: |-
  Docker Engine 默认使用 runc 作为容器运行时，但你可以使用 CLI 或通过配置守护进程来指定替代运行时
---

# 替代容器运行时

Docker Engine 使用 containerd 来管理容器生命周期，包括创建、启动和停止容器。
默认情况下，containerd 使用 runc 作为其容器运行时。

## 我可以使用哪些运行时？

你可以使用任何实现了 containerd 
[shim API](https://github.com/containerd/containerd/blob/main/core/runtime/v2/README.md) 的运行时。
这些运行时会附带一个 containerd shim，你可以在无需任何额外配置的情况下使用它们。
参见[使用 containerd shims](#use-containerd-shims)。

实现了自己的 containerd shim 的运行时示例包括：

- [Wasmtime](https://wasmtime.dev/)
- [gVisor](https://github.com/google/gvisor)
- [Kata Containers](https://katacontainers.io/)

你还可以使用设计为 runc 直接替代品的运行时。这些运行时依赖于 runc containerd shim 来调用运行时二进制文件。
你必须在守护进程配置中手动注册此类运行时。

[youki](https://github.com/youki-dev/youki)
是一个可以作为 runc 直接替代品的运行时示例。
参考[youki 示例](#youki)了解配置说明。

## 使用 containerd shims {#use-containerd-shims}

containerd shim 允许你使用替代运行时，而无需更改 Docker 守护进程的配置。要使用 containerd shim，
需要在运行 Docker 守护进程的系统上将 shim 二进制文件安装到 `PATH` 中。

要在 `docker run` 中使用 shim，请将运行时的完全限定名称指定为 `--runtime` 标志的值：

```console
$ docker run --runtime io.containerd.kata.v2 hello-world
```

### 在不安装到 PATH 的情况下使用 containerd shim

你可以在不将 shim 安装到 `PATH` 的情况下使用它，在这种情况下，你需要在守护进程配置中注册 shim，如下所示：

```json
{
  "runtimes": {
    "foo": {
      "runtimeType": "/path/to/containerd-shim-foobar-v1"
    }
  }
}
```

要使用该 shim，请指定你为其分配的名称：

```console
$ docker run --runtime foo hello-world
```

### 配置 shims

如果你需要为 containerd shim 传递额外的配置，可以使用守护进程配置文件中的 `runtimes` 选项。

1. 编辑守护进程配置文件，为你想要配置的 shim 添加一个 `runtimes` 条目。

   - 在 `runtimeType` 键中指定运行时的完全限定名称
   - 在 `options` 键下添加你的运行时配置

   ```json
   {
     "runtimes": {
       "gvisor": {
         "runtimeType": "io.containerd.runsc.v1",
         "options": {
           "TypeUrl": "io.containerd.runsc.v1.options",
           "ConfigPath": "/etc/containerd/runsc.toml"
         }
       }
     }
   }
   ```

2. 重新加载守护进程的配置。

   ```console
   # systemctl reload docker
   ```

3. 使用 `docker run` 的 `--runtime` 标志来使用自定义运行时。

   ```console
   $ docker run --runtime gvisor hello-world
   ```

有关 containerd shim 配置选项的更多信息，请参见
[配置 containerd shims](/reference/cli/dockerd#configure-containerd-shims)。

## 示例

以下示例展示了如何在 Docker Engine 中设置和使用替代容器运行时。

- [youki](#youki)
- [Wasmtime](#wasmtime)

### youki

youki 是一个用 Rust 编写的容器运行时。
youki 声称比 runc 更快且使用更少的内存，这使其成为资源受限环境的不错选择。

youki 作为 runc 的直接替代品运行，这意味着它依赖于 runc shim 来调用运行时二进制文件。
当你注册作为 runc 替代品的运行时时，你需要配置运行时可执行文件的路径，以及可选的一组运行时参数。
有关更多信息，请参见[配置 runc 直接替代品](/reference/cli/dockerd#configure-runc-drop-in-replacements)。

要添加 youki 作为容器运行时：

1. 安装 youki 及其依赖项。

   有关说明，请参考[官方设置指南](https://youki-dev.github.io/youki/user/basic_setup.html)。

2. 通过编辑 Docker 守护进程配置文件来为 Docker 注册 youki，该文件默认位于 `/etc/docker/daemon.json`。

   `path` 键应该指定你安装 youki 的路径。

   ```console
   # cat > /etc/docker/daemon.json <<EOF
   {
     "runtimes": {
       "youki": {
         "path": "/usr/local/bin/youki"
       }
     }
   }
   EOF
   ```

3. 重新加载守护进程的配置。

   ```console
   # systemctl reload docker
   ```

现在你可以运行使用 youki 作为运行时的容器。

```console
$ docker run --rm --runtime youki hello-world
```

### Wasmtime

> **可用性：** 实验性功能

Wasmtime 是一个[字节码联盟](https://bytecodealliance.org/)项目，也是一个让你可以运行 Wasm 容器的 Wasm 运行时。
使用 Docker 运行 Wasm 容器提供了两层安全性。
你可以获得容器隔离的所有好处，加上 Wasm 运行时环境提供的额外沙箱保护。

要添加 Wasmtime 作为容器运行时，请按照以下步骤操作：

1. 在守护进程配置文件中启用 [containerd 镜像存储](/engine/storage/containerd)功能。

   ```json
   {
     "features": {
       "containerd-snapshotter": true
     }
   }
   ```

2. 重启 Docker 守护进程。

   ```console
   # systemctl restart docker
   ```

3. 在 `PATH` 上安装 Wasmtime containerd shim。

   以下 Dockerfile 命令从源代码构建 Wasmtime 二进制文件并将其导出到 `./containerd-shim-wasmtime-v1`。

   ```console
   $ docker build --output . - <<EOF
   FROM rust:latest as build
   RUN cargo install \
       --git https://github.com/containerd/runwasi.git \
       --bin containerd-shim-wasmtime-v1 \
       --root /out \
       containerd-shim-wasmtime
   FROM scratch
   COPY --from=build /out/bin /
   EOF
   ```

   将二进制文件放在 `PATH` 的目录中。

   ```console
   $ mv ./containerd-shim-wasmtime-v1 /usr/local/bin
   ```

现在你可以运行使用 Wasmtime 作为运行时的容器。

```console
$ docker run --rm \
 --runtime io.containerd.wasmtime.v1 \
 --platform wasi/wasm32 \
 michaelirwin244/wasm-example
```

## 相关信息

- 要了解更多关于容器运行时配置选项的信息，请参见[配置容器运行时](/reference/cli/dockerd#configure-container-runtimes)。
- 你可以配置守护进程应使用哪个运行时作为其默认运行时。
  参考[配置默认容器运行时](/reference/cli/dockerd#configure-the-default-container-runtime)。
