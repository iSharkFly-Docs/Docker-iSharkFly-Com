---
title: 安装
description: 几分钟内让 Docker Agent 在您的系统上运行起来。
---

# 安装

_几分钟内让 Docker Agent 在您的系统上运行起来。_

## 前提条件

- 通过提供商 API 密钥、账户登录、[Docker Model Runner](/ai/docker-agent/providers/dmr/) 或[编码工具](/ai/docker-agent/features/harnesses/)访问模型
- **可选：**[Docker Desktop](https://www.docker.com/products/docker-desktop/) — 用于运行容器化的 MCP 工具和 Docker Model Runner

## Docker Desktop（预安装）

从 [Docker Desktop 4.63](/desktop/release-notes#4630) 开始，**Docker Agent 已经可用**。无需单独安装——只需打开终端并运行：

```bash
$ docker agent version
```

> [!TIP]
> Docker Desktop 捆绑了 Docker Agent 并保持其更新。这是最简单的入门方式，特别是如果您想使用 Docker MCP 工具和 Docker Model Runner。

## Homebrew（macOS / Linux）

使用 [Homebrew](https://brew.sh/) 安装 Docker Agent：

```bash
# 安装
$ brew install docker-agent

# 验证
$ docker-agent version
```

您还可以将 Docker Agent 安装为 docker CLI 插件，方法是将 `docker-agent` 二进制文件复制到 `~/.docker/cli-plugins`。然后您可以运行 `docker agent version`。

## 下载二进制发行版

从 GitHub Releases 页面下载适用于 Windows、macOS 和 Linux 的[预构建二进制发行版](https://github.com/docker/docker-agent/releases)。

### macOS / Linux

```bash
# 下载最新版本
OS=$(uname -s | tr '[:upper:]' '[:lower:]')
ARCH=$(uname -m); case "$ARCH" in x86_64) ARCH=amd64;; aarch64) ARCH=arm64;; esac
curl -L "https://github.com/docker/docker-agent/releases/latest/download/docker-agent-${OS}-${ARCH}" -o docker-agent
chmod +x docker-agent
sudo mv docker-agent /usr/local/bin/
docker-agent version

# 或者，不移动到 /usr/local/bin：
mkdir -p ~/.docker/cli-plugins
sudo mv docker-agent ~/.docker/cli-plugins
docker agent version
```

### Windows

从[发布页面](https://github.com/docker/docker-agent/releases)下载 `docker-agent-windows-amd64.exe`，将其重命名为 `docker-agent.exe` 并添加到您的 PATH。或者您可以将其移动到 `~/.docker/cli-plugins`

## 可选的自动更新

当 Docker Agent 从独立的 GitHub 发布二进制文件安装时，您可以通过将 `DOCKER_AGENT_AUTO_UPDATE` 设置为真值（`1`、`true`、`yes` 或 `on`）来选择启用自动更新：

```bash
# 为单个命令启用
DOCKER_AGENT_AUTO_UPDATE=1 docker agent run

# 或为当前 shell 会话启用
export DOCKER_AGENT_AUTO_UPDATE=1
docker agent run
```

启用自动更新后，Docker Agent 会在正常命令运行前检查最新的 GitHub 发布版本。如果存在更新版本且您的会话是交互式的，Docker Agent 会询问您是否要安装它或继续运行当前版本。当答案是肯定的（或会话是非交互式的，例如 CI 或管道输入，在这种情况下更新会自动进行），它会下载适合您操作系统和架构的资源，验证发布提供的 SHA-256 摘要/校验和，替换当前二进制文件，并使用相同的参数重新启动命令。

自动更新具有故障安全机制：如果检查、下载、验证、安装或重启失败，Docker Agent 会继续运行当前二进制文件。版本/帮助/补全命令和 Docker CLI 插件元数据握手不会触发自动更新。

> [!NOTE]
> **包管理器安装**
>
> Docker Desktop 和 Homebrew 已经管理 Docker Agent 的更新。当您以这种方式安装 Docker Agent 时，请优先使用这些更新机制。自动更新主要用于独立发布的二进制文件。

## 从源代码构建

要获取最新功能或参与贡献，请从源代码构建：

### 前提条件

- [Go 1.27](https://go.dev/dl/) 或更高版本
- [Task](https://taskfile.dev/installation/)（构建工具）
- [golangci-lint](https://golangci-lint.run/docs/welcome/install/local/)（用于代码检查）

```bash
# 克隆仓库
git clone https://github.com/docker/docker-agent.git
cd docker-agent

# 构建二进制文件
task build

# 二进制文件位于 ./bin/docker-agent
./bin/docker-agent --help
```

> [!TIP]
> **在 Windows 上构建**
>
> 在 Windows 上，使用 `task build-local` 而不是 `task build`。这会使用 Docker Buildx 在 Docker 容器内构建二进制文件，避免了 Windows 特定的工具链设置和 CGo 交叉编译问题。输出目录为 `./dist`。

## 设置 API 密钥

对于使用 API 密钥的提供商，将密钥设置为环境变量。账户登录和本地模型选项在[设置模型](/ai/docker-agent/getting-started/set-up-a-model/)中介绍：

```bash
# 根据您的提供商选择一个（或多个）
export OPENAI_API_KEY="sk-..."           # OpenAI
export ANTHROPIC_API_KEY="sk-ant-..."    # Anthropic
export GOOGLE_API_KEY="AI..."            # Google Gemini（或 GEMINI_API_KEY）
export GITHUB_TOKEN="ghp-..."            # GitHub Copilot（需要 copilot 范围的 PAT）
export MISTRAL_API_KEY="..."             # Mistral
export OPENROUTER_API_KEY="..."          # OpenRouter
```

请参阅[提供商凭据](/ai/docker-agent/providers/overview/#provider-credentials)获取支持的提供商和认证方法的完整列表。

> [!NOTE]
> 您只需要为您在代理 YAML 中配置的提供商设置密钥。如果您使用 Docker Model Runner (DMR)，则不需要 API 密钥——模型在本地运行。

## 验证安装

```bash
# 检查版本
$ docker agent version

# 运行默认代理
$ docker agent run

# 或从 OCI 注册表运行代理
$ docker agent run myorg/agent:tag
```

## 下一步

- [**快速入门**](/ai/docker-agent/getting-started/quickstart/) — 在 5 分钟内创建并运行您的第一个代理。
- [**故障排除**](/ai/docker-agent/guides/troubleshooting/) — 遇到问题？调试模式、常见问题和解决方案。
