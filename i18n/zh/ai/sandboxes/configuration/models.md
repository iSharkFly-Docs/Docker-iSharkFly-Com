---
title: 使用本地和托管模型
description: 为 Docker Sandboxes 中的 Claude Code、Codex 或 OpenCode 选择本地模型、托管提供商或自定义推理端点。
---

# 使用本地和托管模型

使用 `sbx run --model` 选择回答代理请求的模型和服务。代理在本地沙箱内运行。模型可以在您的主机上、托管提供商处或您配置的推理端点上运行。

本页介绍内置的 `claude`、`codex` 和 `opencode` 代理。选择支持代理所需工具调用和上下文长度的模型。云沙箱不支持 `--model`。

> [!NOTE]
> 模型选择是实验性的。在按照这些示例操作之前启用它。

## 捆绑的模型服务

Docker Sandboxes 包括 `llmman`，一个与 `sbx` 一起安装的模型管理工具。它为本地模型提供服务，并将请求转发到托管提供商或自定义端点。您不需要单独安装它。

默认情况下，Docker Sandboxes 守护进程在您的主机上启动 `llmman`，并在守护进程停止时停止它。启动时，`llmman` 会在需要时下载其 llama.cpp 运行时，因此首次启动需要网络访问来进行该下载。即使您没有使用 `--model`，服务也会启动。

服务在沙箱或 CLI 退出后继续运行。沙箱共享其模型存储和已加载的模型。

在 Linux 上，`llmman` 首先尝试使用 Docker 或 Podman 在容器中运行推理服务器。如果两者都不可用，它会尝试下载的二进制文件，然后是主机 `PATH` 上的 `llama-server`。

### 禁用捆绑服务

如果您不使用捆绑的模型服务，可以关闭它以跳过其运行时下载：

```console
$ sbx settings set model.server.enabled false
$ sbx daemon restart
```

重启守护进程以应用更改。如果守护进程未运行，settings 命令会首先启动它，因此服务可能会在您重启之前启动并开始下载。

