---
title: 变体
description: 在一个代理文件中包含命名变体，在运行时作为 YAML 补丁启用。
---

# 变体

_在一个代理文件中包含命名变体，在运行时作为 YAML 补丁启用。_

## 概述

变体是在代理文件本身的顶级 `flavors` 部分声明的命名 YAML 补丁。启用变体会在解析配置之前将其补丁应用到文档的其余部分，因此一个文件可以包含多个变体 — 用于本地运行的更便宜模型、用于 CI 的额外工具、用于调试的更详细指令 — 而无需复制整个配置。

```yaml
agents:
  root:
    model: claude
    instruction: 你是一个有帮助的助手。

models:
  claude:
    provider: anthropic
    model: claude-sonnet-5

flavors:
  cheap:
    models:
      claude:
        model: claude-haiku-4-5
```

使用可重复的 `--flavor` 标志启用变体：

```bash
$ docker agent run agent.yaml --flavor cheap
```

该标志适用于运行代理的每个命令 — `run`、`chat`、`eval`、`serve api`、`serve a2a`、`serve mcp` — 顺序很重要：补丁按请求变体的顺序应用，每个都在前一个结果之上。

```bash
$ docker agent run agent.yaml --flavor cheap --flavor verbose
```

文件未定义的变体会被忽略（带有调试日志），因此您可以在代理集群中启用相同的变体集，每个文件只响应它声明的名称。从 OCI 或 URL 引用加载的外部子代理会收到相同的启用变体。

## 合并语义

补丁遵循 [JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7386) 语义，对数组有两个扩展：

| 补丁值 | 效果 |
| --- | --- |
| 对象 | 递归合并到现有对象中。 |
| 标量或数组 | 替换现有值。 |
| `null` | 删除键。 |
| 以 `+` 结尾的键 | 将项目附加到现有数组（标量首先提升为单元素数组）。 |
| 以 `-` 结尾的键 | 从数组或对象中移除匹配的条目。 |

### 合并和替换

对象补丁只触及它命名的键 — 兄弟项保持不变：

```yaml
flavors:
  verbose:
    agents:
      root:
        instruction: 详细解释你的推理。  # model、tools 等保持不变
```

### 删除键

将其设置为 `null`：

```yaml
flavors:
  no-limit:
    models:
      claude:
        max_tokens: null
```

### 追加到数组

普通数组会整体替换。要添加条目，请在键后加 `+`：

```yaml
agents:
  root:
    toolsets:
      - type: think

flavors:
  with-shell:
    agents:
      root:
        toolsets+:
          - type: shell
```

使用 `--flavor with-shell` 时，根代理同时获得 `think` 和 `shell`。

### 追加到指令

代理 `instruction` 可以是字符串列表，用空行连接。由于 `+` 将标量提升为单元素数组，变体可以扩展系统提示而无需重复它：

```yaml
agents:
  root:
    instruction: 你是一个有帮助的助手。

flavors:
  terse:
    agents:
      root:
        instruction+:
          - 用一句话回答。
```

使用 `--flavor terse` 时，指令变为：

```text
你是一个有帮助的助手。

用一句话回答。
```

### 移除条目

在键后加 `-`。补丁值中的每个项目选择要移除的内容：

- 从**数组**中：标量移除相等的元素；对象移除它部分匹配的每个元素（匹配器的所有键必须以匹配的值存在）。
- 从**对象**中：项目是要删除的键名。

```yaml
flavors:
  slim:
    agents:
      root:
        toolsets-:
          - type: shell   # 删除每个 shell 工具集，无论如何配置
        sub_agents-:
          - checker       # 按值删除
    models-:
      - spare             # 删除命名的模型定义
```

> [!NOTE]
> `+` 和 `-` 后缀在变体补丁中是保留的：补丁不能设置以任一字符结尾的字面键。基础文档不受影响。

## 检查结果

`docker agent debug config` 打印运行时看到的完全配置。在配置后传递变体以打印解析后的配置，应用了补丁并删除了 `flavors` 部分：

```bash
$ docker agent debug config agent.yaml cheap with-shell
```

可重复的 `--flavor` 标志也可以工作，并与位置变体结合使用（标志值首先应用）。

## HCL

变体在 [HCL 配置](/ai/docker-agent/configuration/hcl/) 中也可以工作，作为标记块。追加/移除运算符需要在对象表达式中使用带引号的属性名：

```hcl
flavors "with-shell" {
  agents = {
    root = {
      "toolsets+" = [{ type = "shell" }]
    }
  }
}
```

## 注意事项

- 变体需要配置架构版本 13 或更高版本；旧版本会拒绝 `flavors` 键并提示升级顶级 `version` 字段。使用 `+` 追加到字符串（例如 `instruction+`）需要版本 15。
- 补丁在验证之前应用，因此带变体的配置与手写配置的验证方式完全相同。
- `docker agent share push` 发布原始文档，包括 `flavors` 部分，因此推送代理的消费者也可以启用其变体。
