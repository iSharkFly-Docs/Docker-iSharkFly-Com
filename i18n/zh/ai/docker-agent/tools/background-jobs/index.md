---
title: 后台作业工具
description: 运行和管理长时间运行的 shell 命令。
---

# 后台作业工具

_运行和管理长时间运行的 shell 命令。_

## 概述

`background_jobs` 工具集启动应在智能体继续其他工作时保持运行的 shell 命令，例如本地服务器、文件监视器、长时间构建或测试套件。它立即返回作业 ID，捕获每个作业最多 10 MB 的合并 stdout/stderr，并在智能体会话结束时终止所有正在运行的作业。

对于短的同步命令，使用 [`shell`](/ai/docker-agent/tools/shell/) 工具集。当智能体同时需要同步命令和长时间运行的进程时，添加两个工具集。

## 配置

```yaml
toolsets:
  - type: shell
  - type: background_jobs
```

### 选项

| 属性       | 类型    | 描述                                                                                                                                          |
| -------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `env`    | object  | 为所有后台作业命令设置的环境变量。                                                                                        |
| `recall` | boolean | 允许 `run_background_job` 暴露 `recall` 参数，以便作业完成时可以引导智能体（请参阅[后台作业回调](#background-job-recall)）。默认 `false`。 |

### 自定义环境变量

```yaml
toolsets:
  - type: background_jobs
    env:
      MY_VAR: "value"
      PATH: "${env.PATH}:/custom/bin"
```

### 后台作业回调

设置 `recall: true` 允许 `run_background_job` 工具暴露 `recall` 布尔参数：

```yaml
toolsets:
  - type: background_jobs
    recall: true
```

当智能体以 `recall: true` 启动后台作业时，Docker Agent 在作业完成后向运行中的智能体循环发送一条引导消息。该消息包含简短的完成句子和作业输出，因此智能体可以在不轮询 `view_background_job` 的情况下做出反应。

对于完成很重要的有限后台工作（例如长时间构建或测试套件），使用回调。对于预期运行直到停止的服务器和监视器，避免使用它。请参阅 [`examples/shell_recall.yaml`](https://github.com/docker/docker-agent/blob/main/examples/shell_recall.yaml) 获取完整配置。

## 可用工具

后台作业工具集暴露五个工具：

| 工具名称              | 描述                                                                                    |
| ---------------------- | ---------------------------------------------------------------------------------------------- |
| `run_background_job`   | 异步启动命令并立即返回作业 ID。用于服务器/监视器等。 |
| `list_background_jobs` | 列出所有后台作业及其状态、运行时间和元数据。                             |
| `view_background_job`  | 按 ID 查看特定后台作业的缓冲输出和状态。                        |
| `stop_background_job`  | 停止正在运行的后台作业。子进程也会被终止。                             |
| `wait_background_job`  | 阻塞直到作业完成并返回其退出代码和输出。对已完成的作业也安全。 |

### `run_background_job` 参数

| 参数 | 类型    | 必需 | 描述                                                                                                                                 |
| --------- | ------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `cmd`     | string  | ✓        | 要在后台执行的 shell 命令。                                                                                             |
| `cwd`     | string  | ✗        | 运行命令的工作目录（默认：`.`）。                                                                                     |
| `recall`  | boolean | ✗        | 仅当 `background_jobs` 工具集设置了 `recall: true` 时可用。为 true 时，在作业完成时发送带有作业输出的引导消息。 |

`view_background_job` 和 `stop_background_job` 各自接受由 `run_background_job` 或 `list_background_jobs` 返回的单个必需 `job_id` 字符串。

### `wait_background_job` 参数

| 参数 | 类型    | 必需 | 描述                                                                                                    |
| --------- | ------- | -------- | -------------------------------------------------------------------------------------------------------------- |
| `job_id`  | string  | ✓        | 由 `run_background_job` 或 `list_background_jobs` 返回的作业 ID。                                             |
| `timeout` | integer | ✗        | 等待的最大秒数（默认：`60`）。如果限制触发时作业仍在运行，工具返回当前输出并附带通知，作业继续在后台运行。 |

> [!WARNING]
> **安全性**
>
> 后台作业以与智能体进程相同的访问权限运行 shell 命令。当不再需要服务器和监视器时停止它们，并使用[沙盒模式](/ai/docker-agent/configuration/sandbox/)进行额外隔离。

### 命令分类

传递给 `run_background_job` 的 `cmd` 经过与 `shell` 工具相同的[命令分类](/ai/docker-agent/tools/shell/#command-classification)：它被标记为 `safe`、`destructive`（带有 `blast_radius`）或 `unknown`，会话的[安全模式](/ai/docker-agent/configuration/permissions/#safety-modes)决定是运行、询问还是拒绝。破坏性命令不能通过在后台启动来绕过其确认徽章。大多数长时间运行的命令（`npm run dev`、`go run .`、`docker compose up`）是 `unknown` 的，在 `strict` / `balanced` 下会提示。

交互式"始终允许"决定授予命令的第一个词（例如 `run_background_job:cmd=npm*`），限于此工具——它不涵盖通过 `shell` 运行的相同命令，反之亦然。
