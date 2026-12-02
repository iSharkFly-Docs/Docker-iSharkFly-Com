---
title: docker model bench
description: 在不同并发级别下对模型性能进行基准测试
---

# docker model bench

**描述：** 在不同并发级别下对模型性能进行基准测试

**用法：** `docker model bench MODEL`

## 描述

对模型性能进行基准测试，显示在不同并发级别下的每秒令牌数。

此命令默认运行一系列 1、2、4 和 8 个并发请求的基准测试，
测量模型可以生成的每秒令牌数（TPS）。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--concurrency` | `[1,2,4,8]` | 要测试的并发级别 |
| `--duration` | `30s` | 每个并发测试运行的持续时间 |
| `--json` |  | 以 JSON 格式输出结果 |
| `--prompt` | `Write a comprehensive 100 word summary on whales and their impact on society.` | 用于基准测试的提示 |
| `--timeout` | `5m0s` | 每个单独请求的超时时间 |
