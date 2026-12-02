---
title: RAG 工具
description: 为您的智能体提供文档知识库访问，支持后台索引、多种检索策略和混合搜索。
---

# RAG 工具

_为您的智能体提供文档知识库访问，支持后台索引、多种检索策略和混合搜索。_

## 概述

`rag` 工具集让智能体在响应前搜索您的文档以找到相关信息。知识库在配置顶部的 `rag:` 下声明一次，然后通过 `type: rag, ref: <name>` 从任何智能体引用。Docker Agent 支持：

- **后台索引**——文件自动索引，更改时重新索引
- **多种策略**——语义嵌入、BM25 关键字搜索和 LLM 增强搜索
- **混合搜索**——结合策略与结果融合以获得最佳结果
- **重排序**——使用专门的模型重新评分结果以提高相关性

当文档集合太大而无法直接内联，或在回合/会话之间被重复查询时，RAG 是应该采用的策略——请参阅[选择大输入策略](/ai/docker-agent/guides/headless/#choosing-a-large-input-strategy)了解它与 `@`/`/attach` 附件和提示文件的比较。

## 快速开始

```yaml
rag:
  my_docs:
    tool:
      description: "技术文档"
    docs: [./documents, ./some-doc.md]
    strategies:
      - type: chunked-embeddings
        embedding_model: openai/text-embedding-3-small
        database: ./docs.db
        vector_dimensions: 1536

agents:
  root:
    model: openai/gpt-4o
    instruction: |
      您可以访问知识库。使用它来回答问题。
    toolsets:
      - type: rag
        ref: my_docs
```

### 在智能体之间共享知识库

当多个智能体引用同一知识库时，它们共享一个索引。
Docker Agent 对每个文档索引一次，运行单个文件监视器，
并对更改的文件重新嵌入一次，无论有多少智能体使用它。嵌入
调用受知识库自己的 `max_embedding_concurrency` 限制，
而不是按智能体数量乘以。

引用仅在解析为相同配置
和相同凭据时共享索引。覆盖 `name:` 的引用，或使用
不同凭据加载的会话，获得自己的索引。共享知识库的后台索引
不归属于任何会话。

```yaml
agents:
  researcher:
    model: anthropic/claude-sonnet-4-5
    toolsets:
      - type: rag
        ref: my_docs   # 共享一个索引...
  writer:
    model: anthropic/claude-sonnet-4-5
    toolsets:
      - type: rag
        ref: my_docs   # ...与此引用
```

## 检索策略

### 分块嵌入（语义搜索）

使用嵌入模型查找语义相似的内容。最适合理解意图、同义词和释义。

```yaml
strategies:
  - type: chunked-embeddings
    embedding_model: openai/text-embedding-3-small
    database: ./vector.db
    vector_dimensions: 1536
    similarity_metric: cosine_similarity
    threshold: 0.5
    limit: 10
    embedding_batch_size: 50
    chunking:
      size: 1000
      overlap: 100
```

支持的嵌入提供商：**OpenAI**（和 OpenAI 兼容的自定义提供商）、**DMR**、**Google Gemini**（请参阅[嵌入](/ai/docker-agent/providers/google/#embeddings)）。`vector_dimensions` 必须匹配模型的输出大小，例如 `openai/text-embedding-3-small` 为 1536，`google/gemini-embedding-2` 为 3072。

### 语义嵌入（LLM 增强）

在嵌入之前使用 LLM 生成每个块的语义摘要，捕获含义和意图。最适合代码搜索和理解实现。

```yaml
strategies:
  - type: semantic-embeddings
    embedding_model: openai/text-embedding-3-small
    vector_dimensions: 1536
    chat_model: openai/gpt-4o-mini
    database: ./semantic.db
    ast_context: true # 在提示中包含 AST 元数据
    chunking:
      size: 1000
      code_aware: true # AST 感知分块
```

> [!NOTE]
> **权衡**
>
> 语义嵌入提供更高质量的检索，但索引更慢（每个块一次 LLM 调用）和额外的 API 成本。

### BM25（关键字搜索）

使用 BM25 算法的传统关键字匹配。最适合精确术语、技术术语和代码标识符。

```yaml
strategies:
  - type: bm25
    database: ./bm25.db
    k1: 1.5 # 词频饱和
    b: 0.75 # 长度归一化
    threshold: 0.3
    limit: 10
    chunking:
      size: 1000
      overlap: 100
```

## 混合搜索

结合多种策略以获得最佳结果。策略并行运行，结果融合在一起：

```yaml
rag:
  hybrid:
    docs: [./docs]
    strategies:
      - type: chunked-embeddings
        embedding_model: openai/text-embedding-3-small
        database: ./vector.db
        vector_dimensions: 1536
        limit: 20
        chunking: { size: 1000, overlap: 100 }
      - type: bm25
        database: ./bm25.db
        limit: 15
        chunking: { size: 1000, overlap: 100 }
    results:
      fusion:
        strategy: rrf # 倒数排名融合
        k: 60
      deduplicate: true
      limit: 5
```

## 融合策略

| 策略   | 最适合                          | 描述                                                        |
| ---------- | --------------------------------- | ------------------------------------------------------------------ |
| `rrf`      | 通用（推荐）         | 倒数排名融合——基于排名，无需分数归一化 |
| `weighted` | 已知性能特征 | 对策略进行不同加权（例如，嵌入：0.7，BM25：0.3）   |
| `max`      | 相同评分尺度                | 取任何策略的最大分数                          |

## 重排序

使用专门的模型重新评分检索到的文档以提高相关性：

```yaml
results:
  reranking:
    model: openai/gpt-4o-mini
    top_k: 10 # 仅重排序前 10 个
    threshold: 0.3 # 重排序后的最低分数
    criteria: |
      优先考虑官方文档而非博客文章。
      偏好最新信息和实际示例。
  limit: 5
```

支持的重排序提供商：**DMR**（原生 `/rerank` 端点）、**OpenAI**、**Anthropic**、**Gemini**。

## 代码感知分块

对于源代码，启用基于 AST 的分块以保持函数和方法完整：

```yaml
chunking:
  size: 2000
  code_aware: true # 使用 tree-sitter 进行基于 AST 的分块
```

> [!NOTE]
> **语言支持**
>
> 目前支持 Go（`.go`）文件。将添加更多语言。对于不支持的文件类型，回退到纯文本分块。

## 索引失败、重试和退避

当知识库启动失败时——因为嵌入提供商正在限制
您的请求或返回瞬时服务器错误——Docker Agent 以有界指数退避间隔重试
尝试，而不是在每个智能体回合都敲击提供商。

### 触发退避的条件

对于 **RAG 索引**，根据失败的不同，工具集门控在两个不同的信号上触发：

- **HTTP 429（速率限制）**在*第一次*
  失败时中止整个索引运行——继续只会继续敲击要求
  退避的提供商——该中止错误立即到达门控。
- **HTTP 408（请求超时）和固定的 5xx 集**（`500, 502, 503, 504,
  529`）否则按文件处理：单个文件的瞬时
  失败被跳过，以便运行可以继续索引其余文件。但如果运行中**没有
  文件成功索引**——每个尝试的文件都命中这些
  可重试状态之一——运行将其视为持续的后端
  失败而不是一次性故障，并显示错误以便门控
  在下一回合触发（在
  [#4097](https://github.com/docker/docker-agent/issues/4097) 中修复；之前
  只有 429 到达门控）。

| 失败类型 | 行为 |
|---|---|
| HTTP 429（速率限制） | 在第一次失败时中止运行；退避：下次尝试延迟 |
| HTTP 408 或 5xx，仅限于某些文件 | 按文件跳过；运行成功，无退避（已索引文件持久化，失败的下次运行重试） |
| HTTP 408 或 5xx，影响每个文件 | 运行失败；退避：下次尝试延迟 |
| 其他失败（配置错误、认证、无法识别的 4xx） | 快速失败：每回合立即重试，无额外延迟 |
| 上下文取消或智能体关闭 | 立即：无延迟 |

> [!NOTE]
> 此触发集（429 始终，408/5xx 在每个文件都持续时）是
> 特定于 RAG/嵌入路径的。其他工具集类型针对
> 同一门控有自己的触发集——例如，远程 MCP 工具集在 408 和相同
> 固定 5xx 集上控制每次连接尝试（不仅仅是持续运行）（请参阅
> [MCP 启动失败行为](/ai/docker-agent/tools/mcp/#lifecycle-auto-restart-profiles)），
> A2A 工具集以相同方式控制其智能体卡片获取（请参阅
> [A2A 启动失败行为](/ai/docker-agent/tools/a2a/#startup-failure-behaviour)）。

### 重试策略和参数

退避是**带加性抖动的有界指数**：

- **基础延迟**：15 秒
- **最大延迟**：最多约 6 分钟（5 分钟上限加上最多 20% 加性抖动）
- **增长**：每次连续可重试失败后翻倍（15s → 30s → 1m → 2m → 4m → 5m）
- **抖动**：每次等待是 `[nominal, 1.2×nominal]` 范围内的随机值（加性 0-20%）
  以便并发知识库源分散其重试并避免
  一起敲击提供商
- **Retry-After 覆盖**：如果嵌入提供商响应带有 `Retry-After`
  头，该提示覆盖计算的延迟（上限为 5 分钟最大值，
  应用相同的加性抖动以分散并发重试）

门控是轻量级的挂钟检查——它不创建后台线程或
计时器。Stop 命令或智能体关闭立即生效，无论
退避窗口还剩多少。

### 长时间索引运行

启动任何工具集——包括 RAG——受 30 秒*等待*预算
（`tools.DefaultStartTimeout`）限制：如果工具集的 `Start` 在
30 秒内没有返回，调用者停止等待，回合继续进行而没有该工具集的
工具，就像卡住的 MCP 服务器一样。此预算存在于
检测永远不会启动的工具集；它不是索引本身的截止时间。

大型知识库可能合法地需要比 30 秒更长的时间来索引。
与其在 30 秒时中止正在进行的索引——这会丢弃
正在处理的文件尚未提交的任何嵌入——RAG
工具集以与其
文件监视器已经分离相同的方式将索引从调用者的等待预算中分离。当 30 秒预算到期时：

- 当前回合继续进行而没有 RAG 工具（现有的"启动时间过长"
  警告和 TUI 进度事件仍然适用）。
- 索引继续在后台运行。
- 完成索引的文件按文件原子持久化（文件要么
  完全索引要么不变——请参阅 #4073/#4158），因此进度
  永远不会因此预算而丢失。
- 后续回合的 `Start` 调用拾取工具集：如果索引已完成，
  工具立即可用；如果它仍在运行，该回合也
  继续进行而没有工具。

这是一个**可见的行为变化**：以前在旧
30 秒窗口内完成索引（因此在第一个回合就提供工具）的知识库，现在在索引
完成后碰巧发生的任何回合上这样做。如果索引在 30 秒内完成，则没有变化。

`indexing_timeout` 限制索引本身，独立于 30 秒等待
预算——它存在只是为了让挂起的提供商连接无法永久锁定知识库的
索引锁：

```yaml
rag:
  codebase:
    indexing_timeout: 2h # Go duration；"0s" = 无限制；默认 30m
    docs: [./knowledge-base]
    strategies:
      - type: chunked-embeddings
        embedding_model: openai/text-embedding-3-small
```

- 默认：省略时为 `30m`。
- `0s` 表示无限制。负值在配置验证时被拒绝。
- 到期是普通超时，不是提供商错误：它**不**触发
  上述退避门控，下一回合的 `Start` 立即恢复索引
  而不是等待冷却。已持久化的文件保留；未完成的文件在恢复时重新索引。
- 分离索引运行*期间*来自提供商的 429/408/5xx 不受
  任何这些影响——它仍然中止运行并触发退避
  门控，与上述完全相同。

### 操作影响

**之前**：速率受限的知识库在每个智能体回合重新索引——
`max_indexing_concurrency × max_embedding_concurrency` 并发提供商调用
可以在毫秒内重新启动，很容易触发知识库和智能体自己的模型调用的速率限制。

**之后**：重试被间隔和抖动，以便提供商有空间恢复
然后再进行下次尝试。智能体继续使用任何其他未受影响的工具集工作。

### 您将看到的内容

- 当知识库首次启动失败时，Docker Agent 记录一条警告。
  中间的重复失败仅在调试级别记录，因此您不会
  在每个回合都被警报淹没。恢复故意是静默的——
  工具出现在智能体的工具列表中是索引成功的信号。
- 知识库工具在索引成功之前不会出现在智能体的工具列表中。成功启动是静默的——工具被列出，智能体使用它。

### 排查重复的 429/5xx/408 错误

如果您在日志中看到持续的 `429`、`5xx` 或 `408` 错误：

1. **检查提供商速率限制。**您的嵌入 API 密钥可能有较低的每分钟请求
   配额。升级计划或使用不同的 API 密钥可能有帮助。
2. **减少并发。**chunked-embeddings 和 semantic-embeddings 策略
   接受 `max_indexing_concurrency`（默认 `3`）和 `max_embedding_concurrency`
   （默认 `3`）参数。降低这些可以减少同时请求：

   ```yaml
   rag:
     docs:
       docs: [./knowledge-base]
       strategies:
         - type: chunked-embeddings
           max_indexing_concurrency: 1
           max_embedding_concurrency: 1
   ```

3. **使用配额更高的模型。**某些提供商在
   特定嵌入模型层上提供更高的速率限制。

## 调试 RAG

启用调试日志以查看检索详情：

```bash
$ docker agent run config.yaml --debug --log-file debug.log
```

查找日志标签：`[RAG Manager]`、`[Chunked-Embeddings Strategy]`、`[BM25 Strategy]`、`[RRF Fusion]`、`[Reranker]`。

**永久模型错误提前中止。**如果嵌入模型、语义 LLM 模型或重排序模型返回永久错误（HTTP 400、401、404 或 429——无效配置、错误认证、未知模型或速率限制），Docker Agent 将模型配置视为无效并立即停止，而不是重试注定失败的请求：

- **索引**——整个索引运行在第一次永久失败后中止（包括 429）。错误显示在日志中，以便您立即知道模型名称或 API 密钥是否错误，而不是静默产生不完整的结果。
- **重排序**——永久错误（包括 429）永久禁用管理器生命周期内的重排序器。后续查询回退到未重排序的结果。只有瞬时错误（5xx、超时）回退并在下次查询时重试。

> [!TIP]
> **示例**
>
> 请参阅 GitHub 仓库中的 [RAG 示例](https://github.com/docker/docker-agent/tree/main/examples/rag)获取完整的可运行配置。

## 配置参考

### 顶级 RAG 字段

| 字段              | 类型     | 默认 | 描述                                                                                                                                    |
| ------------------ | -------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `docs`             | []string | —       | 文档路径/目录（跨策略共享）                                                                          |
| `description`      | string   | —       | 此 RAG 源的人类可读描述                                                                                                  |
| `respect_vcs`      | boolean  | `true`  | 索引文档时遵守 `.gitignore` 文件                                                                             |
| `indexing_timeout` | string   | `30m`   | 单次索引运行的上限，与 30 秒工具集启动等待预算分开；`0s` = 无限制。请参阅[长时间索引运行](#long-indexing-runs) |
| `strategies`       | []object | —       | 检索策略配置数组                                                                                     |
| `results`          | object   | —       | 后处理：融合、重排序、去重、最终限制                                                                 |

### Chunked-Embeddings 策略

| 字段                       | 类型   | 默认             | 描述                                                  |
| --------------------------- | ------ | ------------------- | ------------------------------------------------------------ |
| `embedding_model`           | string | —                   | **必需。**嵌入模型引用                      |
| `database`                  | string | —                   | 本地 SQLite 数据库路径                                |
| `vector_dimensions`         | int    | —                   | 嵌入维度（例如，text-embedding-3-small 为 1536） |
| `similarity_metric`         | string | `cosine_similarity` | 相似度度量                                            |
| `threshold`                 | float  | `0.5`               | 最小相似度分数（0-1）                               |
| `limit`                     | int    | `5`                 | 此策略的最大结果数                               |
| `embedding_batch_size`      | int    | `50`                | 每个嵌入请求的块数                                 |
| `max_embedding_concurrency` | int    | `3`                 | 最大并发嵌入请求数                            |
| `max_indexing_concurrency`  | int    | `3`                 | 最大并发文件索引任务数                           |
| `chunking.size`             | int    | `1500`              | 块大小（字符）（设置 `code_aware` 时为 `4000`）   |
| `chunking.overlap`          | int    | `75`                | 块之间的重叠（字符）                         |
| `chunking.code_aware`       | bool   | `false`             | 基于 AST 的分块（仅限 Go 文件）                           |

### Semantic-Embeddings 策略

| 字段                      | 类型   | 默认    | 描述                                                        |
| -------------------------- | ------ | ---------- | ------------------------------------------------------------------ |
| `embedding_model`          | string | —          | **必需。**嵌入模型引用                            |
| `chat_model`               | string | —          | **必需。**用于生成语义摘要的 LLM                |
| `vector_dimensions`        | int    | —          | **必需。**嵌入维度                                 |
| `database`                 | string | —          | 本地 SQLite 数据库路径                                      |
| `semantic_prompt`          | string | (内置) | 自定义提示模板（`${path}`、`${content}`、`${ast_context}`） |
| `ast_context`              | bool   | `false`    | 在提示中包含 tree-sitter AST 元数据                        |
| `threshold`                | float  | `0.5`      | 最小相似度分数（0-1）                                     |
| `limit`                    | int    | `5`        | 最大结果数                                                        |
| `max_indexing_concurrency` | int    | `3`        | 最大并发文件索引数                                       |
| `chunking.size`            | int    | `1500`     | 块大小（字符）（设置 `code_aware` 时为 `4000`）         |
| `chunking.overlap`         | int    | `75`       | 块之间的重叠                                             |
| `chunking.code_aware`      | bool   | `false`    | 基于 AST 的分块                                                 |

### BM25 策略

| 字段              | 类型   | 默认 | 描述                                     |
| ------------------ | ------ | ------- | ----------------------------------------------- |
| `database`         | string | —       | 本地 SQLite 数据库路径                   |
| `k1`               | float  | `1.5`   | 词频饱和（建议 1.2-2.0） |
| `b`                | float  | `0.75`  | 长度归一化（0-1）                      |
| `threshold`        | float  | `0.0`   | 最小 BM25 分数                              |
| `limit`            | int    | `5`     | 最大结果数                                     |
| `chunking.size`    | int    | `1500`  | 块大小（字符）                        |
| `chunking.overlap` | int    | `75`    | 块之间的重叠                          |

### Results（后处理）

| 字段                 | 类型   | 默认 | 描述                                                 |
| --------------------- | ------ | ------- | ----------------------------------------------------------- |
| `fusion.strategy`     | string | `rrf`   | 融合方法：`rrf`、`weighted` 或 `max`                  |
| `fusion.k`            | int    | `60`    | RRF 排名常数                                           |
| `deduplicate`         | bool   | `true`  | 删除重复结果                                    |
| `limit`               | int    | `15`    | 最终结果数                                     |
| `include_score`       | bool   | `false` | 在结果中包含相关性分数                         |
| `return_full_content` | bool   | `false` | 返回完整文档内容而不仅是匹配的块 |
| `reranking.model`     | string | —       | 重排序模型引用                                   |
| `reranking.top_k`     | int    | (`limit`) | 仅重排序前 K 个结果。设置时默认为结果 `limit`。  |
| `reranking.threshold` | float  | `0.5`   | 重排序后的最低相关性分数                     |
| `reranking.criteria`  | string | —       | 重排序模型的自定义相关性指导           |
