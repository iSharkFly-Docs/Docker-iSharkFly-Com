---
title: Claude Code
description: |-
  在 Docker 沙盒中使用 Claude Code，包括身份验证、本地模型、配置和 YOLO 模式，用于 AI 辅助开发。
---

# Claude Code

以下说明适用于本地沙盒。有关云身份验证和使用，请参阅[云代理身份验证](/ai/sandboxes/cloud/credentials)和[使用云沙盒](/ai/sandboxes/cloud/usage)。

官方文档：[Claude Code](https://code.claude.com/docs)

## 快速开始

通过指向项目目录在沙盒中启动 Claude Code：

```console
$ sbx run claude ~/my-project
```

要在当前目录中使用特定提示启动 Claude：

```console
$ sbx run --name my-sandbox claude -- "Add error handling to the login function"
```

`--` 之后的所有内容直接传递给 Claude Code。您也可以使用 `-- "$(cat prompt.txt)"` 从文件中管道传入提示。

要创建[无挂载沙盒](/ai/sandboxes/usage#choose-a-workspace)，使用不带工作空间路径的 `sbx create`，然后按名称附加。

## 在删除沙盒后保留对话

要在删除和重新创建本地沙盒时保留 Claude Code 对话，请在创建沙盒时添加其会话混入。有关命令和恢复对话的步骤，请参阅[保留 Claude Code 和 Codex 对话](/ai/sandboxes/customize/use-kits#preserve-claude-code-and-codex-conversations)。

## 身份验证

对于默认的 Anthropic 模型，Claude Code 需要 Anthropic API 密钥或 Claude 订阅。对于其他模型，请参阅[使用本地模型](#use-a-local-model)。

**API 密钥**：使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储您的密钥：

```console
$ sbx secret set anthropic
```

**Claude 订阅**：如果未设置 API 密钥，请在 Claude Code 内使用 `/login` 命令通过 OAuth 进行身份验证。

## 配置

沙盒不会从主机获取用户级配置，如 `~/.claude`。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

### 远程控制

要在沙盒内使用 Claude Code 的 `/remote-control` 命令，请启用 [`claude.remoteControl`](/ai/sandboxes/configuration/settings#clauderemotecontrol)：

```console
$ sbx settings set claude.remoteControl true
```

远程控制环境和会话凭证保留在主机上。Docker 沙盒不会将远程提供的环境变量或 MCP 配置传递到沙盒中。将 `claude.remoteControl` 设置为 `false` 以停止代理向运行中的沙盒提供远程控制凭证。

### Chrome 中的 Claude

Chrome 中的 Claude 允许沙盒化的 Claude Code 与主机浏览器中的标签页一起工作。默认关闭访问。要使用它：

1. 在主机浏览器中安装 Chrome 中的 Claude 扩展并登录。扩展和 Claude Code 的订阅 OAuth 登录使用相同的账户。您的组织必须允许该扩展。仅 API 密钥是不够的。
2. 在主机上，启用 [`claude.chrome`](/ai/sandboxes/configuration/settings#claudechrome)：

   ```console
   $ sbx settings set claude.chrome true
   ```

3. 在 Claude 沙盒中使用 `--chrome` 启动 Claude Code：

   ```console
   $ sbx run --name <sandbox-name> -- --chrome
   ```

要求 Claude 打开标签页、导航到页面或读取其内容。Docker 沙盒使用您存储的 Claude OAuth 登录对浏览器连接进行身份验证，而不会在沙盒内暴露令牌。

要阻止进一步的浏览器连接，请在主机上运行：

```console
$ sbx settings set claude.chrome false
```

这会阻止运行中沙盒的新连接，而无需重新创建它们。它不会结束已建立的浏览器连接。结束现有的 Claude 浏览器会话以撤销活动访问。

### 默认启动命令

如果没有额外参数，沙盒运行：

```text
claude --dangerously-skip-permissions
```

当第一个参数本身是标志（以 `-` 开头）时，`--` 之后的参数会添加到默认标志之后，因此 `--dangerously-skip-permissions` 被保留：

```console
$ sbx run --name <sandbox-name> -- -c   # 运行 claude --dangerously-skip-permissions -c
```

有关提示和子命令，请参阅[向代理传递参数](/ai/sandboxes/usage#pass-arguments-to-an-agent)。

有关可用选项，请参阅 [Claude Code CLI 参考](https://code.claude.com/docs/en/cli-reference)。

## 代理视图

Claude Code 的[代理视图](https://code.claude.com/docs/en/agent-view)启动在后台并行运行任务的会话。将其与[克隆模式](/ai/sandboxes/workflows/git#clone-mode)配对，以将其更改保留在沙盒内：

```console
$ sbx run --clone claude . -- agents
```

要在 `agents` 子命令中使用绕过权限模式，请显式传递标志：

```console
$ sbx run --clone claude . -- --dangerously-skip-permissions agents
```

对于同时任务，每个后台会话需要单独的工作树或克隆。仅分支不能隔离一个工作目录中的编辑。Claude Code 如何管理工作目录取决于任务、配置和项目说明。`--clone` 标志不控制此行为。要求 Claude Code 在沙盒内为每个任务创建单独的工作树。

要审查会话创建的分支，从主机获取 `sandbox-<sandbox-name>` 远程：

```console
$ git fetch sandbox-<sandbox-name>
$ git diff main..sandbox-<sandbox-name>/<branch>
```

有关克隆模式详细信息，请参阅 [Git 工作流程](/ai/sandboxes/workflows/git)。

## 基础镜像

沙盒使用 `docker/sandbox-templates:claude-code`。请参阅[基础镜像](/ai/sandboxes/customize/author/base-images)以在此基础上构建您自己的镜像。

## 使用本地模型

有关本地模型、托管提供商和自定义推理端点，请参阅[使用本地和托管模型](/ai/sandboxes/configuration/models)。
