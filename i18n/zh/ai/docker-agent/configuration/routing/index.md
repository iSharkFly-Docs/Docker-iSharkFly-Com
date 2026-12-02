---
title: 模型路由
description: 根据用户消息的内容将请求路由到不同的模型。
---

# 模型路由

_根据用户消息的内容将请求路由到不同的模型。_

## 概述

模型路由允许您定义一个"路由器"模型，根据用户的消息自动选择最佳的底层模型。这对于成本优化、专门处理或跨模型的负载均衡很有用。

> [!NOTE]
> **工作原理**
>
> Docker Agent 对用户消息和示例短语进行分词，移除常见的英语停用词，并使用内存中的 BM25 匹配器对词汇术语重叠进行排名。具有最佳匹配示例的路由获胜，该模型处理请求。

## 配置

在任何模型定义中添加 `routing` 规则。模型的 `provider`/`model` 字段在没有路由匹配时成为后备：

```yaml
models:
  smart_router:
    # 没有路由规则匹配时的后备模型
    provider: openai
    model: gpt-5-mini

    # 路由规则
    routing:
      - model: anthropic/claude-sonnet-4-5
        examples:
          - "编写详细的技术文档"
          - "帮我设计这个系统的架构"
          - "审查此代码的安全问题"
          - "解释这个复杂的算法"

      - model: openai/gpt-5
        examples:
          - "生成一些创意想法"
          - "写一个关于...的故事"
          - "帮我头脑风暴"
          - "想出一些名字"

      - model: openai/gpt-5-mini
        examples:
          - "现在几点了"
          - "把这个转换成 JSON"
          - "简单的数学计算"
          - "翻译这个词"

agents:
  root:
    model: smart_router
    description: 具有智能模型路由的助手
    instruction: 你是一个有帮助的助手。
```

## 成本和归属

路由的轮次按服务它们的模型定价和归属，使用其目录费率或 `cost:` 表以及适用时响应的服务层级。路由器的 `cost:` 表不会覆盖匹配目标的定价。当没有规则匹配时，路由器的基础模型和计费覆盖适用。

## 路由规则

每个路由规则有：

| 字段 | 类型 | 必需 | 描述 |
| --- | --- | --- | --- |
| `model` | string | ✓ | 目标模型（内联格式或 `models` 部分的引用） |
| `examples` | array | ✓ | 应该路由到此模型的示例短语 |

## 匹配行为

路由器：

1. 从对话中提取最后一条用户消息
2. 使用全文搜索搜索所有示例
3. 按路由聚合匹配分数（每个路由的最佳分数获胜）
4. 选择总体分数最高的路由
5. 如果没有找到好的匹配，则回退到基础模型

> [!TIP]
> **编写好的示例**
>
> - 使用捕捉意图的多样化措辞
> - 包含用户实际使用的关键词
> - 每个路由添加 5-10 个示例以获得最佳效果
> - 示例不需要是相同的句子，但必须与请求共享有意义的术语 — 路由不使用嵌入或语义相似性

## 用例

### 成本优化

将简单查询路由到更便宜的模型：

```yaml
models:
  cost_optimizer:
    provider: openai
    model: gpt-5-mini # 便宜的后备
    routing:
      - model: anthropic/claude-sonnet-4-5
        examples:
          - "复杂分析"
          - "详细研究"
          - "多步推理"
```

### 专业模型

将编码任务路由到代码专业模型：

```yaml
models:
  task_router:
    provider: openai
    model: gpt-5-mini # 通用后备
    routing:
      - model: anthropic/claude-sonnet-4-5
        examples:
          - "写代码"
          - "调试这个函数"
          - "审查我的实现"
          - "修复这个 bug"
      - model: openai/gpt-5
        examples:
          - "写一篇博客文章"
          - "帮我写作"
          - "总结这个文档"
```

### 负载均衡

在来自不同提供者的等效模型之间分配负载：

```yaml
models:
  load_balancer:
    provider: openai
    model: gpt-5-mini
    routing:
      - model: anthropic/claude-sonnet-4-5
        examples:
          - "第一种请求模式"
          - "另一种请求类型"
      - model: google/gemini-2.5-flash
        examples:
          - "不同的请求模式"
          - "替代查询风格"
```

## 调试

启用调试日志以查看路由决策：

```bash
$ docker agent run config.yaml --debug
```

查找类似以下的日志条目：

```text
"Rule-based router selected model" router=smart_router selected_model=anthropic/claude-sonnet-4-5
"Route matched" model=anthropic/claude-sonnet-4-5
```

> [!WARNING]
> **限制**
>
> - 路由只考虑最后一条用户消息，而不是完整的对话上下文
> - 非常短的消息可能匹配不好 — 仔细考虑您的后备
> - 每个路由的模型创建单独的提供者连接
