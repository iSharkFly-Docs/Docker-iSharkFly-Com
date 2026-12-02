---
title: 沙箱工作负载的基础镜像
description: 为沙箱工作负载套件选择 Docker 提供的代理镜像或您自己的 Linux 基础镜像。
---

# 沙箱工作负载的基础镜像

> **可用性：** 早期访问

基础镜像为您的工作负载提供操作系统和初始工具集。Docker 提供已安装代理的镜像。您也可以从另一个 Linux 镜像开始，自己准备它。在工作负载的 Dockerfile 中选择基础镜像。使用套件描述符配置网络访问、凭据和其他沙箱行为。套件集使用其工作负载的基础镜像。

要保存和重用您以交互方式配置的环境，请参阅[将沙箱保存为模板](/ai/sandboxes/usage#saving-a-sandbox-as-a-template)。

## Docker 提供的镜像

内置代理名称解析为 Docker Hub 上位于 `docker.io/sbx/<NAME>:latest` 的基于 Debian 的套件。要向这些代理添加工具，请使用[混入](/ai/sandboxes/customize/author/tool-mixins)。

此处描述的 `docker/sandbox-templates` 镜像是较旧的基于 Ubuntu 的镜像，与内置套件分开。

要自定义现有代理，请从 Docker 的沙箱模板之一开始，发布为 `docker/sandbox-templates:<variant>`。它们基于 Ubuntu，以非 root 的 `agent` 用户运行，具有 sudo 访问权限。大多数变体包括 Git、Docker CLI 和常见开发工具，如 Node.js、Python、Go 和 Java。完整模板还包括用于构建本机代码的 C/C++ 编译器工具链。

| 变体 | 代理 |
| --------------------- | -------------------------------------------------------------------- |
| `claude-code` | [Claude Code](https://claude.ai/download) |
| `claude-code-minimal` | 带有最小工具集的 Claude Code（无 Node.js、Python、Go 或 Java） |
| `codex` | [OpenAI Codex](https://github.com/openai/codex) |
| `copilot` | [GitHub Copilot](https://github.com/github/copilot-cli) |
| `cursor-agent` | [Cursor](https://cursor.com/cli) |
| `devin` | [Devin CLI](https://docs.devin.ai/work-with-devin/devin-cli) |
| `docker-agent` | [Docker Agent](https://github.com/docker/docker-agent) |
| `droid` | [Droid](https://www.factory.ai) |
| `kiro` | [Kiro](https://kiro.dev) |
| `opencode` | [OpenCode](https://opencode.ai) |

Docker 重建 `claude-code`、`claude-code-minimal`、`gemini`、`claude-code-docker` 和 `gemini-docker` 变体。表中的其他变体作为先前发布的镜像仍然可用。

### 在 shell 镜像上构建自定义代理

要打包 Docker 不提供的代理，请从 `docker.io/sbx/shell-image:latest` 开始。此基础镜像提供没有预安装代理的开发环境，因此您可以在其上添加代理的工具。如果您的工作负载需要沙箱内的 Docker Engine，请使用 `docker.io/sbx/shell-docker-image:latest`。

如果您需要不同的操作系统或想要选择每个包，请[使用您自己的 Linux 镜像](#使用您自己的-linux-镜像)。您需要自己准备 Docker Sandboxes 期望的工具和用户帐户。

## 在 v3 工作负载中使用镜像

从 `FROM` 开始您工作负载的 Dockerfile，然后添加您需要的工具和配置。以 `root` 身份安装系统包，然后在代理的主目录中安装工具之前切换回 `agent`。以 `root` 身份运行这些安装程序会将文件放在 `/root/` 下，代理无法使用它们。

### 基础镜像提供什么

`FROM` 继承镜像的文件和设置。如果镜像也是已发布的套件，其功能不会继承。在您自己的描述符中声明网络访问、凭据、存储和钩子。要保留现有套件的功能并添加工具，请[组合套件集](/ai/sandboxes/customize/author/kit-sets)。

您的描述符决定套件格式版本。v3 描述符创建 v3 套件，包括当您使用 Docker 模板镜像作为其基础时。请参阅[版本兼容性](/ai/sandboxes/customize/#version-compatibility)。

### 打包现有代理镜像

此示例将 Docker 的 OpenCode 镜像打包为 v3 工作负载。镜像已经安装了代理，因此您只需要选择其启动命令并描述运行它需要什么。您可以直接运行生成的套件或将其包含在带有额外工具的集中。

创建一个包含这两个文件的目录：

```text
opencode-workload/
├── opencode-workload.yaml
└── opencode-workload.dockerfile
```

Dockerfile 选择基础镜像并告诉 Docker Sandboxes 以 `agent` 用户身份运行 OpenCode：

```dockerfile [opencode-workload/opencode-workload.dockerfile]
FROM docker/sandbox-templates:opencode
USER agent
ENTRYPOINT ["opencode"]
CMD []
```

模板提供 OpenCode、Python、uv 和 `agent` 用户。创建 YAML 描述符以将其标识为工作负载并声明 OpenCode 需要什么：网络访问、Anthropic API 密钥和关于其环境的说明：

```yaml [opencode-workload/opencode-workload.yaml]
# syntax=docker/sandbox-kit:3
schemaVersion: "3"
kind: workload

capabilities:
  - type: com.docker.sandbox/sbx@1
  - type: com.docker.sandbox/network-policy@1
    config:
      runtime:
        allow:
          - api.anthropic.com
          - opencode.ai
          - models.dev
          - registry.npmjs.org
          - pypi.org
          - files.pythonhosted.org
  - type: com.docker.sandbox/credential@1
    config:
      service: anthropic
      phase: runtime
      apiKey:
        name: ANTHROPIC_API_KEY
        proxyManaged: true
        inject:
          - domain: api.anthropic.com
            header: x-api-key
            format: "%s"
  - type: com.docker.sandbox/agent-context@1
    config:
      filename: AGENTS.md
      content: |
        OpenCode runs as the agent user. Python and uv are available.
        Use the project's environment and dependency configuration.
```

凭据条目命名服务并描述如何验证 API 请求。将实际 API 密钥存储在您的主机上。

`sbx` 可以在创建沙箱时构建此目录。结果是包含套件文件和描述符的容器镜像，您也可以将其发布到注册表供其他人使用。

## 使用您自己的 Linux 镜像

如果您需要不同的操作系统或包集，请从您选择的 Linux 镜像开始。您需要添加 Docker Sandboxes 期望的工具和用户帐户，然后安装您的代理。

以下要求帮助您准备该镜像。有关分步示例，请遵循[构建代理工作负载](/ai/sandboxes/customize/author/build-an-agent)。

### 基础镜像要求

使用以下内容准备您的镜像：

- 工具：包括 `curl`、`git` 和受信任的 CA 证书，用于访问源仓库和进行 HTTPS 请求。
- Shell：为设置命令和代理启动提供可执行的 `/bin/sh` 和 `/bin/bash` 文件。
- 用户帐户：创建 UID 1000 的非 root `agent` 帐户，主目录为 `/home/agent`。将帐户添加到 `/etc/passwd`，并在镜像中设置 `USER agent`。
- 启动命令：将 `ENTRYPOINT` 或 `CMD` 设置为您希望沙箱启动的代理或 shell。

Docker Sandboxes 使用帐户在 `/etc/passwd` 中的条目来确定运行命令和写入文件时的用户 ID、组 ID 和主目录。

对于具有挂载工作区的沙箱，`WORKDIR` 不选择挂载位置。对于没有挂载工作区的沙箱，`sbx` 使用镜像的绝对 `WORKDIR` 作为工作目录。如果镜像没有指定可用的绝对路径，`sbx` 回退到 `/home/agent/workspace`。

### 声明代理启动契约

`sbx` 保持沙箱运行并作为单独的进程启动代理，使用镜像的启动命令。`com.docker.sandbox/sbx@1` 功能声明您的工作负载准备好以这种方式运行：

```yaml
capabilities:
  - type: com.docker.sandbox/sbx@1
```

此功能不带 `config` 且不请求额外权限。它让上游一致性测试在您发布之前检查您的镜像是否满足 shell 和用户帐户要求。

主机通过非交互式 Bash 启动代理。要在启动时加载持久环境设置，请将 `BASH_ENV` 设置为绝对路径并在镜像中包含该文件。Bash 读取此文件而不是登录配置文件或 `.bashrc`。

有关完整契约，请参阅上游 [`sbx@1` 定义](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/sbx@1.md)。
