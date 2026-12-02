---
title: 随机数工具
description: 生成带有智能体选择边界的随机整数。
---

# 随机数工具

`random` 工具集暴露 `random_int`，它生成智能体选择的最小值和最大值之间的均匀随机
整数，**两端包含**。它
不需要外部依赖，不修改文件或外部状态。

## 配置

```yaml
agents:
  root:
    model: openai/gpt-5-mini
    instruction: 使用 random_int 掷骰子和做随机选择。
    toolsets:
      - type: random
```

边界是工具调用参数，不是工具集配置：智能体在
每次调用时选择它们。

## 参数

| 参数 | 类型 | 必需 | 描述 |
| --- | --- | --- | --- |
| `min` | integer | ✓ | 包含的最小值。 |
| `max` | integer | ✓ | 包含的最大值；必须大于或等于 `min`。 |

工具返回生成的整数。支持负边界，
将 `min` 设置为等于 `max` 返回该值。边界必须适合有符号
64 位整数。缺少边界或 `min > max` 产生错误。

对于六面骰子，智能体调用：

```json
{"min": 1, "max": 6}
```

对于抛硬币，使用 `min: 0` 和 `max: 1` 并将结果映射到正面或反面。

成功的抽取可以重复相同的参数而不会触发重复调用
循环检测。失败的调用仍然计入该限制。要限制
模型回合数，设置智能体的 `max_iterations`；它默认为无限制。

请参阅 [`examples/random.yaml`](https://github.com/docker/docker-agent/blob/main/examples/random.yaml)
获取可运行的示例。
