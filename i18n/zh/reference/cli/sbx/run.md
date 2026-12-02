---
title: sbx run
description: 在沙箱中运行代理
---

# sbx run

**描述：** 在沙箱中运行代理

**用法：** `sbx run [flags] [AGENT|SANDBOX_KIT] [PATH...] [-- AGENT_ARGS...]`

## 描述

在沙箱中运行代理，如果沙箱不存在则创建它。

第一个位置参数标识要运行的代理。它可以是内置代理名称或沙箱工具包引用。沙箱工具包引用可以是本地目录、ZIP 文件、git 仓库或 OCI 引用。相对本地引用必须是显式路径，如 ./my-kit 或 ../my-kit.zip；裸值保留其代理或沙箱名称含义。kit.shortcuts.&lt;agent> 设置（sbx settings set kit.shortcuts.claude myorg/claude:latest）使该代理名称解析为本地沙箱的配置工具包引用；云沙箱忽略此设置。要按名称重新连接到现有沙箱，请使用 --name；当命名的沙箱已存在时，代理位置参数是可选的，从其规范中读取。

在 "--" 分隔符后传递代理参数。可以提供额外的工作区作为 PATH[:TARGET][:ro] 形式的额外参数。TARGET 是沙箱内的绝对路径；省略它可在与主机相同的路径上挂载 PATH。附加 ":ro" 以只读方式挂载工作区；只读参数可以命名单个文件，这将使该文件在沙箱可以写入的工作区中保持不可访问。

省略路径以挂载当前目录。传递路径以挂载不同的工作区。

要创建沙箱而不连接，请改用 "sbx create"，或传递 --detach（-d）以打印沙箱 ID 并退出而不打开交互式会话。

可用代理：claude、codex、copilot、cursor、devin、docker-agent、droid、kiro、opencode、shell

使用 --cloud：
在云沙箱中运行代理，如果沙箱不存在则创建它。

第一个位置参数标识要运行的代理：内置代理名称或沙箱工具包引用（本地目录、ZIP 文件、git 仓库或 OCI 引用）。相对本地引用必须是显式路径，如 ./my-kit 或 ../my-kit.zip。云沙箱没有主机工作区，因此代理后面没有路径。在 "--" 分隔符后传递代理参数。

运行具有现有沙箱（运行中或已停止）的代理会提示您选择一个重用或创建新的。传递 --new 跳过提示并始终创建新沙箱。--name NAME 在存在时重用并重新启动该名称的沙箱，否则创建它。沙箱工具包启动始终创建新的，带有构建内容的混入烘焙启动也是如此。--detach 跳过提示：使用 --name 时，它在存在时重新启动该沙箱，否则创建新的。没有 --detach 的非交互式运行会被拒绝，因此脚本传递 --detach（例如 sbx --cloud run -d claude && sbx --cloud exec ...）。

当位置参数标识现有沙箱时，省略 --name。

使用 --cloud 时，--env 和 --env-file 仅在创建沙箱时应用。现有沙箱保留其原始环境；删除这些标志以重新连接，或传递 --new（如果设置了则使用未使用的 --name）以使用新值创建沙箱。

