---
title: sbx schedule create
description: 创建按 cron 周期运行工具包的计划
---

# sbx schedule create

**描述：** 创建按 cron 周期运行工具包的计划

**用法：** `sbx schedule create KIT [flags]`

## 描述

创建一个计划，在每次 cron 触发时从 KIT 启动云沙箱，并在其中执行 --prompt 或 --command 之一。

KIT 是代理名称（如 claude）或 oci:// 工具包引用。每次运行的沙箱拒绝除工具包自身和 --allow-network 之外的所有出站流量。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--allow-network` |  | 每次运行的沙箱可访问的网络模式（可重复）；其他出站流量被拒绝 |
| `--command` |  | 每次运行执行的 shell 命令 |
| `--cpus` | `0` | 每次运行的沙箱的 CPU（默认：工具包的值） |
| `--cron` |  | 运行开始时间的五字段 cron 表达式，例如 "0 9 * * 1-5" |
| `--deny-network` |  | 在 --allow-network 内要拒绝的网络模式（可重复） |
| `--description` |  | 计划的描述 |
| `--enabled` | `true` | 按 cron 周期开始运行；--enabled=false 暂停计划 |
| `-e`, `--env` |  | 为每次运行设置环境变量（可重复）：KEY=VALUE |
| `--env-file` |  | 从文件读取环境变量（可重复）。--env 优先于任何文件；后面的文件优先于前面的 |
| `--max-run-duration` |  | 运行可持续的最长时间，至少 1h，例如 2h30m；单位不区分大小写（默认：1h） |
| `-m`, `--memory` |  | 每次运行的沙箱的内存，例如 8g（默认：工具包的值） |
| `--name` |  | 计划的名称 |
| `--platform` |  | 每次运行的沙箱的平台：linux/amd64 或 linux/arm64 |
| `--prompt` |  | 每次运行传递给工具包代理的提示 |
| `--static-mcp` |  | 每次运行的沙箱获取的云 MCP 网关服务器，以逗号分隔或重复 |
| `--timezone` |  | 评估 cron 表达式的 IANA 时区，例如 Europe/Berlin |
| `-w`, `--workdir` |  | 提示或命令运行的目录 |
| `--working-dir` |  | --workdir 的别名 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx --cloud schedule create claude --name nightly-tests --cron "0 2 * * *" --prompt "Run the tests and fix failures"
sbx --cloud schedule create shell --name cleanup --cron "*/30 * * * *" --timezone Europe/Berlin --command "make clean"
```
