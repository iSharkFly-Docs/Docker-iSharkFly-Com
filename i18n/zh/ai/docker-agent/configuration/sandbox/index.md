---
title: 沙箱模式
description: 在隔离的 Docker 沙箱虚拟机中运行代理。
---

# 沙箱模式

_在隔离的 [Docker 沙箱虚拟机](/ai/sandboxes/) 中运行代理。_

## 概述

沙箱模式将 Docker Agent 与 [Docker 沙箱](/ai/sandboxes/) 集成。
Docker Agent 在可用时优先使用独立的 `sbx` CLI，否则使用 `docker sandbox` CLI 插件。`--sbx=false` 强制使用插件后端。
`--sandbox` 标志要求选定的后端创建或重用虚拟机，并在其中启动 Docker Agent。

对于本地沙箱，代理进程在虚拟机内运行，工作目录以读写方式挂载。
Docker Agent 配置目录和暂存的 kit 以只读方式挂载；
解析的内置代理定义也以只读方式暂存，因此访客别名无法更改选定的代理；
对于工作目录之外的本地代理配置，其父目录也以只读方式挂载。工作目录内的代理配置保留在读写挂载上。通过这些挂载公开的文件对代理仍然可访问。Docker Agent 不实现沙箱或启动原始 `docker run` 容器；它编排选定的沙箱 CLI。

> [!NOTE]
> **要求**
>
> 在使用 `--sandbox` 之前，请安装和配置 [Docker 沙箱](/ai/sandboxes/)。如果 `docker sandbox` 可用，独立的 `sbx` CLI 是可选的。
> 云模式需要启用云功能的选定 CLI 构建和 Docker 登录；它不需要本地 Docker Desktop 虚拟机。Kit v3 需要支持 v3 的 sbx 版本。

## 用法

在 `docker agent run` 命令上使用 `--sandbox` 标志启用沙箱模式：

```bash
docker agent run --sandbox agent.yaml
```

Docker Agent 要求选定的沙箱后端启动或重用沙箱虚拟机，挂载当前工作目录，并在其中运行代理。

## 标志

