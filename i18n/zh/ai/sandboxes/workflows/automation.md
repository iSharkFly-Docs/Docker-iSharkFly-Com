---
title: 在 CI 中运行沙箱
description: 在 CI 系统和其他无头环境中认证并运行 Docker Sandboxes。
---

# 在 CI 中运行沙箱

本页描述 CI 中的本地沙箱。有关无需本地虚拟化的云执行，请参见[在不附加的情况下运行](/ai/sandboxes/cloud/usage#run-without-attaching)。

对于浏览器不可用的 CI 环境和脚本，使用 Docker 个人访问令牌 (PAT) 进行身份验证：

```console
$ echo "$DOCKER_PAT" | sbx login --username <your-docker-id> --password-stdin
```

从你的 [Docker 账户设置](https://app.docker.com/settings/personal-access-tokens)生成一个至少具有 **Read** 范围的 PAT。

在运行需要身份验证的命令之前登录。只读命令和使用 `--force` 运行的命令不会打开交互式登录流程。在调用 `sbx create` 或 `sbx run` 之前创建工作区目录：没有终端时，如果工作区目录不存在，这些命令将失败。

使用 `sbx create` 在后台创建沙箱，使用 `sbx exec` 运行智能体任务，完成后删除沙箱：

```console
$ sbx create --name ci-task --clone claude .
$ sbx exec ci-task -- claude --dangerously-skip-permissions -p "Review the code and commit your changes"
$ git fetch sandbox-ci-task
$ sbx rm --force ci-task
```

智能体凭据（API 密钥、GitHub 令牌）可以预配置为全局密钥，以便 CI 运行器创建的任何沙箱都可以使用它们。如果相关环境变量已在 CI 环境中设置（请参见[内置服务表](/ai/sandboxes/configuration/credentials#built-in-services)以了解每个服务读取哪些变量），请一次性导入所有变量：

```console
$ sbx secret import --all
```

要覆盖现有的存储条目，添加 `--force`。要从 CI 提供商的密钥存储传递值，使用 `-t`。例如，在 GitHub Actions 步骤中：

```yaml
- run: sbx secret set anthropic --force -t "${{ secrets.ANTHROPIC_API_KEY }}"
```

## 清理和退出代码

`sbx exec` 返回它运行的命令的退出状态。运行命令失败（例如缺少沙箱）会返回 125。本地沙箱内缺少可执行文件会返回 127。在决定是否重试之前，检查 stderr 以了解原因。

确认需要终端输入。管道传递答案（例如 `echo y`）不会确认操作。在提供 `--force` 的命令上使用它来跳过脚本中的确认。对于 `sbx logout`，使用 `--yes` 或 `-y`，即使没有本地守护进程在运行。`sbx kit builder history rm` 也使用 `--yes` 或 `-y`，因为它的 `--force` 标志会传递给 Buildx。

当 stdin 不是终端时，需要确认的命令会以退出状态 1 失败。拒绝确认也会返回非零退出代码。在决定是否继续脚本时，将其视为不完整的操作。

为了实现可重复的清理，在删除资源之前检查它们是否存在。例如，在 `sbx mcp rm` 之前使用 `sbx mcp ls`，因为即使使用 `--force`，对于未注册的服务器，`sbx mcp rm` 也会失败。同样，如果没有密钥匹配选择器，`sbx secret rm` 会失败；在删除密钥之前使用 `sbx secret ls` 检查匹配项。

## 解析命令输出

在支持结构化输出的命令上使用 `--format json` 或 `--format yaml`。人类可读的表格和消息在不同版本之间可能会更改。结果输出到 stdout。错误、警告、提示和进度输出到 stderr。

```console
$ sbx ls --json | jq -r '.[].name'
$ sbx prune --dry-run --format yaml
```

`--json` 是 `--format json` 的别名。在具有共享输出标志的命令上，`--format`、`--json` 和 `--quiet` (`-q`) 是互斥的，即使 `--json` 和 `--format json` 请求相同的格式。不支持的格式值会被拒绝。`sbx events --json` 发出换行符分隔的 JSON，`sbx mcp auth --format text|json` 使用特定于命令的格式。

对于 `sbx diagnose --format json` 和 `--format yaml`，`checks` 中的每个条目都有一个稳定的 `id`。在脚本中通过 `id` 匹配检查。`name` 字段是显示文本，在不同版本之间可能会更改。

对于没有表头的标识符列表，使用 `--quiet` 或 `-q`：

| 命令 | 输出 |
| --- | --- |
| `sbx policy ls -q` | 本地规则 ID。使用 `--cloud` 时，改为网络模式。|
| `sbx settings ls -q` | 设置键。|
| `sbx policy approval ls -q` | 批准 ID。|

使用 `sbx run --no-progress` 来抑制沙箱创建进度。对于本地沙箱，使用 `run` 或 `exec` 的 `--no-progress` 也会抑制自动启动消息。警告、错误和命令结果仍然会出现，包括来自 `sbx run --detach` 的沙箱 ID。云 `exec` 不支持 `--no-progress`。

### 为 v0.48.0 更新脚本

Docker Sandboxes v0.48.0 更改了标志和结构化输出。更新使用以下标志的脚本：

| 命令 | 以前的标志 | 替换 |
| --- | --- | --- |
| `sbx run`、`sbx env run` | `--detached` | `--detach` 或 `-d` |
| `sbx env create`、`sbx env run` | `--auto-approve`、`-y` | `--force` 或 `-f` |
| `sbx create` | `--quiet`、`-q` | `--no-progress` 抑制进度但仍打印创建摘要 |
| `sbx template save` | `-d` 用于描述 | `--description` |
| `sbx diagnose` | `--output`、`-o` | `--format table`、`json`、`yaml` 或 `github-issue` |
| `sbx policy log` | `--quiet`、`-q` | 已删除，无替换 |

`sbx settings ls` 是主要命令拼写。`sbx settings list` 仍然是别名。用 `--skip-auth` 替换已弃用的 `sbx mcp add --skip_auth`。默认为全局作用域的密钥命令仍然接受已弃用的 `--global` 标志，但会向 stderr 打印警告。对于这些命令，省略该标志。

JSON 字段名称使用 `snake_case`。YAML 使用相同的表示形式。为这些命令更新解析器：

| 命令 | v0.48.0 中的结构化输出 |
| --- | --- |
| `sbx ls` | 沙箱数组，替换 `{sandboxes: [...]}`。`created_at` 和 `last_used_at` 使用 RFC 3339 时间戳。行包含 `detached`。|
| `sbx template ls` | 镜像数组，替换 `{images: [...]}`。|
| 本地 `sbx mcp ls` | 服务器数组，替换 `{gateway: {...}, servers: [...]}`。每行包含 `gateway`。云行描述跨沙箱的服务器使用情况，与本地注册行不同。|
| `sbx policy log` | 本地和云输出的 `{updated_at, allowed: [...], blocked: [...]}`。参见[将日志获取为 JSON 或 YAML](/ai/governance/local/test-monitor#get-the-log-as-json-or-yaml)。|
| `sbx --cloud policy ls` | 字段名称使用 `snake_case` 而不是 camelCase。|
| `sbx ports` | 本地行包含 `host_ip`、`host_port`、`sandbox_port` 和 `protocol`。云行包含 `sandbox_port` 和 `url`，替换 `port`。本地发布和取消发布结果包含 `action: published` 或 `action: unpublished`。|
| 云 `sbx volume create`、`sbx volume ls`、`sbx volume inspect` | 诸如 `ID`、`Name` 和 `CreatedAt` 等字段变为 `id`、`name` 和 `created_at`。`volume inspect` 默认为人类可读的详细信息，因此请显式请求结构化格式。|
| `sbx rm`、`sbx stop`、`sbx template rm`、`sbx volume rm` | 包含 `action`、`resource`、`name` 以及可选的 `id` 和 `error` 的结果数组，包括缺失或失败的目标。操作为小写：`removed`、`stopped`、`removing`、`stopping` 或 `failed`。|

例如，从 `sbx ls --json` 提取沙箱名称时，将 jq 过滤器 `.sandboxes[].name` 替换为 `.[].name`。
