---
title: docker model run
description: 运行模型并使用提交的提示词或聊天模式与其交互
---

# docker model run

**描述：** 运行模型并使用提交的提示词或聊天模式与其交互

**用法：** `docker model run MODEL [PROMPT]`

## 描述

当您运行模型时，Docker 会调用由 Model Runner 通过 Docker Desktop 托管的推理服务器 API 端点。模型将保持在内存中，直到请求另一个模型，或者达到预定义的不活动超时（当前为 5 分钟）。

您不必在从主机进程或容器内与特定模型交互之前使用 Docker model run。Model Runner 会透明地按需加载请求的模型，前提是该模型已被拉取并在本地可用。

您还可以在 Docker Desktop 仪表板中选择 **Models** 标签中的模型时使用聊天模式。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--color` | `no` | 使用彩色输出（auto\|yes\|no） |
| `--debug` |  | 启用调试日志记录 |
| `-d`, `--detach` |  | 在后台加载模型而不进行交互 |
| `--openaiurl` |  | 用于聊天的 OpenAI 兼容 API 端点 URL |
| `--websearch` |  | 在聊天期间启用网络搜索工具 |

## 示例

### 一次性提示

```console
docker model run ai/smollm2 "Hi"
```

输出：

```console
Hello! How can I assist you today?
```

### 交互式聊天

```console
docker model run ai/smollm2
```

输出：

```console
> Hi
Hi there! It's SmolLM, AI assistant. How can I help you today?
> /bye
```

### 预加载模型

```console
docker model run --detach ai/smollm2
```

这会将模型加载到内存中而不进行交互，确保后续请求获得最佳性能。