大小由 --cpus 和 --memory 决定，必须落在可计费的形状上；没有它们的云沙箱获得 2 个 CPU 和 4 GiB。使用 -t / --template 命名的模板必须已存在于云注册表中；CLI 不会上传它。有关云沙箱模型，请参阅 https://docs.docker.com/ai/sandboxes/。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--allow-network` |  | 允许云沙箱出口的网络模式（仅限云；可多次指定） |
| `--clone` |  | 在主机 Git 仓库的私有容器内克隆上运行代理；必须在沙箱创建时设置（重新连接到现有克隆模式沙箱时无效） |
| `--cpus` | `0` | 分配给沙箱的 CPU 数量（0 = 自动：所有主机 CPU，Linux arm64 上最多 16 个） |
| `--deny-network` |  | 在创建时添加每个沙箱的网络拒绝规则。可多次指定。该规则仅适用于新沙箱，稍后可使用 'sbx policy ls &lt;NAME>' 或 'sbx policy rm network --sandbox &lt;NAME> --resource &lt;HOST>' 列出或移除。在集中治理下是安全的，因为本地拒绝只能缩小而不能扩大出口。 |
| `-d`, `--detach` |  | 启动沙箱并打印其 ID，而不打开代理会话 |
| `--detach-keys` |  | 覆盖保持会话运行的分离手势（Docker 风格，例如 "ctrl-\"、"ctrl-x,ctrl-d"）。默认：Ctrl-\。当默认值与代理的键盘映射冲突时使用（仅限云）。 |
| `-e`, `--env` |  | 在沙箱中设置环境变量（可重复）：KEY=VALUE，或裸 KEY 从当前环境获取值。应用于代理会话，因此在重新连接时也生效；当此运行创建沙箱时也会烘焙到沙箱中 |
| `--env-file` |  | 从文件读取环境变量（可重复）。--env 优先于任何文件；后面的文件优先于前面的文件。应用于代理会话，因此在重新连接时也生效；当此运行创建沙箱时也会烘焙到沙箱中 |
| `--image-ref` |  | 内联模式云创建的 OCI 镜像引用（与 --template 互斥；需要 --cpus 和 --memory） |
| `--kit` |  | **实验性** 额外的工具包引用（必须是混入；目录、ZIP、git 或 OCI）。可多次指定 |
| `--kit-arg` |  | **实验性** 工具包声明的参数值，格式为 name=value（适用于所有工具包）或 kit.name=value（适用于一个）（可重复） |
| `--kit-args-file` |  | **实验性** name=value 工具包参数文件，每行一个（可重复）；--kit-arg 覆盖 |
| `-m`, `--memory` |  | 二进制单位的内存限制（例如 512m、8g）。最小：512 MiB。默认：主机内存的 50%，限制在 512 MiB-32 GiB。最大：主机内存。超过主机内存 75% 时警告 |
| `--mount` |  | 将主机目录绑定到工具包 host-mount@1 路径（可重复）：HOST:SANDBOX_PATH。只能在创建新沙箱时使用。 |
| `--name` |  | 沙箱名称（默认：&lt;agent>-&lt;workdir>；2-63 个 ASCII 字母、数字、连字符或句点；每个点分隔的部分必须以字母或数字开头和结尾；使用 --cloud 时拒绝句点；'default' 保留；在 Windows 上，设备名称如 'con' 也保留） |
| `--new` |  | 始终创建新的云沙箱，而不是提示重用现有的（仅限云） |
| `--no-progress` |  | 抑制进度输出 |
| `--on-timeout` |  | --ttl 过期时发生的情况：'stop' 就地停止沙箱以便稍后重新启动，'restart' 通过停止并立即启动保持运行，或 'delete' 移除它。省略此标志时，服务器在可以稍后重新启动时停止沙箱，否则删除它。使用 'restart' 时，提供的 --ttl 必须至少为 1h（仅限云）。 |
| `--page-size` |  | 客户内核页面大小：4k、16k 或 64k。默认：当安装了该内核时为主机页面大小，否则为 4k。必须在沙箱创建时设置（重新连接到现有沙箱时无效）。 |
| `--platform` |  | 目标平台：linux/amd64 或 linux/arm64（仅限云）。使用 --image-ref 时，省略它让服务器从镜像解析平台，CLI 发送本地 CPU 作为多平台镜像的提示。使用 --template 时，省略它继承模板平台。使用沙箱工具包时，工具包的模板为此平台构建并与其他平台分开缓存；省略它保持服务器的选择。 |
| `-p`, `--publish` |  | 将沙箱端口发布到主机（可重复）：[[HOST_IP:]HOST_PORT:]SANDBOX_PORT[/PROTOCOL]。在创建沙箱时应用；重新连接时忽略（使用 "sbx port publish"） |
| `--pull` |  | 创建沙箱时的镜像拉取策略；重新连接时忽略（always\|missing\|never；默认：保存的本地快照为 never，v3 工具包组合为 missing，否则为 always） |
| `--rm` |  | 在代理会话退出后移除沙箱 |
| `--skills` |  | 代理技能目录（例如 ~/.claude/skills）的共享技能存储模式：off、readonly（存储以只读方式链接，目录保持可写）或 readwrite（存储挂载在其上，写入是共享的）。默认：readonly，或配置的 skills.defaultMode 设置。只能在创建新沙箱时使用。 |
| `--static-mcp` |  | 形成沙箱固定（静态）MCP 集合的 MCP 服务器名称。接受逗号分隔的列表（--static-mcp notion,atlassian）、重复标志（--static-mcp notion --static-mcp atlassian）或混合；所有形式累积到同一集合。对于没有服务器的静态集合使用 none，仅限本地沙箱。集合在创建时选择一次，重新连接到现有沙箱时无法更改。本地沙箱采用使用 'sbx mcp add' 注册的名称。云沙箱在云 MCP 网关上解析名称。 |
| `-t`, `--template` |  | 用于沙箱的容器镜像（默认：代理特定镜像） |
| `--ttl` |  | 云沙箱超时前的生存时间（例如 30m、2h、1h30m；单位不区分大小写），最多为您账户的最大值，或 'none' 表示没有截止时间的沙箱。'none' 需要允许它的账户和 --on-timeout stop，当省略标志时会选择它（仅限云；默认：服务器端） |
| `-v`, `--volume` |  | **实验性** 附加现有的持久卷，NAME:MOUNTPATH（仅限云，实验性；可重复） |
| `-w`, `--workdir` |  | 启动代理会话的目录：绝对路径，或相对于沙箱工作区。仅适用于此会话，因此在重新连接时也有效 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 在当前目录创建并运行带 claude 的沙箱
sbx run claude

# 从本地沙箱工具包创建并运行
sbx run ../path/to/my-agent/

# 从 OCI 沙箱工具包创建并运行
sbx run ghcr.io/foo/my-agent:latest

# 从本地目录或 ZIP 文件添加混入
sbx run claude --kit ./my-mixin/
sbx run claude --kit ./my-mixin.zip

# 从 Docker Hub 添加混入
sbx run claude --kit org/my-mixin:latest

# 从 OCI 引用添加混入
sbx run claude --kit ghcr.io/org/my-mixin:latest

# 从 git 仓库添加混入（git+https:// 或 git+ssh://，可选固定到 ref 和/或子目录）
sbx run claude --kit "git+https://github.com/org/repo.git#ref=v1.0&dir=mixins/foo"

# 创建并运行带额外工作区（只读）
sbx run claude . /path/to/docs:ro

# 在沙箱内的指定路径挂载额外工作区
sbx run claude . /path/to/data:/workspace/data

# 按名称重新连接到现有沙箱（代理从其规范读取）
sbx run --name existing-sandbox

# 按名称重新连接到现有沙箱并验证预期的代理
sbx run claude --name existing-sandbox

# 使用代理参数运行沙箱
sbx run claude -- --continue

# 在新的云沙箱中运行 claude
sbx --cloud run claude

# 非交互式创建云沙箱并打印其 ID
sbx --cloud run --detach claude

# 重用该名称的云沙箱，不存在时创建
sbx --cloud run --name my-project claude

# 使用代理参数运行
sbx --cloud run claude -- --continue
```
