---
title: IDE 和工具集成
description: 配置流行的 AI 编程助手和工具以使用 Docker Model Runner 作为后端。
---

# IDE 和工具集成

Docker Model Runner 可以作为流行 AI 编程助手和开发工具的本地后端。本指南展示如何配置常见工具以使用在 DMR 中运行的模型。

## 前提条件

在配置任何工具之前：

1. 在 Docker Desktop 或 Docker Engine 中[启用 Docker Model Runner](/ai/model-runner/get-started#enable-docker-model-runner)。
2. 启用 TCP 主机访问：
   - Docker Desktop：在设置 > AI 中启用 **host-side TCP support**，或运行：
     ```console
     $ docker desktop enable model-runner --tcp 12434
     ```
   - Docker Engine：TCP 默认在端口 12434 上启用。
3. 拉取模型：
   ```console
   $ docker model pull ai/qwen2.5-coder
   ```

> [!TIP]
> 
> 许多模型（如 `gpt-oss`）的默认上下文大小为 4,096 个 token，这对编程任务来说是有限制的。
> 您可以使用更大的上下文窗口重新打包它：
>
> ```console
> $ docker model pull gpt-oss
> $ docker model package --from ai/gpt-oss --context-size 32000 gpt-oss:32k
> ```
> 或者，ai/glm-4.7-flash、ai/qwen2.5-coder 和 ai/devstral-small-2 等模型
> 默认具有 128K 上下文，无需重新打包即可使用。

## Cline（VS Code）

[Cline](https://github.com/cline/cline) 是 VS Code 的 AI 编程助手。

### 配置

1. 打开 VS Code 并进入 Cline 扩展设置。
2. 选择 **OpenAI Compatible** 作为 API 提供商。
3. 配置以下设置：

| 设置 | 值 |
|---------|-------|
| Base URL | `http://localhost:12434/engines/v1` |
| API Key | `not-needed`（或任何占位符值） |
| Model ID | `ai/qwen2.5-coder`（或您首选的模型） |

> [!IMPORTANT]
> 基础 URL 末尾必须包含 `/engines/v1`。不要包含尾部斜杠。

### Cline 故障排除

如果 Cline 无法连接：

1. 验证 DMR 正在运行：
   ```console
   $ docker model status
   ```

2. 直接测试端点：
   ```console
   $ curl http://localhost:12434/engines/v1/models
   ```

3. 如果运行基于 Web 的版本，请检查是否已配置 CORS：
   - 在 Docker Desktop 设置 > AI 中，将您的来源添加到 **CORS Allowed Origins**

## Continue（VS Code / JetBrains）

[Continue](https://continue.dev) 是一个开源 AI 代码助手，适用于 VS Code 和 JetBrains IDE。

### 配置

编辑您的 Continue 配置文件（`~/.continue/config.json`）：

```json
{
  "models": [
    {
      "title": "Docker Model Runner",
      "provider": "openai",
      "model": "ai/qwen2.5-coder",
      "apiBase": "http://localhost:12434/engines/v1",
      "apiKey": "not-needed"
    }
  ]
}
```

### 使用 Ollama 提供商

Continue 还支持 Ollama 提供商，它也适用于 DMR：

```json
{
  "models": [
    {
      "title": "Docker Model Runner (Ollama)",
      "provider": "ollama",
      "model": "ai/qwen2.5-coder",
      "apiBase": "http://localhost:12434"
    }
  ]
}
```

## Cursor

[Cursor](https://cursor.sh) 是一个 AI 驱动的代码编辑器。

### 配置

1. 打开 Cursor 设置（Cmd/Ctrl + ,）。
2. 导航到 **Models** > **OpenAI API Key**。
3. 配置：

   | 设置 | 值 |
   |---------|-------|
   | OpenAI API Key | `not-needed` |
   | Override OpenAI Base URL | `http://localhost:12434/engines/v1` |

4. 在模型下拉菜单中，输入您的模型名称：`ai/qwen2.5-coder`

> [!NOTE]
> 某些 Cursor 功能可能需要具有特定能力的模型（例如函数调用）。
> 使用 `ai/qwen2.5-coder` 或 `ai/llama3.2` 等功能强大的模型以获得最佳效果。

## Zed

[Zed](https://zed.dev) 是一个具有 AI 功能的高性能代码编辑器。

### 配置

编辑您的 Zed 设置（`~/.config/zed/settings.json`）：

```json
{
  "language_models": {
    "openai": {
      "api_url": "http://localhost:12434/engines/v1",
      "available_models": [
        {
          "name": "ai/qwen2.5-coder",
          "display_name": "Qwen 2.5 Coder (DMR)",
          "max_tokens": 8192
        }
      ]
    }
  }
}
```

## Open WebUI

[Open WebUI](https://github.com/open-webui/open-webui) 为本地模型提供类似 ChatGPT 的界面。

有关详细的设置说明，请参阅 [Open WebUI 集成](/ai/model-runner/openwebui-integration)。

## Aider

[Aider](https://aider.chat) 是一个用于终端的 AI 结对编程工具。

### 配置

设置环境变量或使用命令行标志：

```bash
export OPENAI_API_BASE=http://localhost:12434/engines/v1
export OPENAI_API_KEY=not-needed

aider --model openai/ai/qwen2.5-coder
```

或在单个命令中：

```console
$ aider --openai-api-base http://localhost:12434/engines/v1 \
        --openai-api-key not-needed \
        --model openai/ai/qwen2.5-coder
```

## LangChain

### Python

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    base_url="http://localhost:12434/engines/v1",
    api_key="not-needed",
    model="ai/qwen2.5-coder"
)

response = llm.invoke("Write a hello world function in Python")
print(response.content)
```

### JavaScript/TypeScript

```typescript
import { ChatOpenAI } from "@langchain/openai";

const model = new ChatOpenAI({
  configuration: {
    baseURL: "http://localhost:12434/engines/v1",
  },
  apiKey: "not-needed",
  modelName: "ai/qwen2.5-coder",
});

const response = await model.invoke("Write a hello world function");
console.log(response.content);
```

## LlamaIndex

```python
from llama_index.llms.openai_like import OpenAILike

llm = OpenAILike(
    api_base="http://localhost:12434/engines/v1",
    api_key="not-needed",
    model="ai/qwen2.5-coder"
)

response = llm.complete("Write a hello world function")
print(response.text)
```

## OpenCode

[OpenCode](https://opencode.ai/) 是一个开源编程助手，旨在直接集成到开发者工作流中。它支持多个模型提供商，并提供灵活的配置系统，便于在它们之间切换。

### 配置

1. 安装 OpenCode（参见[文档](https://opencode.ai/docs/#install)）
2. 在 OpenCode 配置中引用 DMR，可以在 `~/.config/opencode/opencode.json` 进行全局配置，或在项目根目录的 `opencode.json` 文件中进行项目特定配置
   ```json
   {
     "$schema": "https://opencode.ai/config.json",
     "provider": {
       "dmr": {
         "npm": "@ai-sdk/openai-compatible",
         "name": "Docker Model Runner",
         "options": {
           "baseURL": "http://localhost:12434/v1"
         },
         "models": {
           "ai/qwen2.5-coder": {
             "name": "ai/qwen2.5-coder"
           },
           "ai/llama3.2": {
             "name": "ai/llama3.2"
           }
         }
       }
     }
   }
   ```
3. 在 OpenCode 中选择您想要的模型

您可以在[这篇 Docker 博客文章](https://www.docker.com/blog/opencode-docker-model-runner-private-ai-coding/)中找到更多详情

## Claude Code

[Claude Code](https://claude.com/product/claude-code) 是 [Anthropic](https://www.anthropic.com/) 的代理式编程命令行工具。它运行在您的终端中，理解您的代码库，并通过自然语言命令执行日常任务、解释复杂代码和处理 Git 工作流。

### 配置

1. 安装 Claude Code（参见[文档](https://code.claude.com/docs/en/quickstart#step-1-install-claude-code)）
2. 使用 `ANTHROPIC_BASE_URL` 环境变量将 Claude Code 指向 DMR。在 Mac 或 Linux 上，您可以这样做，例如如果您想使用 `gpt-oss:32k` 模型：
    ```bash
    ANTHROPIC_BASE_URL=http://localhost:12434 claude --model qwen2.5-coder
    ```
    在 Windows（PowerShell）上，您可以这样做：
    ```powershell
    $env:ANTHROPIC_BASE_URL="http://localhost:12434"
    claude --model gpt-oss:32k
    ```

> [!TIP]
>
> 为避免每次都设置变量，请将其添加到您的 shell 配置文件（`~/.bashrc`、`~/.zshrc` 或等效文件）：
>
> ```shell
> export ANTHROPIC_BASE_URL=http://localhost:12434
> ```

您可以在[这篇 Docker 博客文章](https://www.docker.com/blog/run-claude-code-locally-docker-model-runner/)中找到更多详情

> [!NOTE]
>
> 虽然本页面上的其他集成使用 [OpenAI 兼容 API](/ai/model-runner/api-reference#openai-compatible-api)，但 DMR 也提供了此处使用的 [Anthropic 兼容 API](/ai/model-runner/api-reference#anthropic-compatible-api)。

## 常见问题

### "Connection refused" 错误

1. 确保 Docker Model Runner 已启用并正在运行：
   ```console
   $ docker model status
   ```

2. 验证 TCP 访问已启用：
   ```console
   $ curl http://localhost:12434/engines/v1/models
   ```

3. 检查是否有其他服务正在使用端口 12434。

4. 如果您在 WSL 中运行工具并想通过 `localhost` 连接到主机上的 DMR，这可能无法直接工作。将 WSL 配置为使用[镜像网络](https://learn.microsoft.com/en-us/windows/wsl/networking#mirrored-mode-networking)可以解决此问题。

### "Model not found" 错误

1. 验证模型已被拉取：
   ```console
   $ docker model list
   ```

2. 使用包含命名空间的完整模型名称（例如 `ai/qwen2.5-coder`，而不是仅 `qwen2.5-coder`）。

### 响应缓慢或超时

1. 对于首次请求，模型需要加载到内存中。后续请求会更快。

2. 考虑使用较小的模型或调整上下文大小：
   ```console
   $ docker model configure --context-size 4096 ai/qwen2.5-coder
   ```

3. 检查可用的系统资源（RAM、GPU 内存）。

### CORS 错误（基于 Web 的工具）

如果使用基于浏览器的工具，请将来源添加到 CORS 允许的来源：

1. Docker Desktop：设置 > AI > CORS Allowed Origins
2. 添加您工具的 URL（例如 `http://localhost:3000`）

## 按用例推荐的模型

| 用例 | 推荐模型 | 备注 |
|----------|-------------------|-------|
| 代码补全 | `ai/qwen3-coder` | 针对编程任务优化，具有大上下文窗口 |
| 代理式编程 | `ai/devstral-small-2` | 适合 Claude Code 和 OpenCode 等工具 |
| 通用助手 | `ai/llama3.2` | 能力平衡 |
| 小型/快速 | `ai/smollm2` | 低资源使用 |
| 嵌入 | `ai/all-minilm` | 用于 RAG 和语义搜索 |

## 下一步

- [API 参考](/ai/model-runner/api-reference) - 完整的 API 文档
- [配置选项](/ai/model-runner/configuration) - 调整模型行为
- [Open WebUI 集成](/ai/model-runner/openwebui-integration) - 设置 Web 界面
