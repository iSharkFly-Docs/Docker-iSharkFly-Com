---
title: 构建代理工作负载
description: 从您自己的 Linux 基础镜像构建模式 v3 代理工作负载，准备其沙箱环境，并配置凭据和代理说明。
---

# 构建代理工作负载

> **可用性：** 早期访问

构建一个在您选择的 Linux 基础镜像上运行 Claude Code 的套件。您将安装代理，使其能够访问 Anthropic API，并为您的团队添加模型设置和说明。结果是一个 v3 工作负载套件，您可以在本地运行或发布供其他人使用。您可以按照相同的步骤处理其他代理或您组织的自有基础镜像。

本教程准备整个环境，从系统包到启动代理的命令。如果您已经有合适的代理镜像，请参阅[打包现有代理镜像](/ai/sandboxes/customize/author/base-images#package-an-existing-agent-image)。要将已发布的代理套件与工具组合，请[创作套件集](/ai/sandboxes/customize/author/kit-sets)。

如果您正在开始使用套件，请阅读[创作套件](/ai/sandboxes/customize/author/)了解您将创建的文件的介绍。字段定义在[上游 v3 规范](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md)中。

## 准备套件目录

您需要 `sbx`、带有 Buildx 的 Docker 和 Anthropic API 密钥。在您希望代理工作的项目旁边创建一个目录：

```console
$ mkdir claude-team
```

完成的目录包含三个文件：

```text
claude-team/
├── claude-team.yaml
├── claude-team.dockerfile
└── context.md
```

Dockerfile 安装代理并设置运行它的命令。YAML 文件（称为描述符）告诉 Docker Sandboxes 代理运行时需要什么，如网络访问和凭据。Markdown 文件包含代理的说明。给 YAML 文件和 Dockerfile 在扩展名前使用相同的名称，以便构建可以找到这两个文件。

此套件使用 v3，独立于内置的 `claude` 套件。您添加的任何混入也必须使用 v3。

## 使用您自己的基础镜像

本教程从 Red Hat Universal Base Image (UBI) 9 开始。以下步骤添加沙箱需要的工具、用户帐户和证书。您可以使用另一个 Linux 镜像，包括您组织维护的镜像。根据该镜像调整包和帐户命令，遵循相同的[基础镜像要求](/ai/sandboxes/customize/author/base-images#base-image-requirements)。

### 安装系统包

使用基础镜像和包创建 `claude-team/claude-team.dockerfile`：

```dockerfile [claude-team/claude-team.dockerfile]
FROM registry.access.redhat.com/ubi9/ubi:9.8

USER root
RUN dnf install -y bash ca-certificates curl-minimal git shadow-utils tar gzip \
    && dnf clean all
```

Bash 运行 shell 命令，Git 访问源仓库，curl 使用 CA 证书进行 HTTPS 请求。其余包创建代理的用户帐户并解压其安装程序。在此处添加您的项目需要的任何编译器、库或其他工具。

### 创建代理帐户

沙箱需要 UID 1000 的非 root `agent` 用户，主目录为 `/home/agent`。将以下内容追加到 Dockerfile 以创建该帐户和工作区、配置和状态的可写目录：

```dockerfile [追加到 claude-team/claude-team.dockerfile]
RUN groupadd --gid 1000 agent \
    && useradd --uid 1000 --gid 1000 --create-home --shell /bin/bash agent \
    && mkdir -p /home/agent/workspace /home/agent/.local/bin \
        /home/agent/.local/share /home/agent/.local/state \
        /home/agent/.config/claude-team /home/agent/.docker/sandbox/locks \
    && chown -R agent:agent /home/agent
```

在构建期间创建这些目录使代理在 Docker Sandboxes 挂载工作区和存储之前成为它们的所有者。在此示例中，代理不使用 `sudo` 运行，因此在 Dockerfile 中安装系统包。对依赖于单个沙箱的设置使用 install 钩子。

### 准备证书信任

来自沙箱的 HTTPS 请求通过代理。Docker Sandboxes 在启动时将代理的证书颁发机构 (CA) 添加到沙箱的受信任证书中。UBI 将其证书保存在与 `sbx` 使用的不同路径。将它们复制到预期路径，然后告诉工具使用该文件，以便它们信任公共证书和代理：

```dockerfile [追加到 claude-team/claude-team.dockerfile]
RUN update-ca-trust \
    && mkdir -p /usr/local/share/ca-certificates /etc/ssl/certs \
    && cp /etc/pki/tls/certs/ca-bundle.crt /etc/ssl/certs/ca-certificates.crt

ENV SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt \
    CURL_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt \
    REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt \
    NODE_EXTRA_CA_CERTS=/etc/ssl/certs/ca-certificates.crt
```

如果您在构建期间添加企业 CA 证书，请在运行 `update-ca-trust` 和复制捆绑包之前将它们添加到 `/etc/pki/ca-trust/source/anchors/`。对于另一个发行版，使用其证书管理命令和源捆绑包路径。

### 准备 shell 环境

在一个 shell 中导出的环境变量不会自动在另一个 shell 中可用。给代理一个文件，让它可以保存变量供以后的 shell 会话使用。以下行创建该文件并安排登录、交互和非交互 Bash shell 读取它：

```dockerfile [追加到 claude-team/claude-team.dockerfile]
RUN touch /etc/sandbox-persistent.sh \
    && chown agent:agent /etc/sandbox-persistent.sh \
    && chmod 0644 /etc/sandbox-persistent.sh \
    && printf '%s\n' '. /etc/sandbox-persistent.sh' \
        > /etc/profile.d/sandbox-persistent.sh \
    && printf '%s\n' '. /etc/sandbox-persistent.sh' >> /home/agent/.bashrc

ENV HOME=/home/agent \
    PATH="/home/agent/.local/bin:${PATH}" \
    BASH_ENV=/etc/sandbox-persistent.sh
```

`BASH_ENV` 告诉非交互式 Bash 读取该文件。您稍后将在教程中包含代理使用它的说明。

## 将代理构建到镜像中

将以下内容追加到 Dockerfile 以作为 `agent` 安装 Claude Code 并设置其启动命令：

```dockerfile [追加到 claude-team/claude-team.dockerfile]
USER agent
ENV CLAUDE_ENV_FILE=/etc/sandbox-persistent.sh \
    IS_SANDBOX=1
ARG CLAUDE_VERSION
RUN curl -fsSL https://claude.ai/install.sh -o /tmp/install-claude.sh \
    && bash /tmp/install-claude.sh "${CLAUDE_VERSION}" \
    && rm /tmp/install-claude.sh

WORKDIR /home/agent/workspace
ENTRYPOINT ["claude", "--settings", "/home/agent/.config/claude-team/settings.json"]
CMD []
```

以 `agent` 身份安装将 Claude Code 放在 `/home/agent/` 下，该用户可以访问它。`CLAUDE_ENV_FILE` 将 Claude Code 指向您为持久环境变量准备的文件。您将在下一步的描述符中设置 `CLAUDE_VERSION`。

Dockerfile 还设置用户、工作目录、环境变量和启动命令。`CMD []` 清除从基础镜像继承的任何参数。`--settings` 选项加载您为每个沙箱选择的模型。您将在[编写模型设置](#编写模型设置)中创建其设置文件。

从此镜像创建的每个沙箱都获得相同的 Claude Code 二进制文件。接下来的步骤配置 Docker Sandboxes 如何运行它。您添加的任何混入都必须使用 v3 并包含与此工作负载的操作系统和架构兼容的工具。

## 描述工作负载及其输入

创建 `claude-team/claude-team.yaml`。首先标识工作负载并声明两个参数：

- `version` 选择在镜像构建期间安装的 Claude Code 版本。
- `model` 选择创建沙箱时使用的模型。

```yaml [claude-team/claude-team.yaml]
# syntax=docker/sandbox-kit:3
schemaVersion: "3"
kind: workload
displayName: Team Claude Code
description: Claude Code with team defaults and API-key authentication

args:
  version:
    default: "2.1.278"
    pattern: '^[0-9]+\.[0-9]+\.[0-9]+$'
    buildArg: CLAUDE_VERSION
  model:
    default: sonnet
    enum: [sonnet, opus, haiku]

provides: ["claude@${{ kit.args.version }}"]
```

`version` 设置 Dockerfile 的 `CLAUDE_VERSION` 构建参数。构建根据 `pattern` 检查版本，然后将其包含在 `provides` 中，以便其他套件可以检查安装的 Claude Code 版本。

`model` 让您在创建每个沙箱时选择模型。选择进入设置文件，因此它不会更改已安装的代理。

## 允许访问 API

安装代理后，下一步是让它访问 Anthropic API。在 `claude-team.yaml` 的顶级添加 `capabilities` 列表，在 `provides` 之后：

```yaml [添加到 claude-team/claude-team.yaml]
capabilities:
  - type: com.docker.sandbox/sbx@1
  - type: com.docker.sandbox/network-policy@1
    config:
      runtime:
        allow:
          - api.anthropic.com:443
```

网络规则允许在沙箱运行时向 Anthropic API 发出 HTTPS 请求。在 Dockerfile 中下载 Claude Code 使用构建器的网络，因此不需要这里的规则。

`sbx@1` 条目声明工作负载准备好让 `sbx` 管理代理的启动。有关此要求的 shell 和用户帐户，请参阅[声明代理启动契约](/ai/sandboxes/customize/author/base-images#declare-the-agent-launch-contract)。

## 声明凭据

Claude Code 可以到达 API，但它还需要进行身份验证。添加凭据功能以告诉 Docker Sandboxes 要使用哪个密钥以及如何将其包含在请求中。您将在套件之外的主机上存储密钥。

将此条目追加到同一个 `capabilities` 列表：

```yaml [追加到 capabilities 下]
  - type: com.docker.sandbox/credential@1
    description: Anthropic API access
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

沙箱在 `ANTHROPIC_API_KEY` 中接收占位符。当 Claude Code 向 `api.anthropic.com` 发出请求时，主机代理将真实 API 密钥插入 `x-api-key` 头中。密钥保留在主机上。您将在启动套件时提供其值并批准其使用。

## 编写模型设置

Dockerfile 的启动命令读取 `/home/agent/.config/claude-team/settings.json`。使用生命周期功能创建该文件，其中包含为沙箱选择的模型。

将此条目追加到 `capabilities`：

```yaml [追加到 capabilities 下]
  - type: com.docker.sandbox/lifecycle@1
    config:
      files:
        - path: /home/agent/.config/claude-team/settings.json
          content: |
            {"model": "${{ kit.args.model }}"}
          mode: "0644"
```

Docker Sandboxes 填入选择的 `model` 并在 Claude Code 启动之前写入文件。在此时创建文件让每个沙箱可以使用相同的镜像使用不同的模型。

Docker Sandboxes 在运行 install 钩子后以 UID 1000 写入这些文件。使用代理可以写入的绝对路径，如此示例。Shell 变量如 `$HOME` 在路径中不会扩展。

## 添加代理说明

套件还可以为 Claude Code 提供关于环境的说明。将以下 Markdown 保存在描述符和 Dockerfile 旁边：

```markdown [claude-team/context.md]
## Team workflow

Read the project's README before changing code. Run the project's checks
before reporting a task complete, and report any checks you couldn't run.

Claude Code is installed in this sandbox. Its additional settings are at
`/home/agent/.config/claude-team/settings.json`.

Use `/etc/sandbox-persistent.sh` for environment exports needed by later
Bash commands. Keep shell completion scripts out of that file because
non-interactive commands also source it.
```

将代理上下文条目追加到 `capabilities` 以包含这些说明：

```yaml [追加到 capabilities 下]
  - type: com.docker.sandbox/agent-context@1
    config:
      filename: CLAUDE.md
      contentFile: ./context.md
```

构建将 `context.md` 包含在镜像中。当沙箱运行时，`sbx` 在挂载工作区的父目录中写入 `CLAUDE.md` 文件。该文件将 Claude Code 指向您的 `context.md`。项目中的 `CLAUDE.md` 保持原位。

如此示例，使用 `contentFile` 将较长的说明保存在单独的 Markdown 文件中。您也可以使用 `content` 而不是 `contentFile` 直接在工作负载的描述符中编写说明。有关来自多个套件的说明如何协同工作，请参阅[运行时访问和说明](/ai/sandboxes/customize/use-kits#runtime-access-and-instructions)。

## 存储密钥并运行

在主机上存储您的 Anthropic API 密钥：

```console
$ sbx secret set anthropic
```

从包含 `claude-team` 的目录启动套件：

```console
$ sbx run --name claude-team ./claude-team
```

`sbx` 构建套件，将您的当前目录挂载为工作区，并启动 Claude Code。要在另一个项目上工作，请将其路径追加到命令。当提示时，批准套件使用您存储的密钥的请求，然后按照 Claude Code 的首次运行提示操作。代理需要存储的密钥和您的批准才能使用它。请参阅[凭据绑定](/ai/sandboxes/configuration/credentials#credential-bindings)。

创建沙箱时选择不同的模型：

```console
$ sbx run --name claude-team-opus ./claude-team \
    --kit-arg claude-team.model=opus
```

`claude-team` 前缀与本地套件目录的名称匹配。Docker Sandboxes 检查 `opus` 是否是 `enum` 中的选择之一，然后在 Claude Code 启动之前将其写入设置文件。

## 迭代和发布

编辑描述符、Dockerfile 或上下文文件，并创建另一个具有不同名称的沙箱来测试更改：

```console
$ sbx run --name claude-team-test-2 ./claude-team
```

重新启动现有沙箱不会获取您的编辑。要在本地尝试另一个代理版本，请更新描述符中的 `args.version.default` 并创建另一个沙箱。

`sbx` 在本地构建保持可用且源文件和套件参数未更改时重用本地构建。未使用的构建可能在[七天后被清理](/ai/sandboxes/customize/use-kits#choose-a-kit-source)，可能需要在以后使用时恢复或重建。更改源文件或套件参数可能触发构建，即使对于仅影响沙箱设置的参数如 `model` 也是如此。BuildKit 仍然可以重用未更改的镜像层。

### 发布工作负载

当套件准备好共享时，登录到 Docker Hub，然后使用 Docker Buildx 构建并推送它。将 `<NAMESPACE>` 替换为您可以推送的 Docker Hub 命名空间：

```console
$ docker login
$ docker buildx build ./claude-team \
    --file ./claude-team/claude-team.yaml \
    --tag docker.io/<NAMESPACE>/claude-team:1.0.0 \
    --push
```

`--file` 选项告诉 Buildx 读取描述符。其 `syntax` 行选择套件前端，它读取配套 Dockerfile 并将描述符包含在已发布的镜像中。要发布不同的代理版本，请添加 `--build-arg version=<CLAUDE_VERSION>`。此标志使用套件参数名称 `version`，描述符将其映射到 Dockerfile 的 `CLAUDE_VERSION`。

通过其镜像引用运行已发布的套件：

```console
$ sbx run --name claude-team-shared docker.io/<NAMESPACE>/claude-team:1.0.0
```

有关多平台镜像和分发详情，请参阅[构建和分发套件](/ai/sandboxes/customize/author/distribute)。要了解如何将工具与其工作负载分开打包，请参阅[构建工具混入](/ai/sandboxes/customize/author/tool-mixins)。该教程也打包 Claude Code，因此请将其混入与 shell 工作负载一起使用。将其与此工作负载组合会给出两个提供 `claude` 的套件，Docker Sandboxes 会拒绝。您还可以将已发布的工作负载包含在[套件集](/ai/sandboxes/customize/author/kit-sets)中，并在那里添加设置和说明。工作负载仍然定义如何准备基础镜像、安装代理和启动它。
