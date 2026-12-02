---
title: 创作套件
description: 使用套件构建和共享沙箱环境。选择教程，组织源文件，并决定在构建和设置期间发生什么。
---

# 创作套件

> **可用性：** 早期访问

构建套件可以为您的团队提供可重复的沙箱环境。您可以打包代理、添加与不同代理一起使用的工具，或将现有套件组合成团队可以运行的一个套件。本节中的指南将逐步介绍每种方法。

> [!NOTE]
> 一起选择 v3 工作负载和 v3 混入。
> 内置快捷方式如 `claude` 和 `codex` 使用 v3 并接受 v3 混入。
> 请参阅[版本兼容性](/ai/sandboxes/customize/#version-compatibility)。

## 选择要创作的内容

- [组合套件集](/ai/sandboxes/customize/author/kit-sets)以组合您已发布或从注册表中选择的套件。套件集还可以添加网络访问、设置命令和代理说明，并让用户选择设置，如使用哪个模型。
- [构建工具混入](/ai/sandboxes/customize/author/tool-mixins)以打包具有网络访问和凭据的可重用工具。
- [构建代理工作负载](/ai/sandboxes/customize/author/build-an-agent)以控制基础环境、代理安装和启动命令。您还可以[使用现有的代理镜像](/ai/sandboxes/customize/author/base-images#use-an-image-in-a-v3-workload)。
- [调试套件](/ai/sandboxes/customize/author/debug)当其中一个安装或启动命令失败时。阅读进度输出和沙箱内的日志。

有关可以学习和改编的完整套件，请参阅 Docker Sandbox Kit Specification 仓库中的[套件示例](https://github.com/docker/sandbox-kit-spec/tree/main/examples)。

## 目录和构建布局

将每个套件的源代码保存在自己的目录中。套件通常从两个文件开始：

- YAML 描述符将套件标识为工作负载、混入或集，并声明其设置和要求。
- Dockerfile 安装软件并将文件复制到镜像中。

使用套件的名称作为目录和描述符名称。如果套件有 Dockerfile，使用与描述符相同的文件名主干：`my-kit.yaml` 与 `my-kit.dockerfile` 配对。

例如：

```text
my-kit/
├── my-kit.yaml
├── my-kit.dockerfile
├── context.md
└── files/
    └── settings.json
```

以适合您套件的任何方式组织支持文件。此示例将代理说明保存在 `context.md` 中，配置文件在 `files/` 下。

### 文件如何协同工作

Dockerfile 定义进入镜像的内容，如安装的工具和配置文件。对于工作负载，它还设置要启动的命令。YAML 描述符定义套件的设置和要求，如网络访问、凭据和代理说明。

描述符以语法声明开始：

```yaml
# syntax=docker/sandbox-kit:3
```

这选择套件构建前端，它读取描述符及其匹配的 Dockerfile。构建产生一个包含软件、支持文件和已验证描述符的容器镜像。

套件集使用描述符的 `kits:` 列表组合已发布的套件。

### 构建和使用套件

使用 Docker Buildx 构建时，将 YAML 描述符传递给 `-f`，源目录作为构建上下文：

```console
$ docker buildx build -f my-kit/my-kit.yaml -t my-kit:dev my-kit/
```

您还可以给 `sbx` 一个本地套件目录的引用。它在创建沙箱时构建套件。将镜像发布到注册表后，您可以改用其镜像引用。

有关构建选项和发布说明，请参阅[构建和分发套件](/ai/sandboxes/customize/author/distribute)。

### 其他源布局

分开的描述符和 Dockerfile 是组织套件的一种方式。您还可以在 `build: |` 下内联编写 Dockerfile，使用 `dockerfile:` 选择一个，或在 Dockerfile 注释中嵌入描述符。

有关语法，请参阅[创作形式](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md#3-authoring-forms)。

## 功能

安装工具通常只是工作的一部分。工具可能还需要访问 API、使用凭据进行身份验证，或在代理启动之前运行设置命令。在描述符的 `capabilities` 列表中描述这些需求。每个条目请求 Docker Sandboxes 提供这些功能之一。

套件的 Dockerfile 定义其镜像的构建方式。其功能描述 Docker Sandboxes 在准备和运行沙箱时需要做什么。例如，工具混入可以通过其 Dockerfile 安装 API 客户端，并使用网络功能请求访问该 API。仅使用 Docker 构建或运行镜像不会应用这些功能设置。

您可以向工作负载、混入或集添加功能。将每个请求保留在需要它的套件中，这样工具的访问规则就会在您将它与另一个代理一起使用时跟随它。

每个功能条目在 `type` 中标识功能。需要设置的功能在 `config` 中接受它们。例如，`com.docker.sandbox/network-policy@1` 请求网络访问，其 `config` 列出要允许的域名。

`@1` 标识功能的版本。它独立于套件格式版本和 `sbx` 版本。[上游功能定义](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md#72-well-known-types)描述了可用的功能及其设置。

有关本地和云可用性、最低 `sbx` 版本和 Docker 特定限制，请参阅[功能支持](/ai/sandboxes/customize/author/capabilities)。

此处的指南展示如何在 Docker Sandboxes 中使用功能。有关所有描述符字段和组合套件的规则，请参阅[上游 v3 规范](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md)。

## 选择设置运行时机

在镜像构建期间安装工具和复制静态文件，以便在每个沙箱中重用它们。某些设置需要等到沙箱存在。例如，混入可以带来 CA 证书，但它需要工作负载的工具来注册该证书。使用生命周期功能在正确的时间点运行命令或生成文件：

| 放置工作的位置 | 在 `sbx` 中何时运行 | 示例 |
| --- | --- | --- |
| Dockerfile `RUN` 和 `COPY` | 镜像构建 | 安装工具并复制其默认配置 |
| 生命周期 `install` 钩子 | 在沙箱创建期间一次，在代理启动之前 | 注册 CA 或填充挂载目录 |
| 生命周期 `files` | 在创建期间，在 install 钩子之后、代理启动之前 | 从套件参数生成设置 |
| 生命周期 `startup` 钩子 | 每次沙箱启动，与代理一起 | 启动后台服务或在重启后刷新状态 |

生命周期钩子是在沙箱创建或启动期间运行的命令。使启动钩子可以安全地运行多次。在 `sbx` 中，它们与代理一起运行，因此代理可能在它们完成之前启动。如果命令必须在每次代理启动之前完成，请将其放在工作负载的入口点中。

### 向钩子传递环境变量

在 `sbx` 中，install 钩子接收一组有限的环境变量：基本进程变量、代理设置和证书路径。如果您的命令需要另一个变量，请在钩子的 `env` 列表中命名它。例如，`env: [WORKSPACE_DIR]` 给命令提供挂载工作区的路径。在 `sbx` 中，startup 钩子接收沙箱的环境而无需此过滤。

沙箱容器将 `SBX_AGENT` 设置为已配置代理的名称，如 `claude` 或 `codex`。对于来自注册表的 v3 工作负载，该值是套件仓库名称的最后一部分。例如，`sbx run --name foo docker.io/me/my-custom-kit` 将 `SBX_AGENT` 设置为 `my-custom-kit`。`--name` 标志命名沙箱，不更改 `SBX_AGENT`。

在需要针对不同代理有不同行为的钩子或脚本中使用 `SBX_AGENT`。将 `SBX_AGENT` 添加到 install 钩子的 `env` 列表以使其可用于该钩子。Startup 钩子无需该声明即可接收它。

有关设置示例和上游[生命周期定义](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/lifecycle@1.md)的字段，请参阅[套件创作模式](/ai/sandboxes/customize/author/patterns#run-setup-after-combining-kits)。

### 生成的文件

在生命周期 `files` 内容中，写入 `${{ kit.env.NAME }}` 以插入容器环境变量。例如，写入 `${{ kit.env.WORKSPACE_DIR }}` 作为工作区路径。普通的 `$VAR` 和 `${VAR}` 原样写入，不替换其值。在钩子命令中，改用 shell 语法如 `$WORKSPACE_DIR`。

Docker Sandboxes 在创建沙箱时一次性替换 `${{ kit.env.NAME }}`。`kit.env` 读取最终容器环境，独立于钩子的 `env` 列表。

## 设置工作负载计算要求

使用工作负载描述符中的 [`resources@1` 功能](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/resources@1.md)设置工作负载的默认 CPU 和内存分配。使用整数个 CPU 核心。运行套件的任何人都可以在创建沙箱时使用 `--cpus` 和 `--memory` 覆盖这些默认值。

将这些设置放在工作负载上。`sbx` 忽略单独添加的混入上的资源设置，它不使用功能的 `gpu` 字段来选择 GPU。

## 在会话结束后保持沙箱运行

默认情况下，本地沙箱在其最后一个会话断开后不久自动停止。运行服务的套件（如发布端口上的开发服务器）可以请求保持沙箱运行。声明不带 `config` 的 [`long-running@1` 功能](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/long-running@1.md)：

```yaml
capabilities:
  - type: com.docker.sandbox/long-running@1
```

使用此套件创建的沙箱的行为类似于使用 [`sbx run --detach`](/ai/sandboxes/usage#keep-a-sandbox-running-in-the-background) 启动的沙箱：它持续运行直到有人停止或删除它，包括在您连接并断开连接后。当工作负载、混入或集声明该功能时，它适用于整个沙箱。

声明该功能的套件仅在运行时可以提供它的地方运行。如果套件在沙箱在其会话结束后停止时也能工作，请在条目上设置 `optional: true`。无法提供该功能的运行时会跳过它而不是拒绝套件。在 `sbx` 中，有两种情况无法提供它：

- 云沙箱无法提供此功能。`sbx --cloud` 拒绝需要它的套件，并跳过可选条目。
- `sbx kit add` 无法将该功能应用于正在运行的沙箱。使用该套件创建沙箱以应用它。
