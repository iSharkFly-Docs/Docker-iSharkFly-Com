---
title: BuildKit
description: BuildKit 介绍和概述
---

# BuildKit

[BuildKit](https://github.com/moby/buildkit) 是 Docker 使用的构建器后端。BuildKit 相比早期版本 Docker 中使用的传统构建器,提供了改进的功能并提升了构建性能。它还引入了对处理更复杂场景的支持:

- 检测并跳过执行未使用的构建阶段
- 并行化构建独立的构建阶段
- 在构建之间增量传输[构建上下文](/build/concepts/context)中仅更改的文件
- 检测并跳过传输[构建上下文](/build/concepts/context)中未使用的文件
- 使用具有许多附加功能的 [Dockerfile 前端](/build/buildkit/frontend)实现
- 避免对 API 其余部分的副作用(中间镜像和容器)
- 优先处理您的构建缓存以进行自动清理

BuildKit 在性能、存储管理和可扩展性方面改进了传统构建器的主要领域。在性能方面,一个重要的更新是完全并发的构建图求解器。它可以在可能的情况下并行运行构建步骤,并优化掉对最终结果没有影响的命令。
对本地源文件的访问也进行了优化。通过仅跟踪重复构建调用之间对这些文件所做的更新,无需在工作开始之前等待读取或上传本地文件。

## LLB

BuildKit 的核心是[低级构建 (LLB)](https://github.com/moby/buildkit#exploring-llb) 定义格式。LLB 是一种中间二进制格式,允许开发人员扩展 BuildKit。LLB 定义了一个内容可寻址的依赖图,可用于组合复杂的构建定义。它还支持 Dockerfile 中未公开的功能,如直接数据挂载和嵌套调用。

![构建依赖图,包含合并为单个输出的独立分支。](/assets/build/images/buildkit-dag.svg)

关于执行和缓存构建的所有内容都在 LLB 中定义。与传统构建器相比,缓存模型完全重写。LLB 不使用启发式方法来比较镜像,而是直接跟踪构建图的校验和和挂载到特定操作的内容。这使其更快、更精确且可移植。构建缓存甚至可以导出到镜像仓库,在任何主机上的后续调用可以按需拉取。

LLB 可以使用 [golang 客户端包](https://pkg.go.dev/github.com/moby/buildkit/client/llb)直接生成,该包允许使用 Go 语言原语定义构建操作之间的关系。这为您提供了运行任何您能想象的东西的完整能力,但可能不是大多数人定义其构建的方式。相反,大多数用户会使用前端组件或 LLB 嵌套调用来运行一组准备好的构建步骤。

## 前端

前端是一个组件,它接受人类可读的构建格式并将其转换为 LLB,以便 BuildKit 可以执行它。前端可以作为镜像分发,用户可以针对保证与其定义使用的功能兼容的前端的特定版本。

例如,要使用 BuildKit 构建 [Dockerfile](/reference/dockerfile),您需要[使用外部 Dockerfile 前端](/build/buildkit/frontend)。

## 入门

BuildKit 是 Docker Desktop 和 Docker Engine 用户的默认构建器。
如果您正在构建 Windows 容器,则使用传统构建器。

## Windows 上的 BuildKit

> [!WARNING]
>
> BuildKit 仅完全支持构建 Linux 容器。Windows 容器支持是实验性的。

从 0.13 版本开始,BuildKit 对 Windows 容器(WCOW)提供实验性支持。
本节将引导您完成试用的步骤。
要分享反馈,请[在仓库中打开一个问题](https://github.com/moby/buildkit/issues/new),特别是关于 `buildkitd.exe`。

### 已知限制

有关与 Windows 上的 BuildKit 相关的已知错误和限制的信息,请参阅 [GitHub 问题](https://github.com/moby/buildkit/issues?q=is%3Aissue%20state%3Aopen%20label%3Aarea%2Fwindows-wcow)。

### 先决条件

- 架构: `amd64`, `arm64`(二进制文件可用但尚未正式测试)。
- 支持的操作系统: Windows Server 2019, Windows Server 2022, Windows 11。
- 基础镜像: `ServerCore:ltsc2019`, `ServerCore:ltsc2022`, `NanoServer:ltsc2022`。
  请参阅[此处的兼容性映射](https://learn.microsoft.com/en-us/virtualization/windowscontainers/deploy-containers/version-compatibility?tabs=windows-server-2019%2Cwindows-11#windows-server-host-os-compatibility)。
- Docker Desktop 版本 4.29 或更高版本

### 步骤

> [!NOTE]
>
> 以下命令需要在 PowerShell 终端中使用管理员(提升)权限。

1. 启用 **Hyper-V** 和 **Containers** Windows 功能。

   ```console
   > Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V, Containers -All
   ```

   如果您看到 `RestartNeeded` 为 `True`,请重新启动计算机并以管理员身份重新打开 PowerShell 终端。
   否则,继续下一步。

2. 在 Docker Desktop 中切换到 Windows 容器。

   选择任务栏中的 Docker 图标,然后选择 **Switch to Windows containers...**。

3. 按照[设置说明](https://github.com/containerd/containerd/blob/main/docs/getting-started.md#installing-containerd-on-windows)安装 containerd 版本 1.7.7 或更高版本。

4. 下载并解压最新的 BuildKit 版本。

   ```powershell
   $version = "v0.22.0" # 指定发布版本, v0.13+
   $arch = "amd64" # arm64 二进制文件也可用
   curl.exe -LO https://github.com/moby/buildkit/releases/download/$version/buildkit-$version.windows-$arch.tar.gz
   # containerd 说明中可能有另一个 `.\bin` 目录
   # 您可以移动它们
   mv bin bin2
   tar.exe xvf .\buildkit-$version.windows-$arch.tar.gz
   ## x bin/
   ## x bin/buildctl.exe
   ## x bin/buildkitd.exe
   ```

5. 将 BuildKit 二进制文件安装到 `PATH`。

   ```powershell
   # 在 bin 目录中提取二进制文件后
   # 将它们移动到 $Env:PATH 目录中的适当路径,或:
   Copy-Item -Path ".\bin" -Destination "$Env:ProgramFiles\buildkit" -Recurse -Force
   # 将 `buildkitd.exe` 和 `buildctl.exe` 二进制文件添加到 $Env:PATH 中
   $Path = [Environment]::GetEnvironmentVariable("PATH", "Machine") + `
       [IO.Path]::PathSeparator + "$Env:ProgramFiles\buildkit"
   [Environment]::SetEnvironmentVariable( "Path", $Path, "Machine")
   $Env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + `
       [System.Environment]::GetEnvironmentVariable("Path","User")
   ```

6. 启动 BuildKit 守护进程。

   ```console
   > buildkitd.exe
   ```

   > [!NOTE]
   > 如果您正在运行 _dockerd 管理的_ `containerd` 进程,请通过提供地址来使用它:
   > `buildkitd.exe --containerd-worker-addr "npipe:////./pipe/docker-containerd"`

7. 在另一个具有管理员权限的终端中,创建一个使用本地 BuildKit 守护进程的远程构建器。

   > [!NOTE]
   >
   > 这需要 Docker Desktop 版本 4.29 或更高版本。

   ```console
   > docker buildx create --name buildkit-exp --use --driver=remote npipe:////./pipe/buildkitd
   buildkit-exp
   ```

8. 通过运行 `docker buildx inspect` 验证构建器连接。

   ```console
   > docker buildx inspect
   ```

   输出应该表明构建器平台是 Windows,并且构建器的端点是命名管道。

   ```text
   Name:          buildkit-exp
    Driver:        remote
    Last Activity: 2024-04-15 17:51:58 +0000 UTC
    Nodes:
    Name:             buildkit-exp0
    Endpoint:         npipe:////./pipe/buildkitd
    Status:           running
    BuildKit version: v0.13.1
    Platforms:        windows/amd64
   ...
   ```

9. 创建 Dockerfile 并构建 `hello-buildkit` 镜像。

   ```console
   > mkdir sample_dockerfile
   > cd sample_dockerfile
   > Set-Content Dockerfile @"
   FROM mcr.microsoft.com/windows/nanoserver:ltsc2022
   USER ContainerAdministrator
   COPY hello.txt C:/
   RUN echo "Goodbye!" >> hello.txt
   CMD ["cmd", "/C", "type C:\\hello.txt"]
   "@
   Set-Content hello.txt @"
   Hello from BuildKit!
   This message shows that your installation appears to be working correctly.
   "@
   ```

10. 构建并推送镜像到镜像仓库。

    ```console
    > docker buildx build --push -t <username>/hello-buildkit .
    ```

11. 推送到镜像仓库后,使用 `docker run` 运行镜像。

    ```console
    > docker run <username>/hello-buildkit
    ```
