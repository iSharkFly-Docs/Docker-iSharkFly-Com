---
title: Shell 工具
description: 在用户环境中执行任意 shell 命令。
---

# Shell 工具

_在用户环境中执行任意 shell 命令。_

## 概述

shell 工具允许智能体同步执行任意 shell 命令。这是最强大的工具之一——它让智能体运行构建、安装依赖、查询 API 以及与系统交互。每次调用在新鲜的、隔离的 shell 会话中运行——调用之间不保持状态。

命令有默认的 30 秒超时，除非使用 `--yolo` 否则需要用户确认。对于服务器、监视器和其他长时间运行的命令，请在 `shell` 旁边添加 [`background_jobs`](/ai/docker-agent/tools/background-jobs/) 工具集。

### Shell 解释器检测

shell 工具在其描述中自动检测并命名解析的 shell 解释器（例如 `bash`、`zsh`、`powershell`、`pwsh`、`cmd`）给模型，以及操作系统（Linux、macOS、Windows）。这帮助模型为主机环境使用正确的 shell 语法。

例如：

- 在带有 bash 的 Linux 上："Executes the given shell command with bash on Linux."
- 在带有 PowerShell 5.1 的 Windows 上："Executes the given shell command with powershell on Windows. Windows PowerShell dialect. Chain commands with ";" (not "&&"; "&&" is a parse error on 5.1). POSIX utilities are not available — use Select-String (not grep), Select-Object -First N (not head), -Last N (not tail), Measure-Object -Line (not wc -l), Get-Content (not cat), Expand-Archive (not gunzip/tar). "ls -la" fails — use "ls" or "Get-ChildItem"."
- 在带有 cmd.exe 的 Windows 上："Executes the given shell command with cmd on Windows. cmd.exe syntax, not POSIX. No POSIX utilities (grep, head, tail, wc, cat), no POSIX flags on built-ins, and variable expansion uses %VAR% (not $VAR)."

每个描述还将模型指向 `get_environment_info` 以处理静态提示未涵盖的边缘情况。这减少了模型在 Windows 上假设 POSIX 语法或反之亦然的浪费回合。

### ACP 客户端执行

