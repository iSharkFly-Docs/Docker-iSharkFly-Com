---
title: sbx create
description: 为代理创建沙箱
---

# sbx create

**描述：** 为代理创建沙箱

**用法：** `sbx create AGENT|SANDBOX_KIT [PATH...] [flags]`

## 描述

创建一个可访问主机工作区的代理沙箱。

第一个位置参数可以是内置代理名称或沙箱工具包引用。沙箱工具包引用可以是本地目录、ZIP 文件、git 仓库或 OCI 引用。相对本地引用必须是显式路径，如 ./my-kit 或 ../my-kit.zip。kit.shortcuts.&lt;agent> 设置（sbx settings set kit.shortcuts.claude myorg/claude:latest）使该代理名称解析为本地沙箱的配置工具包引用；云沙箱忽略此设置。

省略路径可创建没有工作区绑定挂载的沙箱：代理将在容器自己的文件系统中工作，而不是在您的文件上工作。

使用 "sbx run --name SANDBOX" 在创建后连接到代理。

可用代理：claude、codex、copilot、cursor、devin、docker-agent、droid、kiro、opencode、shell

使用 --cloud：
为代理创建云沙箱。

云沙箱没有主机工作区，因此代理后面没有路径。大小由 --cpus 和 --memory 决定，必须落在可计费的形状上；没有它们的云沙箱获得 2 个 CPU 和 4 GiB。使用 -t / --template 命名的模板必须已存在于云注册表中。

云沙箱使用云网络策略。主机网络和 HTTP 策略不适用。使用 "sbx --cloud policy init <allow-all|balanced|deny-all>" 设置云账户默认值。

