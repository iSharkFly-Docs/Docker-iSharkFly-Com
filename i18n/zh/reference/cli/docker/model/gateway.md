---
title: docker model gateway
description: 运行与 OpenAI 兼容的 LLM 网关
---

# docker model gateway

**描述：** 运行与 OpenAI 兼容的 LLM 网关

**用法：** `docker model gateway`

## 描述

`docker model gateway` 启动一个本地与 OpenAI 兼容的 HTTP 网关，将请求路由到一个或多个配置的 LLM 提供商。它将 Docker Model Runner 作为一流提供商支持，同时还支持 Ollama、OpenAI、Anthropic、Groq、Mistral、Azure OpenAI 以及许多其他与 OpenAI 兼容的端点。

网关通过 YAML 文件进行配置，该文件声明模型列表、提供商路由、负载均衡、重试和回退策略。

### 配置文件格式

```yaml
model_list:
  - model_name: <暴露给客户端的别名>
    params:
      model: <提供商>/<上游模型名称>
      api_base: <可选的基础 URL 覆盖>
      api_key: <可选的密钥或 os.environ/VAR_NAME>

general_settings:
  master_key: <客户端需要的可选 API 密钥>
  num_retries: <可选的整数，默认为 0>
  fallbacks:
    - <主别名>: [<回退别名>, ...]
```

`params` 下的 `model` 字段使用 `provider/model-name` 格式。
支持的提供商前缀包括：`docker_model_runner`、`openai`、
`anthropic`、`ollama`、`groq`、`mistral`、`together_ai`、`deepseek`、
`fireworks_ai`、`openrouter`、`perplexity`、`xai`、`nvidia_nim`、
`cerebras`、`sambanova`、`deepinfra`、`azure`、`azure_ai`、`vllm`、
`lm_studio`、`huggingface`。

API 密钥可以内联提供、作为 `os.environ/VAR_NAME` 引用或作为
`${VAR_NAME}` 引用。网关会自动解析众所周知的环境变量
（例如 `OPENAI_API_KEY`、`ANTHROPIC_API_KEY`）。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-c`, `--config` |  | YAML 配置文件的路径 |
| `--host` | `0.0.0.0` | 要绑定的主机地址 |
| `-p`, `--port` | `4000` | 监听端口 |
| `-v`, `--verbose` |  | 启用详细（调试）日志记录 |

## 示例

### 将请求路由到 Docker Model Runner

```yaml
model_list:
  - model_name: smollm2
    params:
      model: docker_model_runner/ai/smollm2
      api_base: http://localhost:12434/engines/llama.cpp/v1
```

```console
$ docker model gateway --config config.yaml
```

网关在 `http://0.0.0.0:4000` 上启动。使用任何与 OpenAI 兼容的客户端发送请求：

```console
$ curl http://localhost:4000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
      "model": "smollm2",
      "messages": [{"role": "user", "content": "Hello"}]
    }'
```

### 将请求路由到具有回退的多个提供商

```yaml
model_list:
  - model_name: fast
    params:
      model: groq/llama-3.1-8b-instant
      api_key: os.environ/GROQ_API_KEY
  - model_name: smart
    params:
      model: openai/gpt-4o
      api_key: os.environ/OPENAI_API_KEY
  - model_name: local
    params:
      model: docker_model_runner/ai/smollm2
      api_base: http://localhost:12434/engines/llama.cpp/v1

general_settings:
  num_retries: 2
  fallbacks:
    - fast: [local]
    - smart: [fast, local]
```

```console
$ docker model gateway --config config.yaml --port 8080
```

### 使用 API 密钥保护网关

```yaml
model_list:
  - model_name: smollm2
    params:
      model: docker_model_runner/ai/smollm2
      api_base: http://localhost:12434/engines/llama.cpp/v1

general_settings:
  master_key: os.environ/GATEWAY_API_KEY
```

```console
$ GATEWAY_API_KEY=my-secret docker model gateway --config config.yaml
```

然后客户端必须将密钥作为 Bearer 令牌或通过 `x-api-key` 头传递：

```console
$ curl http://localhost:4000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{"model": "smollm2", "messages": [{"role": "user", "content": "Hi"}]}'
```

### 使用自定义主机和端口

```console
$ docker model gateway --config config.yaml --host 127.0.0.1 --port 9000
```

### 启用调试日志记录

```console
$ docker model gateway --config config.yaml --verbose
```