| 标志 | 默认值 | 描述 |
| --- | --- | --- |
| `--sandbox` | `false` | 启用沙箱模式。 |
| `--template` | `docker/docker-agent-sbx-templates:latest` | 本地 OCI 镜像，或使用 `--cloud` 时的现有云模板名称。本地默认值在云模式下不会转发。参见[沙箱模板](#沙箱模板)。 |
| `--sbx` | `true` | 可用时优先使用独立 `sbx`；设置 `--sbx=false` 强制使用 `docker sandbox`。 |
| `--cloud` | `false` | 在云中运行；隐含 `--sandbox`。没有自动主机工作区/配置上传。 |
| `--sandbox-kit` | 未设置 | 工作负载 kit 引用，作为 sbx 的位置启动源传递。与 `--template` 互斥。 |
| `--kit` | 未设置 | 额外的混入 kit 引用；可重复。 |
| `--kit-arg` | 未设置 | Kit 参数 `KEY=VALUE`；可重复。值原样传递给 sbx。 |
| `--sandbox-ttl` | `1h` | 云生命周期（大于零，最多 24h）；到期时停止。 |
| `--no-kit` | `false` | 禁用 [auto-kit](#auto-kit) — 不将技能或提示文件暂存到沙箱中。 |

```bash
# 使用自定义模板镜像
docker agent run --sandbox --template myorg/custom-agent-template:latest agent.yaml

# 不将技能/提示文件暂存到沙箱中运行
docker agent run --sandbox --no-kit agent.yaml
```

## 云沙箱

```bash
# 使用 sbx 的内置 docker-agent 工作负载和云凭证。
docker agent run --cloud --exec --model openai/gpt-5.6 default "解释沙箱环境"

# 运行已发布的 Docker Agent 配置；它必须在远程是自包含的。
docker agent run --cloud --sandbox-ttl 2h myorg/coder:latest

# 使用包含 docker-agent 的现有云模板（不是 OCI 镜像引用）。
docker agent run --cloud --template my-cloud-template --model openai/gpt-5.6 default
```

云运行使用**全新的远程工作区**。Docker Agent 不会上传当前目录、本地 YAML、用户配置、主机 API 密钥或 auto-kit。使用内置代理、URL 或已发布的 OCI 代理引用；本地文件引用（包括到本地文件的别名）在配置之前失败。到远程引用的主机别名在不复制别名配置的情况下解析。主机专用路径标志如 `--working-dir`、`--attach`、`--prompt-file` 和 `--env-from-file` 被拒绝。将远程设置、文件和路径放入工作负载 kit 中。

内置云代理需要显式 `--model`（或在主机别名上设置的模型）。sbx 可能会为没有配置云密钥的提供者公开代理管理的哨兵，因此自动 `first_available` 选择无法可靠地发现您可以使用哪个提供者。已发布的代理应该固定其模型或出于相同原因接受显式覆盖。

使用 `sbx --cloud secret` 配置密钥，并在您的 kit/云策略中声明出口。主机用户设置、网关默认值、推断的工具主机允许和 `runtime.network_allowlist` **不会**重放到云策略中。这避免了削弱 kit 的限制或静默复制本地凭证。代理需要的任何提供者、注册表或工具端点都必须在云策略下可访问。CLI 指定的模型、安全、变体和提示选项仍然适用。

Docker Agent 使用 `sbx --cloud run --detached`，然后 `exec`：这支持 sbx 的 v3 源构建和多 kit 组装，而不需要启动第二个代理 TUI。配置消息发送到 stderr，将 stdout 留给代理（包括 `--json` 输出）。管道/无头执行不分配 TTY。

每个云创建都会收到一个随机的调用特定名称和 `--new`，因此它不会意外恢复另一个运行。中断的配置保留任何返回的 ID 或针对 `sbx --cloud ls` 协调该名称以进行清理。如果服务器结果仍然未知，则打印名称和恢复指令；TTL 仍然是后备。不会停止无关的沙箱。

退出时，包括代理失败或取消，Docker Agent 请求**停止**，保留远程文件并释放计算。如果客户端消失，带有 `--on-timeout stop` 的一小时 TTL 是后备；除非被 `--sandbox-ttl` 覆盖，否则它会限制运行。沙箱 ID 和清理提示打印到 stderr。停止是异步的：在恢复之前检查 `sbx --cloud ls`。停止的沙箱和存储的数据可能仍会产生存储费用。

要恢复文件，请显式重启停止的沙箱，复制所需的路径，然后停止或删除它：

```bash
sbx --cloud exec sbx_ID true
sbx --cloud cp sbx_ID:/home/agent/workspace ./sandbox-output
sbx --cloud stop sbx_ID
# 当数据不再需要时：
sbx --cloud rm --force sbx_ID
```

没有自动复制回您的检出。`sbx cp` 是快照，不是同步引擎；它的云文件 API 在符号链接和空目录方面有限制。使用 kit 在远程克隆仓库或显式传输文件。

## 沙箱 kit v3

`--sandbox-kit` 选择工作负载；重复的 `--kit` 标志添加混入。引用可以是显式本地路径、ZIP、git 引用或 OCI 工件。sbx 拥有构建、缓存、组合顺序、参数验证、凭证功能和权限检查。组合的所有成员必须使用相同的 kit 语法。内置的 sbx docker-agent 工作负载目前是 v2：在添加 v3 混入时选择 v3 工作负载。

```bash
docker agent run --sandbox --sandbox-kit ./my-workload \
  --kit myorg/tooling:3 --kit-arg tool_version=1.2.3 agent.yaml

docker agent run --cloud --sandbox-kit ./my-workload \
  --kit myorg/tooling:3 myorg/coder:latest
```

工作负载必须在 PATH 上提供 `docker-agent`。`--template` 不能与 `--sandbox-kit` 结合使用；云模板启动也不能使用混入。参见[示例 v3 工作负载](https://github.com/docker/docker-agent/tree/main/docs/configuration/sandbox/kit)，它声明了网络策略、提供者凭证、共享技能、代理上下文和无头/恢复会话命令。

使用显式工作负载时，Docker Agent 禁用其主机 auto-kit，以免隐藏 sbx 提供的技能/上下文。它还将网络策略留给 kit，而不是添加创建后的允许。本地 Docker 网关身份验证使用 v3 凭证/网络混入；旧版默认启动保留其 v2 登录 kit。云网关凭证永远不会从主机转发。

> [!NOTE]
> 当前 sbx 云上传/组装的 kit 路径拒绝必需的凭证功能，并可能删除可选绑定。云模式下共享主机技能也不可用。遵循 sbx 的诊断并单独配置账户云密钥/策略；Docker Agent 不会绕过这些检查。

### 始终对给定代理使用沙箱

将 `--sandbox` 添加到[别名](/ai/docker-agent/features/cli/#docker-agent-alias)，以便每当调用该别名时自动采用沙箱路径：

```bash
docker agent alias add safe-coder myorg/coder --sandbox
docker agent run safe-coder
```

命令行上的显式 `--sandbox=false` 仍然优先，因此您可以在不触及别名的情况下为单个运行选择退出沙箱。

### 将默认值烘焙到代理配置中

代理作者可以在 YAML 本身中声明沙箱默认值。代理的任何调用者都会自动获得沙箱路径，而无需知道（或记住）传递 `--sandbox`：

```yaml
# agent.yaml
runtime:
  sandbox: true

agents:
  root:
    model: openai/gpt-4o
    description: 一个有帮助的助手
    instruction: 你是一个有帮助的助手。
    toolsets:
      - type: shell
```

```bash
docker agent run agent.yaml   # 自动在沙箱中运行
```

规则与别名相同：CLI 上的显式 `--sandbox=false` 覆盖配置默认值，因此您可以在不编辑其 YAML 的情况下在主机上调试代理。

### 声明网络允许列表

运行器已经自动打开[工具安装主机](#网络允许列表)和[模型网关](#本地沙箱模式如何工作)，但与那些解析器无法推断的端点通信的代理（自定义 MCP 服务器、第三方 API、aqua 解析器未覆盖的注册表）仍会在首次联系时看到沙箱代理的 403。

在 `runtime.network_allowlist` 中声明这些主机，它们将与推断的集合合并，以便代理可以在第一次请求时访问它们：

```yaml
# agent.yaml
runtime:
  sandbox: true
  network_allowlist:
    - api.example.com
    - registry.npmjs.org
```

每个条目是带有可选 `:port` 后缀的主机名。包含逗号或空格的条目会被忽略并发出警告，防止单个条目将多个规则偷偷带入策略引擎。运行器在启动前打印结果允许列表，以便您可以准确审计运行打开了哪些主机。

### 持久化您自己的允许列表

对于您在代理之间不断需要的主机（企业代理、自托管注册表等），`docker agent sandbox allow` 将条目一次性写入 `~/.config/cagent/config.yaml`，并在每次后续 `--sandbox` 运行时将其与推断的和代理声明的集合合并：

```bash
# 我刚在 api.example.com 上收到 `Blocked by network policy` 403。
docker agent sandbox allow api.example.com

# 查看当前持久化的内容。
docker agent sandbox list

# 删除不再需要的主机。
docker agent sandbox deny api.example.com
```

当 kit 的每工具集主机解析器失败时（启动摘要中的 `! using fallback host set` 行），运行器现在会打印指向此命令的提示，以便您可以将缺失的主机变成一行持久修复，而不是依赖更宽泛的保守后备主机集。

## 沙箱模板

沙箱模板是沙箱虚拟机启动时使用的 OCI 镜像。它决定了基础操作系统和虚拟机内可用的工具，包括 `docker-agent` 二进制文件是否已经存在。`--template`（或沙箱后端 `create` 命令上的 `-t`）选择它。

### 默认模板

`--template` 默认为 `docker/docker-agent-sbx-templates:latest`，这是此仓库自己的 CI 从最新的 `v*` 版本构建和发布的模板 — 参见[仓库发布的模板](#仓库发布的模板)了解其内容和其他可用标签。

### 仓库发布的模板

此仓库自己的 CI 构建和发布沙箱模板 — 来自 [`Dockerfile`](https://github.com/docker/docker-agent/blob/main/Dockerfile) 的 `template` 阶段 — 作为 `docker/docker-agent-sbx-templates`：

| 标签 | 构建自 | 使用时机 |
| --- | --- | --- |
| `:latest` | 最新的 `v*` 版本 | 您想要具有版本稳定性的最新 Docker Agent 模板（默认）。 |
| `:edge` | 当前 `main` 分支 | 您想要今天的 `main` 构建并能容忍较低的稳定性。 |

（每个版本还发布匹配的版本固定标签，例如 `docker/docker-agent-sbx-templates:1.2.3`。）

`:latest` 是默认值。仅当您特别需要未发布的修复或功能并能容忍偶尔的问题时才使用 `:edge`。对于可重现的运行，固定到摘要而不是标签，例如 `docker/docker-agent-sbx-templates@sha256:...`。

使用 `--template` 选择：

```bash
$ docker agent run --sandbox --template docker/docker-agent-sbx-templates:edge agent.yaml
```

或直接将 [`sbx`](/ai/sandboxes/) CLI 指向它，而不通过 Docker Agent：

```bash
$ sbx create -t docker/docker-agent-sbx-templates:latest
```

> [!TIP]
> [`sbx` 文档](/ai/sandboxes/) 独立于 Docker Agent 涵盖沙箱 CLI 和运行时。

### 它们包含什么

此仓库 [`Dockerfile`](https://github.com/docker/docker-agent/blob/main/Dockerfile) 中的 `template` 阶段层叠在 `docker/sandbox-templates:shell-docker` 之上，并添加：

- `docker-agent` 二进制文件。
- `vim` 和 `tmux`，用于在虚拟机内进行交互式调试。
- `kubectl`，用于从虚拟机内与 Kubernetes 集群交互。
- **AWS CLI**（`aws`），用于从虚拟机内使用 AWS。
- **`docker-mcp`** Docker CLI 插件，安装在 `~/.docker/cli-plugins/docker-mcp`。

镜像携带标签 `com.docker.sandboxes.flavor=docker-agent-docker`，以便沙箱工具可以识别它。

## 示例

```yaml
# agent.yaml
agents:
  root:
    model: openai/gpt-4o
    description: 带有沙箱化 shell 的代理
    instruction: 你是一个有帮助的助手。
    toolsets:
      - type: shell
```

```bash
docker agent run --sandbox agent.yaml
```

## 本地沙箱模式如何工作

1. `--sandbox` 告诉 Docker Agent 在可用时调用独立 `sbx`，否则调用 `docker sandbox`。
2. 从通过 `--template` 传递的镜像创建新的沙箱虚拟机。
3. 当前工作目录挂载到虚拟机中；镜像或工作负载 kit 提供代理二进制文件。
4. [auto-kit](#auto-kit) 在主机上暂存并以只读方式绑定挂载到虚拟机中，以便代理在沙箱内看到其技能和提示文件。
5. 默认拒绝网络代理为配置的[模型网关](/ai/docker-agent/features/cli/#runtime-configuration-flags)和代理的 MCP/LSP 工具集需要的任何包主机打开。
6. 所有工具（shell、文件系统、后台作业等）在虚拟机内运行。
7. Docker Agent 将本地沙箱生命周期管理留给 sbx。命名沙箱仅对相同的启动配置重用（工作区、确切的挂载模式、模板、有序的 kit 和参数以及本地 kit 内容）。更改的配置获得新名称；以前的沙箱永远不会自动删除。使用 `sbx rm --force NAME` 显式删除未使用的沙箱。

### 默认模板包含什么

默认模板（`docker/docker-agent-sbx-templates:latest`）从此仓库自己的 `Dockerfile` 构建 — 参见[它们包含什么](#它们包含什么)了解确切内容，包括 `docker-mcp` CLI 插件。

## Auto-Kit

沙箱虚拟机有自己的文件系统和 `$HOME` — 主机的 `~/.agents/skills/`、`~/.claude/skills/`、项目级 `.agents/skills/` 或像 `AGENTS.md` 和 `CLAUDE.md` 这样的提示文件都不在其中可见。为了弥补这一差距，Docker Agent 自动构建一个 **kit**：在沙箱启动之前在主机上暂存的自包含目录，并以只读方式绑定挂载到虚拟机中的相同路径。

此主机 auto-kit 与 sbx 工作负载/混入 kit 不同。它为带有代理引用的本地默认模板启动构建，但不用于 `--cloud` 或 `--sandbox-kit`。可以通过 `--no-kit` 选择退出。

### 暂存的内容

对于命令行上引用的代理，kit 收集：

- **本地[技能](/ai/docker-agent/features/skills/)** — 在主机上发现的每个 `SKILL.md`（全局 `~/.codex/skills/`、`~/.claude/skills/`、`~/.agents/skills/`，加上项目 `.claude/skills/`、`.github/skills/` 和 `.agents/skills/`）被复制到 `<kit>/skills/<skill-name>/` 下。沙箱内的技能加载器从 kit 而不是（不存在的）主机 `$HOME` 读取。
- **提示文件** — 通过代理的 `add_prompt_files`（`AGENTS.md`、`CLAUDE.md`、…）引用的每个文件都被收集。已经在工作目录下的文件保持不变（实时工作区挂载显示它们）；工作目录之外的文件（例如 `$HOME` 中的 `AGENTS.md`）被复制到 `<kit>/prompt_files/` 下。
- **清单** — `<kit>/manifest.json` 记录暂存的内容。磁盘上的副本经过清理，因此不能用于从沙箱内部映射主机文件系统。

启动前，Docker Agent 打印暂存内容的摘要，以便您可以准确看到代理在沙箱内可以访问哪些技能和提示文件。

构建 kit 时，`add_prompt_files` 条目必须是本地相对路径（例如 `AGENTS.md` 或 `instructions/AGENTS.md`），而不是绝对路径或通过 `..` 转义的路径。暂存写入限制在 kit 目录内，包括当目标包含符号链接时。

技能遍历和文件读取锚定到技能目录，因此用转义符号链接替换文件或父目录不能将外部内容复制到 kit 中。支持指向技能目录的文件符号链接（相对或绝对）；外部、悬空和目录符号链接被跳过。

### 密钥编辑

复制到 kit 中的每个文本文件都通过 [portcullis](https://github.com/docker/portcullis) 运行，它在暂存副本中编辑匹配其检测模式的密钥（API 密钥、令牌等）。每当至少一个密钥被替换时，kit 的打印摘要会将文件标记为 `(redacted)`。检测是尽力而为的 — portcullis 识别常见的密钥格式，但新颖或混淆的令牌可能会漏过，因此 kit 不能替代首先将密钥排除在技能源之外。

### 网络允许列表

沙箱模板附带默认拒绝网络代理，允许主要模型提供者但阻止 `*.docker.com` 和自动安装程序访问的每个包注册表/源主机。当代理声明具有 `command` 和可安装 `version` 的 MCP 或 LSP 工具集时，kit 构建针对 [aqua](https://aquaproj.github.io/) 注册表解析每个工具集的包，并计算沙箱内自动安装程序需要的最小主机集（Go 模块代理 + `go_install` 包的工具链引导、`github_release` 包的 GitHub 发布主机等）。这些主机、`models.dev`（需要它以便沙箱内代理可以解析模型元数据如上下文限制、定价和功能 — 没有它，第一次目录查找会以 `403 Blocked by network policy` 错误失败）和配置的 [`--models-gateway`](/ai/docker-agent/features/cli/#runtime-configuration-flags) — 然后在沙箱代理上列入允许。如果每工具集注册表查找失败，则使用保守的后备联合，以便运行仍然可以成功；受影响的工具集在打印的摘要中显示。

### 缓存

Kit 存储在 Docker Agent 缓存目录下（macOS 上为 `~/Library/Caches/cagent/sandbox-kits/<hash>`），按代理引用的内容哈希键控。在运行之间重用相同的代理会就地重用相同的 kit 目录；磁盘使用受您运行的不同代理数量限制。Kit 在运行之间故意保留在磁盘上，因为重用的沙箱虚拟机持有对 kit 绑定挂载路径的硬引用 — 删除它会使沙箱无法启动。

### 禁用 kit

传递 `--no-kit` 完全跳过 kit 构建。代理然后在没有 Docker Agent 暂存的主机技能或外部提示文件的情况下运行。工具安装主机推断被跳过；网关、models.dev 和声明的/用户允许仍然适用于默认本地启动。用于调试沙箱本身，或用于不依赖主机技能的代理。

```bash
docker agent run --sandbox --no-kit agent.yaml
```

> [!WARNING]
> **限制**
>
> - 仅仅因为它们共享工作区，旧版/用户创建的沙箱既不会被采用也不会被删除。更改的启动配置使先前的沙箱保持完整。为了可重现性，按摘要固定远程 kit/镜像；可变标签在重用时不会刷新。
> - 只有工作目录、代理配置目录和（暂存时）kit 目录被挂载；其他主机文件对代理不可见。
> - 网络出口受沙箱后端的默认拒绝策略加上上述每次运行允许列表的约束。

显式本地 `--data-dir`（或 `DOCKER_AGENT_DATA_DIR`）和 `--cache-dir` 覆盖仅在可写工作区内时才被转发；其外部的路径被拒绝，而不是静默使用不同的会话数据库或公开另一个主机目录。