创建后，使用 "sbx --cloud attach SANDBOX" 加上 create 打印的沙箱 ID 来连接到代理。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--allow-network` |  | 允许云沙箱出口的网络模式（仅限云；可多次指定） |
| `--clone` |  | 在主机 Git 仓库的私有容器内克隆上运行代理（只读挂载），而不是绑定挂载工作区；代理的提交可通过主机上的 sandbox-&lt;name> git 远程访问 |
| `--cpus` | `0` | 分配给沙箱的 CPU 数量（0 = 自动：所有主机 CPU，Linux arm64 上最多 16 个） |
| `--deny-network` |  | 在创建时添加每个沙箱的网络拒绝规则。可多次指定。该规则仅适用于新沙箱，稍后可使用 'sbx policy ls &lt;NAME>' 或 'sbx policy rm network --sandbox &lt;NAME> --resource &lt;HOST>' 列出或移除。在集中治理下是安全的，因为本地拒绝只能缩小而不能扩大出口。 |
| `-e`, `--env` |  | 在沙箱中设置环境变量（可重复）：KEY=VALUE，或裸 KEY 从当前环境获取值 |
| `--env-file` |  | 从文件读取环境变量（可重复）。--env 优先于任何文件；后面的文件优先于前面的文件 |
| `--image-ref` |  | 内联模式云创建的 OCI 镜像引用（与 --template 互斥；需要 --cpus 和 --memory） |
| `--kit` |  | **实验性** 额外的工具包引用（必须是混入；目录、ZIP、git 或 OCI）。可多次指定 |
| `--kit-arg` |  | **实验性** 工具包声明的参数值，格式为 name=value（适用于所有工具包）或 kit.name=value（适用于一个）（可重复） |
| `--kit-args-file` |  | **实验性** name=value 工具包参数文件，每行一个（可重复）；--kit-arg 覆盖 |
| `-m`, `--memory` |  | 二进制单位的内存限制（例如 512m、8g）。最小：512 MiB。默认：主机内存的 50%，限制在 512 MiB-32 GiB。最大：主机内存。超过主机内存 75% 时警告 |
| `--mount` |  | 将主机目录绑定到工具包 host-mount@1 路径（可重复）：HOST:SANDBOX_PATH。只能在创建新沙箱时使用。 |
| `--name` |  | 沙箱名称（默认：&lt;agent>-&lt;workdir>；2-63 个 ASCII 字母、数字、连字符或句点；每个点分隔的部分必须以字母或数字开头和结尾；使用 --cloud 时拒绝句点；'default' 保留；在 Windows 上，设备名称如 'con' 也保留） |
| `--no-progress` |  | 抑制进度输出 |
| `--on-timeout` |  | --ttl 过期时发生的情况：'stop' 就地停止沙箱以便稍后重新启动，'restart' 通过停止并立即启动保持运行，或 'delete' 移除它。省略此标志时，服务器在可以稍后重新启动时停止沙箱，否则删除它。使用 'restart' 时，提供的 --ttl 必须至少为 1h（仅限云）。 |
| `--page-size` |  | 客户内核页面大小：4k、16k 或 64k。默认：当安装了该内核时为主机页面大小，否则为 4k |
| `--platform` |  | 目标平台：linux/amd64 或 linux/arm64（仅限云）。使用 --image-ref 时，省略它让服务器从镜像解析平台，CLI 发送本地 CPU 作为多平台镜像的提示。使用 --template 时，省略它继承模板平台。使用沙箱工具包时，工具包的模板为此平台构建并与其他平台分开缓存；省略它保持服务器的选择。 |
| `-p`, `--publish` |  | 将沙箱端口发布到主机（可重复）：[[HOST_IP:]HOST_PORT:]SANDBOX_PORT[/PROTOCOL] |
| `--pull` |  | 镜像拉取策略（always\|missing\|never；默认：保存的本地快照为 never，v3 工具包组合为 missing，否则为 always） |
| `--skills` |  | 代理技能目录（例如 ~/.claude/skills）的共享技能存储模式：off、readonly（存储以只读方式链接，目录保持可写）或 readwrite（存储挂载在其上，写入是共享的）。默认：readonly，或配置的 skills.defaultMode 设置。 |
| `--static-mcp` |  | 形成沙箱固定（静态）MCP 集合的 MCP 服务器名称。接受逗号分隔的列表（--static-mcp notion,atlassian）、重复标志（--static-mcp notion --static-mcp atlassian）或混合；所有形式累积到同一集合。对于没有服务器的静态集合使用 none，仅限本地沙箱。集合在创建时选择一次。本地沙箱采用使用 'sbx mcp add' 注册的名称。云沙箱在云 MCP 网关上解析名称。 |
| `-t`, `--template` |  | 用于沙箱的容器镜像（默认：代理特定镜像） |
| `--ttl` |  | 云沙箱超时前的生存时间（例如 30m、2h、1h30m；单位不区分大小写），最多为您账户的最大值，或 'none' 表示没有截止时间的沙箱。'none' 需要允许它的账户和 --on-timeout stop，当省略标志时会选择它（仅限云；默认：服务器端） |
| `-v`, `--volume` |  | **实验性** 附加现有的持久卷，NAME:MOUNTPATH（仅限云，实验性；可重复） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 在当前目录为 Claude 创建沙箱
sbx create claude .

# 创建带自定义名称的沙箱
sbx create --name my-project claude /path/to/project

# 创建带额外只读工作区的沙箱
sbx create claude . /path/to/docs:ro

# 在沙箱内的指定路径挂载额外工作区
sbx create claude . /path/to/data:/workspace/data

# 创建没有工作区绑定挂载的沙箱
sbx create claude

# 从本地沙箱工具包创建
sbx create ../path/to/my-agent/

# 从本地目录或 ZIP 文件添加混入
sbx create claude --kit ./my-mixin/
sbx create claude --kit ./my-mixin.zip

# 从 Docker Hub 添加混入
sbx create claude --kit org/my-mixin:latest

# 从 OCI 引用添加混入
sbx create claude --kit ghcr.io/org/my-mixin:latest

# 从 git 仓库添加混入（git+https:// 或 git+ssh://，可选固定到 ref 和/或子目录）
sbx create claude --kit "git+https://github.com/org/repo.git#ref=v1.0&dir=mixins/foo"

# 在主机仓库的容器内克隆上运行代理；使用 git fetch sandbox-<name> 获取其提交
sbx create --clone claude .

# 为 claude 创建云沙箱
sbx --cloud create claude

# 创建带内置混入的命名云沙箱
sbx --cloud create --name my-project claude --kit ./my-mixin/

# 从云注册表中已存在的模板创建
sbx --cloud create -t TEMPLATE
```