关闭捆绑服务后，您仍然可以[使用 Ollama](#使用-ollama)。对于 `llmman` 管理的本地模型、托管提供商和自定义端点，请重新打开服务。

要重新启用捆绑服务：

```console
$ sbx settings set model.server.enabled true
$ sbx daemon restart
```

## 启用模型选择

在您的主机上运行以下命令：

```console
$ sbx settings set platform.allowExperimentalFeatures true
$ sbx settings set feature.model true
```

`--provider` 标志选择模型运行的位置：

| 提供商 | 模型目的地 |
| --- | --- |
| 省略，或 `llmman` | 由 `llmman` 管理的本地模型 |
| `ollama` | 主机上现有的 Ollama 安装 |
| 托管提供商 ID | `llmman` 支持的提供商，如 `openai` 或 `anthropic` |
| 来自 `model.providers` 的 ID | 您配置的端点 |

## 运行本地模型

将 GGUF 模型引用或简称传递给 `--model`：

```console
$ sbx run --model gemma4 claude
```

Docker Sandboxes 在需要时下载模型。模型在主机上运行，因此其内存和计算要求与沙箱的资源限制是分开的。将 `claude` 替换为 `codex` 或 `opencode` 以使用相同模型的另一个代理。

### 使用 Ollama

在您的主机上安装并启动 Ollama，然后使用 `--provider` 选择它：

```console
$ sbx run --model gemma4 --provider ollama claude
```

Docker Sandboxes 在 `localhost:11434` 连接到 Ollama。它不安装、启动或管理 Ollama 进程。

## 使用托管提供商

选择 `llmman` 支持的提供商和该提供商可用的模型。例如，在主机上存储您的 OpenAI API 密钥，然后使用 OpenAI 模型运行 Codex：

```console
$ sbx secret set openai
$ sbx run --provider openai --model gpt-5-nano codex
```

主机的 `llmman` 服务将请求转发到提供商。它不下载或运行托管模型。有关可用提供商及其 API 密钥变量名称，请参阅 [llmman 提供商文档](https://github.com/llmmanorg/llmman/blob/main/docs/providers.md)。

### 提供商身份验证

使用 `sbx secret set <PROVIDER_ID>` 存储 API 密钥，使用与 `--provider` 或 `--overflow-provider` 相同的 ID。这也适用于 `model.providers` 中定义的自定义提供商 ID。沙箱范围的密钥优先于全局密钥。

沙箱发送占位符代替密钥。主机代理仅在发送到主机 `llmman` 服务的请求的身份验证头中用存储的密钥替换它。该服务使用密钥来验证对所选提供商的请求。真实密钥保留在沙箱外部。

当您选择提供商时，Docker Sandboxes 会自动配置此注入。对于此工作流程，您不需要 `sbx secret set-custom` 或域注入规则。

> [!WARNING]
> 模型提供商凭据与其他沙箱凭据的保护方式不同。对于其他凭据，代理将注入限制在其配置的域。对于模型提供商，它改为将密钥提供给主机的 `llmman` 服务。该服务可以将密钥转发到它支持的其他端点；选择 `--provider` 不会将密钥限制在该提供商的端点。

如果没有存储的密钥可用，请在启动守护进程的主机 shell 中使密钥可用。对于自定义端点，使用 [`apiKeyEnv`](#连接自定义端点) 选择变量名称。

`llmman` 继承守护进程的环境。在该环境中设置或更改密钥后，从包含更新变量的 shell 运行 `sbx daemon restart`。这会重启模型服务并中断使用它的沙箱的模型请求。仅在运行 `sbx run --model` 的 shell 中设置变量不会更新已运行的服务。

使用存储的密钥可以避免重启守护进程以从其环境加载密钥。有关代理的默认身份验证流程，请参阅[管理凭据](/ai/sandboxes/configuration/credentials)。

## 连接自定义端点

使用 `model.providers` 连接到 OpenAI 或 Anthropic 兼容的推理端点，例如内部 GPU 服务器。端点必须从您的主机可达。

该设置是按提供商 ID 键入的 JSON 对象。在更改之前检查其现有值：

```console
$ sbx settings get model.providers
```

对于 OpenAI 兼容的端点，定义名为 `company` 的提供商：

```console
$ sbx settings set model.providers '{"company":{"url":"https://inference.example.com/v1","wire":"openai"}}'
```

将 URL 替换为您端点的基本 URL。设置 `model.providers` 会替换整个对象，因此包含您要保留的任何现有提供商。

| 字段 | 描述 |
| --- | --- |
| `url` | 必需的 HTTP 或 HTTPS 基本 URL，通常以 `/v1` 结尾。使用基本 URL，不带 `/chat/completions` 或 `/messages`。 |
| `wire` | 端点的 API 格式：`openai`（默认）或 `anthropic`。这描述端点，与您运行的代理无关。 |
| `apiKeyEnv` | 包含 API 密钥的可选主机环境变量的名称。当没有存储的提供商密钥可用时用作后备。 |
| `name` | 可选的显示名称。默认为提供商 ID。 |

如果端点需要 API 密钥，请使用提供商 ID（`company`）存储它。当您使用 `--provider` 选择该提供商时，Docker Sandboxes 会配置身份验证：

```console
$ sbx secret set company
$ sbx run --provider company --model <MODEL_NAME> claude
```

当您使用 `--model` 运行时，Docker Sandboxes 应用提供商配置。您可以对 `codex` 或 `opencode` 使用相同的提供商。

## 更改现有沙箱的模型

传递沙箱名称和您的模型选择：

```console
$ sbx run --name <SANDBOX_NAME> --model <MODEL_NAME> --provider <PROVIDER_ID>
```

更改模型会重新创建沙箱容器。工作区和套件拥有的卷会保留。省略 `--provider` 以选择由 `llmman` 管理的本地模型。

## 选择推理级别

将 `--variant` 与 `--model` 一起使用以选择模型支持的推理级别。例如，将 `<MODEL_NAME>` 替换为支持 `high` 推理努力的 OpenAI 模型以在该级别启动 Codex：

```console
$ sbx run --provider openai --model <MODEL_NAME> --variant high codex
```

可用值取决于模型和代理。推理级别为 `minimal`、`low`、`medium`、`high`、`xhigh` 和 `max`。某些模型支持 `none` 以禁用思考或 `thinking` 以启用它。省略 `--variant` 以使用默认值。

Claude Code 不支持 `none` 或 `minimal`。对于 Claude Code 和 Codex，`--variant` 需要附加会话，不能与 `--detach` 组合使用。在 OpenCode 中，它选择初始变体，您可以在 OpenCode 内部更改它。

## 使用另一个提供商处理较大的请求

将本地模型与另一个提供商配对以处理超出本地模型上下文容量的请求：

```console
$ sbx run --model gemma4 \
    --overflow-provider openai --overflow-model gpt-5-nano claude
```

在启动模型服务之前配置[提供商身份验证](#提供商身份验证)。您也可以使用 `model.providers` 中定义的提供商。两个溢出标志都是必需的，本地模型必须使用默认的 `llmman` 提供商。此选项不能与 `--provider ollama` 或使用 `--provider` 选择的托管提供商组合使用。

适合本地模型的请求保留在本地。路由到溢出提供商的请求将其内容发送到该端点，可能会产生提供商费用。
