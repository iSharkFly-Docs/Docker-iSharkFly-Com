---
title: docker model search
description: 在 Docker Hub 和 HuggingFace 上搜索模型
---

# docker model search

**描述：** 在 Docker Hub 和 HuggingFace 上搜索模型

**用法：** `docker model search [OPTIONS] [TERM]`

## 描述

从 Docker Hub（ai/ 命名空间）和 HuggingFace 搜索模型。

如果未提供搜索词，则列出所有可用模型。
如果提供了搜索词，则按名称/描述过滤模型。

示例：
  docker model search                       # 列出 Docker Hub 上的可用模型
  docker model search llama                 # 搜索包含 "llama" 的模型
  docker model search --source=all          # 同时搜索 Docker Hub 和 HuggingFace
  docker model search --source=huggingface  # 仅搜索 HuggingFace
  docker model search --limit=50 phi        # 使用自定义限制进行搜索
  docker model search --json llama          # 以 JSON 格式输出

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--json` |  | 以 JSON 格式输出结果 |
| `-n`, `--limit` | `32` | 要显示的最大结果数 |
| `--source` | `all` | 搜索源：all、dockerhub、huggingface |
