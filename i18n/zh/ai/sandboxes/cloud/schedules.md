---
title: 按计划运行任务
description: 使用云沙箱 CLI 创建、测试和管理定期代理任务，每次运行使用全新的沙箱并将结果保存到沙箱外部。
---

# 按计划运行任务

计划任务在定期时间运行无人值守的代理任务，无需保持您的机器在线。每次运行从保存的 kit 和配置创建一个全新的云沙箱。当任务完成或其生存时间 (TTL) 过期时（以先发生者为准），沙箱会被删除。指示任务在退出前将结果保存到外部目标。

使用计划任务进行定期工作，如依赖项审查或问题摘要。对于由 CI 系统触发的作业，请参阅 [CI 和无界面使用](/ai/sandboxes/workflows/automation)。对于从文件配置的交互式会话，请参阅[云环境文件](/ai/sandboxes/cloud/environment-files)。要在 Web 界面中管理计划任务，请参阅 [Docker 代理平台中的计划任务](/agentic-platform/schedules)。

## 创建计划任务

计划任务需要[云访问权限](/ai/sandboxes/cloud/)、您账户的计划访问权限以及提供 `sbx --cloud schedule --help` 的 CLI。使用 `sbx login` 登录以授权无人值守运行。有关凭据生命周期和登录要求，请参阅[续订计划凭据](#renew-schedule-credentials)。

选择已发布的 kit，如 `claude` 或 `oci://` 引用。不支持本地 kit 路径和 `git+` 引用。kit 必须包含任务需要的工具，并接受提示或命令而无需交互式输入。v3 能力配置读取 `kit.env` 的 kit 无法被调度。改为使用 `sbx --cloud run <KIT>` 直接运行这些 kit。

为代理及其使用的服务配置[云凭据](/ai/sandboxes/cloud/credentials)。例如，问题摘要任务需要 Anthropic API 密钥和具有读取问题和发布评论权限的 GitHub 令牌：

```console
$ sbx --cloud secret set anthropic
$ sbx --cloud secret set github
```

以下计划每周向 GitHub 跟踪问题发布摘要，因此其输出在沙箱删除后仍然存在。将仓库和问题占位符替换为您控制的目标。`--enabled=false` 保持定期运行暂停，直到您[测试任务](#test-a-schedule)。

```console
$ sbx --cloud schedule create claude \
    --name weekly-issue-summary \
    --cron '0 9 * * 1' \
    --timezone Etc/UTC \
    --enabled=false \
    --max-run-duration 1h \
    --workdir /home/agent \
    --env REPOSITORY=<OWNER>/<REPOSITORY> \
    --env TRACKING_ISSUE=<ISSUE_NUMBER> \
    --allow-network api.github.com:443 \
    --prompt 'Use the GitHub REST API to summarize up to ten open issues in REPOSITORY, excluding pull requests and TRACKING_ISSUE. Post their titles and links as one comment on TRACKING_ISSUE. Skip duplicate summaries. Stop on API errors. Do not modify code or other issues, or ask for input.'
```

保留返回的计划 ID。命令使用 ID 而不是计划名称。对于代理任务精确传递 `--prompt`，或对于 shell 命令传递 `--command`。

### 设置节奏

`--cron` 接受带引号的五字段表达式：分钟、小时、月中日期、月份和星期几。例如，`'0 9 * * 1'` 在每周一 09:00 运行。显式设置 `--timezone` 为 IANA 时区，如 `Etc/UTC`。

### 配置每次运行

| 设置 | 行为 |
| --- | --- |
| `--max-run-duration` | 运行时间限制，至少 `1h`。默认为 `1h`。使用此选项而不是 `--ttl`。 |
| `--cpus`, `--memory` | 覆盖 kit 的资源默认值。 |
| `--workdir`, `-w` | 任务在沙箱中运行的目录。`--working-dir` 是别名。目录必须存在。这不会上传主机项目。 |
| `--env KEY=VALUE` | 设置任务参数。裸 `--env KEY` 会被拒绝。在密钥存储中存储凭据。 |
| `--allow-network` | 声明任务需要的目标。参阅[云网络策略](/ai/sandboxes/cloud/network-policy)并测试服务访问。 |

每次运行启动时没有您的主机工作区。让任务从外部服务获取其输入。不要假设本地网络策略会传输到计划沙箱，或者配置的规则本身就证明了执行。

## 测试计划任务

排队手动运行，包括在定期运行暂停时：

```console
$ sbx --cloud schedule run <SCHEDULE_ID>
$ sbx --cloud schedule runs <SCHEDULE_ID>
$ sbx --cloud schedule runs inspect <SCHEDULE_ID> <RUN_ID>
```

使用来自 `run` 或 `runs` 的运行 ID。检查显示状态、失败原因、可用时的退出代码和时间。排队运行不能确定成功：等待完成并检查外部结果，如跟踪问题上的评论。

如果另一个运行处于活动状态，服务会将额外的运行取消为重叠。等待活动运行完成后再重试。

## 列出和检查计划任务

列出计划任务并检查其节奏、状态、kit 和下次运行：

```console
$ sbx --cloud schedule ls
$ sbx --cloud schedule inspect <SCHEDULE_ID>
```

## 启用或暂停定期运行

验证测试运行后启用计划任务：

```console
$ sbx --cloud schedule update <SCHEDULE_ID> --enabled=true
```

使用 `--enabled=false` 暂停定期运行：

```console
$ sbx --cloud schedule update <SCHEDULE_ID> --enabled=false
```

## 更改计划设置

对 `--name`、`--description`、`--cron`、`--timezone` 或 `--enabled` 的更新会保留保存的运行配置。例如，将每周运行移动到 10:00 UTC：

```console
$ sbx --cloud schedule update <SCHEDULE_ID> --cron '0 10 * * 1' --timezone Etc/UTC
```

## 替换任务或运行配置

如果您提供 kit 参数或更改运行设置（如提示、持续时间、环境变量或工作目录），`schedule update` 会替换未来运行使用的保存配置。它不会将这些更改与保存的运行设置合并。重复 `--prompt` 或 `--command` 以及您要保留的每个运行设置，即使只更改一个值。仅包含 `--name`、`--description`、`--cron`、`--timezone` 或 `--enabled` 的更新会保留保存的运行配置。

省略的运行设置会重置，包括网络规则、持续时间、资源、平台、环境变量、工作目录和 `--static-mcp` 服务器选择。

例如，这会替换任务并设置两小时限制。它还会重置任何先前配置的环境变量、网络规则和其他省略的运行设置：

```console
$ sbx --cloud schedule update <SCHEDULE_ID> claude \
    --max-run-duration 2h \
    --prompt 'Check the installed tool versions and report them. Do not ask for input.'
```

要在更改持续时间的同时保留问题摘要任务，请复制其完整的 `create` 命令，将 `create claude` 替换为 `update <SCHEDULE_ID> claude`，并将 `--max-run-duration` 更改为 `2h`。保留提示和每个其他运行标志。CLI 会警告重置但不会保留省略的设置。在替换配置之前暂停定期运行，然后在恢复之前测试。

计划任务保存解析的 kit 和选定的账户密钥名称。替换运行配置以获取已发布的 kit 更改或添加的凭据。如果没有 kit 参数，替换会再次解析现有的 kit 引用。仅更改计划设置不会刷新 kit 或密钥。

CLI 拒绝替换存储多个 kit、策略 ID、沙箱环境或保存的进程用户的运行配置，因为其标志无法保留这些设置。使用计划 API 更新这些配置。您仍然可以使用 CLI 更改其名称、描述、节奏、时区和启用状态。

## 续订计划凭据

交互式 `sbx login` 在为您的账户启用计划时注册计划凭据。凭据在 90 天后过期。再次交互式登录以续订。使用 `--password-stdin` 的 PAT 登录不会注册此凭据。

成功登录仍可能报告 `schedule credential exchange failed`。在依赖计划之前解决该警告并测试运行。

## 从失败的运行中恢复

检查运行的失败原因和退出代码，并检查外部结果。对于过期的 Docker 凭据，再次运行 `sbx login`。对于身份验证或连接失败，检查代理凭据和服务访问。如果您添加了密钥或更改了 kit，请使用所有必需的设置[替换运行配置](#replace-the-task-or-run-configuration)。在恢复定期运行之前再次测试。

## 删除计划任务

```console
$ sbx --cloud schedule rm <SCHEDULE_ID>
```

删除会要求确认。`--force` 跳过提示。删除计划任务会阻止进一步运行，但不会立即删除活动运行的沙箱。活动沙箱可以保留直到其超时。
