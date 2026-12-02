---
title: 构建工具混入
description: 将 Claude Code 打包为具有 API 访问和凭据的可重用混入，在 shell 工作负载中测试它，并发布它。
---

# 构建工具混入

> **可用性：** 早期访问

工具混入向现有工作负载添加可执行文件及其所需的设置。本教程将 Claude Code 打包为混入，将其添加到 shell 工作负载，并测试对 Anthropic API 的请求。沙箱启动 shell，您选择何时运行 Claude Code。

此示例改编自上游的 [Claude Code 混入](https://github.com/docker/sandbox-kit-spec/tree/main/examples/claude-mixin)以使用 API 密钥身份验证。上游示例还包括 OAuth、会话存储和 MCP 配置。

您需要 `sbx`、带有 Buildx 的 Docker 和 Anthropic API 密钥。要发布混入，您还需要可以推送的注册表命名空间。将此混入与 v3 工作负载一起使用。内置快捷方式如 `shell` 和 `claude` 使用 v3。请参阅[版本兼容性](/ai/sandboxes/customize/#version-compatibility)。

## 打包可执行文件

创建一个包含 Dockerfile 和 YAML 描述符的 `claude-mixin` 目录：

```text
claude-mixin/
├── claude-mixin.dockerfile
└── claude-mixin.yaml
```

Dockerfile 在构建阶段下载原生 Claude Code 可执行文件，然后将其复制到空镜像：

```dockerfile [claude-mixin/claude-mixin.dockerfile]
FROM debian:trixie-slim AS build
ARG CLAUDE_VERSION
ARG TARGETARCH
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates
RUN case "$TARGETARCH" in \
      amd64) platform=linux-x64 ;; \
      arm64) platform=linux-arm64 ;; \
      *) echo "unsupported TARGETARCH: $TARGETARCH" >&2; exit 1 ;; \
    esac \
    && mkdir -p /out/usr/local/bin \
    && curl -fsSL "https://downloads.claude.ai/claude-code-releases/${CLAUDE_VERSION}/${platform}/claude" \
        -o /out/usr/local/bin/claude \
    && chmod 0755 /out/usr/local/bin/claude

FROM scratch
COPY --from=build /out/ /
```

BuildKit 提供 `TARGETARCH` 以选择镜像 Linux 架构的下载。您将在描述符中设置 `CLAUDE_VERSION`。最终阶段仅包含可执行文件，因此混入不会向工作负载添加 Debian 或下载工具。

Docker Sandboxes 将混入的文件添加到工作负载的环境中。工作负载保留自己的启动命令、用户和工作目录。此示例使用 Docker 的 shell 工作负载。选择另一个工作负载时，检查它是否提供您的工具所需的 Linux 库和 shell。

混入仅包含其 Dockerfile 添加或更改的文件。如果您使用更大的基础镜像而不是 `scratch`，混入不会包含该镜像未更改的文件。

## 声明运行时访问

创建带有要安装的版本和 Claude Code 需要的 API 访问的描述符：

```yaml [claude-mixin/claude-mixin.yaml]
# syntax=docker/sandbox-kit:3
schemaVersion: "3"
kind: mixin
displayName: Claude Code mixin

args:
  version:
    default: "2.1.278"
    pattern: '^[0-9]+\.[0-9]+\.[0-9]+$'
    buildArg: CLAUDE_VERSION

provides: ["claude@${{ kit.args.version }}"]

capabilities:
  - type: com.docker.sandbox/network-policy@1
    config:
      runtime:
        allow:
          - api.anthropic.com:443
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
```

`version` 参数向 Dockerfile 提供 `CLAUDE_VERSION`。`provides` 条目标识已安装的 Claude Code 版本，以便其他套件可以检查它们的要求。

网络规则允许向 Anthropic API 发出 HTTPS 请求。凭据条目请求存储在您主机上 `anthropic` 下的密钥。在沙箱内，`ANTHROPIC_API_KEY` 包含占位符。当 Claude Code 调用 API 时，主机代理将真实密钥插入 `x-api-key` 头。

网络访问和凭据访问是分开的：声明凭据不允许连接到其服务。此示例将 `phase: runtime` 与 `runtime.allow` 配对。Dockerfile 中的下载使用构建器的网络，不需要描述符中的规则。

将工具的访问要求保留在混入中，以便在您将其与另一个工作负载一起使用时跟随它。项目工具共享的访问，如包注册表，可以放在[套件集](/ai/sandboxes/customize/author/kit-sets)中。

## 尝试混入

在主机上存储您的 Anthropic API 密钥：

```console
$ sbx secret set anthropic
```

从包含 `claude-mixin` 的目录，将混入添加到 Docker 发布的 shell 工作负载：

```console
$ sbx run shell --name claude-mixin-test \
    --kit ./claude-mixin
```

在提示时批准混入的凭据请求。`sbx` 构建混入，将其可执行文件添加到工作负载，并打开 shell。混入不会替换工作负载的启动命令。

在沙箱内，检查 Claude Code 是否运行：

```console
$ claude --version
```

然后发送请求以检查网络访问和身份验证。此命令使用 Anthropic API 并产生使用费用：

```console
$ claude -p "Reply with the word hello."
```

响应确认 Claude Code 可以访问 API 并使用您存储的密钥进行身份验证。如果身份验证失败，请检查您是否存储了密钥并批准了套件使用它的请求。请参阅[凭据绑定](/ai/sandboxes/configuration/credentials#credential-bindings)。网络请求还必须满足沙箱的网络策略，该策略将混入的网络规则与开发者自己的规则组合。有关更多详情，请参阅[规则如何组合](/ai/governance/local/#how-rules-combine)。

不带参数运行 `claude` 以启动交互式会话。按照其首次运行提示操作。退出 Claude Code 和 shell 以返回您的主机。

编辑套件的文件后，创建具有不同名称的沙箱以测试您的更改。重新打开现有沙箱使用它创建时的套件。

## 发布混入

构建并发布混入，以便其他人无需从源构建即可使用它：

```console
$ docker login
$ docker buildx build ./claude-mixin -f ./claude-mixin/claude-mixin.yaml \
    -t docker.io/<NAMESPACE>/claude-mixin:1.0.0 --push
```

将 `<NAMESPACE>` 替换为您可以推送的 Docker Hub 命名空间。使用已发布的引用代替 `./claude-mixin` 与 `--kit` 一起使用。

选择一个尚未提供 Claude Code 的工作负载。在 `provides` 中声明相同功能的两个套件会冲突。要将 shell 工作负载和此混入共享为一个套件，请参阅[组合套件集](/ai/sandboxes/customize/author/kit-sets)。

## 更多源示例

[sandbox-kit-spec 示例](https://github.com/docker/sandbox-kit-spec/tree/main/examples)包含可以学习和改编的完整套件：

- [Claude Code 混入](https://github.com/docker/sandbox-kit-spec/tree/main/examples/claude-mixin)包含额外的身份验证选项、会话存储和代理说明。
- [GitHub CLI](https://github.com/docker/sandbox-kit-spec/tree/main/examples/gh)打包 `gh` 及其依赖项以及网络规则、凭据和代理说明。
- [每日消息](https://github.com/docker/sandbox-kit-spec/tree/main/examples/motd)在单文件混入中使用内联 Dockerfile 和构建参数。

有关从源构建工具、运行设置脚本和其他可重用方法的示例，请参阅[套件创作模式](/ai/sandboxes/customize/author/patterns)。