在 ACP 模式下，宣传终端支持的客户端通过客户端终端执行配置的 `shell` 工具，而不是主机子进程。适配器使用 `/bin/sh` 或绝对 Windows 系统 `cmd.exe`，需要匹配的客户端/智能体平台和路径，仅转发配置的环境覆盖，保留有限的输出尾部，不支持 `sudo_askpass`。没有终端能力，原生行为不变；客户端失败永远不会触发原生回退。请参阅 [ACP 客户端终端](/ai/docker-agent/features/acp/#client-terminals)了解清理、取消和未知创建限制。

### 方言错误更正

如果命令仍然因已知的 shell 方言错误而失败（例如 PowerShell 的 `'&&' is not a valid statement separator`、`cmd.exe`/`pwsh` "not recognized"错误或 Windows 上的 POSIX 风格 `2>/dev/null` 重定向），工具在输出前加上 `[shell-hint]` 行，在模型重试之前指向更正的语法。提示根据解析的 shell 进行门控，因此它们仅对真正的方言不匹配触发（例如，PowerShell `&&` 提示永远不会对支持 `&&` 的 `pwsh` 触发）。

### TUI 中的命令预览

在 TUI 中，多行 shell 命令带有语法高亮显示。当命令通过 heredoc（例如 `python3 - <<'PY'`）或内联标志（Python 和 shell 的 `-c`，Node 的 `-e`/`--eval`，Ruby 和 Perl 的 `-e`）为常见解释器包装脚本时——`python`/`python3`、`node`/`nodejs`、`ruby`、`perl` 或 `sh`/`bash`/`zsh`——嵌入的脚本以其自己的语言高亮显示，周围的命令作为 bash。高亮仅用于显示，不会更改运行的命令。

## 配置

```yaml
toolsets:
  - type: shell
```

### 选项

| 属性       | 类型    | 描述                                                                                          |
| -------------- | ------- | --------------------------------------------------------------------------------------------------- |
| `env`          | object  | 为所有 shell 命令设置的环境变量                                                 |
| `sudo_askpass` | boolean | 选择加入提示 `sudo` 密码（请参阅 [Sudo 支持](#sudo-support)）。默认 `false`。     |

### 自定义环境变量

```yaml
toolsets:
  - type: shell
    env:
      MY_VAR: "value"
      PATH: "${env.PATH}:/custom/bin"
```

### 命令分类

每个 shell 命令在批准决定之前都会根据嵌入的分类法进行分类——无需选择加入。相同的分类适用于 [`run_background_job`](/ai/docker-agent/tools/background-jobs/#command-classification) 的 `cmd`：

- **破坏性匹配**（`rm -rf <path>`、`docker volume rm`、`mkfs`、`dd if=… of=/dev/<disk>`……）被标记为 `destructive`，带有 `blast_radius`（`low` / `medium` / `high`）和 `category` 标签。TUI 确认对话框用颜色徽章渲染爆炸半径。
- **已知安全读取**（`ls`、`cat`、`git status`、`git diff`、`gh pr view`、`go env`、`docker ps`、`docker logs`、`kubectl get`……）被标记为 `safe`。
- **其他所有**被标记为 `unknown`。

会话的[安全模式](/ai/docker-agent/configuration/permissions/#safety-modes)决定每个标签的含义：`strict` 询问所有内容，`balanced` 自动运行安全命令并询问破坏性/未知命令，`restricted` 自动运行安全命令并拒绝破坏性/未知命令而不询问（无人值守运行的失败关闭），`autonomous` 运行所有内容。自定义权限规则始终优先于模式。

读取模式还涵盖数字 `head`/`tail` 计数和数字 sed 打印地址如 `sed -n '10,20p' file`。任意 sed 程序不在安全列表中。GitHub 读取命令排除浏览器/监视标志；Go 环境查询排除配置写入（`-w`/`-u`）。写入输出或运行外部 diff/文本转换助手的标志从 Git log 系列读取中排除。可能隐藏被拒绝标志的展开保持未知。

就地格式化器（`gofmt -w`、`goimports -w`）、`tee` 写入、进程终止（`pkill`、`killall`）和额外的 Git force/delete 变体接收破坏性标签。普通构建、测试、脚本和任务运行器保持未知，除非它们包含已识别的破坏性操作。

复合 shell（`a && b`、`a; b`、`a | b`）和命令替换（包括 zsh `=(...)` 和 fish `(...)`）永远不会与安全允许列表匹配；任何破坏性段落都会落入询问。完整分类法位于 [`pkg/safety/safety_patterns.json`](https://github.com/docker/docker-agent/blob/main/pkg/safety/safety_patterns.json)。

请参阅 [`examples/safety_modes.yaml`](https://github.com/docker/docker-agent/blob/main/examples/safety_modes.yaml) 获取完整示例。旧版 `safer: true` 工具集标志在配置版本 15 中被删除：声明版本 15 或更高版本（包括无版本配置，它解析为最新模式）的配置现在如果存在该标志则无法加载并显示 `unknown field "safer"`——删除它，自 v1.117.0 以来它没有任何效果。固定到 `version: "14"` 或更低版本的配置仍然接受该标志并静默忽略它。

### Sudo 支持

默认情况下，shell 命令没有控制终端，因此需要密码的 `sudo` 命令会挂起直到超时（智能体通常会放弃并回退到打印手动说明）。

设置 `sudo_askpass: true` 启用 sudo 权限提升流程：

```yaml
toolsets:
  - type: shell
    sudo_askpass: true
```

启用后，`sudo` 命令通过主机 UI 提示您输入密码（输入被屏蔽）。密码通过标准 `SUDO_ASKPASS` 机制通过私有的每会话套接字传递给 `sudo`——它永远不会写入命令行、日志或由智能体存储。

桥接环境变量（`SUDO_ASKPASS`、`CAGENT_ASKPASS_SOCKET`、`CAGENT_ASKPASS_TOKEN`）仅添加到调用 `sudo` 的命令，但在此类命令中它们对每个子进程可见，不仅仅是 `sudo`。它们携带套接字路径和会话令牌，不是密码；套接字位于 `0700` 目录中，因此只有您自己的用户可以访问它。

注意和限制：

- 仅限 Unix。该标志在 Windows 上无效。
- 仅限交互式 UI。在无头/非交互运行中，提示自动被拒绝，`sudo` 像以前一样失败。
- 仅处理 POSIX shell（`sh`、`bash`、`zsh`……）中的裸 `sudo ...` 调用。通过绝对路径调用的 `sudo`（`/usr/bin/sudo`）、通过 `env sudo` 调用、从嵌套脚本内部调用或在非 POSIX shell（例如 `fish`）下调用的 `sudo` 不会被拦截，行为与以前相同。
- 缓存是 `sudo` 自己的。因为每个 shell 工具调用在没有控制终端的新鲜 shell 中运行，`sudo` 的凭据缓存不会在单独的工具调用之间持久化：每个使用 `sudo` 的 shell 命令都会提示您一次。在单个命令中，多个 `sudo` 调用（例如 `sudo a && sudo b`）通常共享一个提示，取决于 `sudo` 自己的时间戳配置。
- 提示必须在命令超时内回答；对于可能等待输入的 `sudo` 命令，提高 `timeout` 参数。
- 提示是序列化的：如果单个命令并行运行两个 `sudo` 调用（例如 `sudo a & sudo b`），第二个等待第一个提示被回答，而不是同时打开两个对话框。

## 可用工具

shell 工具集暴露一个工具：

| 工具名称 | 描述                                                                  |
| --------- | ---------------------------------------------------------------------------- |
| `shell`   | 同步运行命令并在完成时返回其合并输出。 |

### `shell` 参数

| 参数 | 类型    | 必需 | 描述                                                               |
| --------- | ------- | -------- | ------------------------------------------------------------------------- |
| `cmd`     | string  | ✓        | 要执行的 shell 命令。                                             |
| `cwd`     | string  | ✗        | 运行命令的工作目录（默认：`.`）。                   |
| `timeout` | integer | ✗        | 每次调用的执行超时时间（秒）（默认：`30`）。                    |

> [!WARNING]
> **安全性**
>
> shell 工具为智能体提供对系统 shell 的完全访问。始终在使用 shell 工具的智能体上设置 `max_iterations` 以防止无限循环。对于开发智能体，20-50 的值是典型的。使用[沙盒模式](/ai/docker-agent/configuration/sandbox/)进行额外隔离。

> [!NOTE]
> **工具确认**
>
> 默认情况下，Docker Agent 在执行 shell 命令之前请求用户确认。使用 `--yolo` 自动批准所有工具调用。
