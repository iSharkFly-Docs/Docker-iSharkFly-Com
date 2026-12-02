---
title: 隔离层
description: Docker Sandboxes 如何使用虚拟化、网络、Docker Engine、工作区和凭证边界隔离 AI 代理。
---

# 隔离层

本页面描述本地沙箱。有关云行为和限制，请参阅
[比较本地和云沙箱](/ai/sandboxes/cloud/local-vs-cloud)。

AI 编码代理需要代表你执行代码、安装包和运行工具。Docker Sandboxes 在自己的 microVM 中运行每个代理。五个隔离层保护你的主机：虚拟化、网络、Docker Engine、工作区和凭证代理。

## 虚拟化隔离

每个沙箱都在具有自己 Linux 内核的轻量级 microVM 内运行。与共享主机内核的容器不同，沙箱 VM 无法访问主机进程、文件或其定义边界之外的资源。

- **进程隔离：** 每个沙箱有单独的内核；VM 内的进程对主机和其他沙箱不可见
- **文件系统隔离：** 当你传递工作区路径或使用 `sbx run`（默认为当前目录）时，会共享主机工作区。对于尚未选择退出的支持的代理，专用的[共享技能存储](/ai/sandboxes/workflows/agent-skills)也与主机共享。VM 文件系统的其余部分在重启之间持久化，但在你删除沙箱时会被删除。指向工作区范围之外的符号链接不会被跟随。
- **完全清理：** 当你使用 `sbx rm` 删除沙箱时，VM 及其内部的所有内容都会被删除

代理在 VM 内以非 root 用户运行，具有 sudo 权限。虚拟化边界是隔离控制，而不是 VM 内的权限分离。

本地沙箱中的进程可以向主机剪贴板写入文本，但无法读取现有的剪贴板文本。主机剪贴板图像读取是一个单独的选择加入功能。在运行不受信任的代码后，在主机上粘贴之前请检查剪贴板内容。

## 网络隔离

每个沙箱都有自己的隔离网络。沙箱无法相互直接通信或与主机共享网络。要通过策略控制的连接访问主机上运行的服务，请参阅[从沙箱访问主机服务](/ai/sandboxes/workflows/development#accessing-host-services-from-a-sandbox)。

所有出站 TCP 流量都通过主机上的代理，该代理强制执行网络策略。沙箱根据客户端的配置通过前向代理或透明代理路由流量。两者都强制执行网络策略。有关如何设置网络策略，请参阅[沙箱治理](/ai/governance/)。只有前向代理为 AI 服务[注入凭证](/ai/sandboxes/configuration/credentials)。

出站 UDP 默认禁用。当你开启[实验性 UDP 出站](/ai/governance/local/network-rules#allow-outbound-udp)时，网络策略控制其目标。ICMP 被阻止。DNS 查询使用沙箱的内部解析器，该解析器强制执行网络策略。TCP 连接仅在策略规则匹配目标时才允许。

有关默认允许的域集，请参阅[默认安全策略](/ai/sandboxes/security/defaults)。要通过企业或上游代理转发允许的流量，请参阅[配置上游代理](/ai/sandboxes/configuration/upstream-proxy)。

## Docker Engine 隔离

代理通常需要构建镜像、运行容器和使用 Docker Compose。将主机 Docker 套接字挂载到容器中会使代理完全访问你的环境。

Docker Sandboxes 通过在沙箱环境内运行一个与主机隔离的单独 [Docker Engine](/engine/) 来避免这种情况。当代理运行 `docker build` 或 `docker compose up` 时，这些命令会针对该引擎执行。代理没有到主机 Docker 守护进程的路径。

此 Docker Engine 边界适用于在沙箱 VM 内运行的进程。它不适用于通过 [MCP 网关](/ai/sandboxes/mcp-gateway)注册的本地 stdio MCP 服务器。这些服务器在主机上运行，在沙箱 VM 之外。如果本地 MCP 服务器启动 Docker 容器，它会使用主机上的 Docker。

每个沙箱 VM 运行自己的 Docker Engine。代理在 VM 内运行，与该引擎一起，并驱动它在 VM 内创建容器：

```mermaid
flowchart TB
  subgraph host["主机系统"]
    subgraph hostd["主机 Docker 守护进程"]
      hc["你的容器和镜像"]
    end
    subgraph vm["沙箱 (microVM)"]
      a["代理"]
      subgraph e["沙箱 Docker 引擎"]
        c["代理创建的容器"]
      end
      a -->|"docker build / compose up"| e
    end
  end
  style host fill:#3b82f622,stroke:#3b82f6
```

## 工作区隔离

创建沙箱时，选择代理如何接收工作区：

- **无挂载**（`sbx create` 没有路径）：沙箱不接收主机工作区。代理在沙箱自己的文件系统中工作。
- **直接挂载**（如 `.` 的路径）：代理对你的工作树有读写访问权限。代理的编辑和主机文件系统之间没有边界。
- **克隆模式**（`--clone` 和 Git 路径）：你的仓库以只读方式挂载到 VM，代理在 VM 内的私有克隆上工作。代理的编辑永远不会到达主机，直到你获取它们。

有关直接挂载和克隆模式的工作流程，请参阅 [Git 工作流程](/ai/sandboxes/workflows/git)。

### 无挂载

从 `sbx create` 中省略工作区路径以创建无挂载的沙箱，然后按名称附加：

```console
$ sbx create --name scratch claude
$ sbx run --name scratch
```

代理使用沙箱模板的默认工作目录。Docker 提供的代理模板使用 `/home/agent/workspace`。如果模板没有定义可用的绝对工作目录，守护进程会使用该路径。那里的文件保留在沙箱内，在停止和重启之间持久化，并在你删除沙箱时被删除。无挂载的沙箱不会暴露主机项目目录，但单独配置的主机资源（如共享技能存储）仍然可以挂载。

### 直接挂载

传递工作区路径以将其作为读写挂载共享到 VM 中。代理和主机看到相同的文件，代理进行的更改在写入后立即出现在主机上。当你不传递路径时，`sbx run` 会挂载当前目录：

```console
$ sbx run claude
```

直接挂载通过路径强制访问。如果工作区文件是指向工作区外部文件的硬链接，代理可以通过工作区路径读取和修改底层文件。更改会影响该文件的每个硬链接，包括授权工作区之外的链接。文件系统访问策略不会阻止此访问，因为它们评估工作区路径而不是同一文件的其他路径。[克隆模式](#clone-mode)通过以只读方式挂载主机仓库来防止通过主工作区进行写入。

直接挂载为代理提供对工作区的广泛写入访问权限。代理可以创建、修改或删除工作区文件，包括：

- 源代码和配置文件
- 构建文件（`Makefile`、`package.json`、`Cargo.toml`）
- Git 钩子（`.git/hooks/`）
- CI 配置（`.github/workflows/`、`.gitlab-ci.yml`）
- IDE 配置（`.vscode/tasks.json`、`.idea/` 运行配置）
- AI 项目配置和设置（`.claude/`、`.codex/`）
- 隐藏文件、shell 脚本和可执行文件

当你触发正常的开发操作——提交、推送、构建或在 IDE 中打开项目时，这些文件中的一些会执行代码。在执行这些操作之前，请在任何代理会话后检查它们：

- Git 钩子（`.git/hooks/`）在提交、推送和其他 Git 操作时运行。这些位于 `.git/` 内，不会出现在 `git diff` 输出中——使用 `ls -la .git/hooks/` 单独检查它们。
- CI 配置（`.github/workflows/`、`.gitlab-ci.yml`）在推送时运行。
- 构建文件（`Makefile`、`package.json` 脚本、`Cargo.toml`）在构建或安装步骤期间运行。
- IDE 配置（`.vscode/tasks.json`、`.idea/`）可以在你打开项目时运行任务。
- AI 项目配置和设置（`.claude/settings.json`、`.codex/config.toml`）可以定义自动执行的钩子和启动命令。

#### 沙箱环境文件

沙箱环境文件可以声明在主机上以你的权限运行的生命周期和凭证命令。在运行这些命令之前，`sbx` 会在环境计划中显示它们并要求批准。在批准主机命令之前，请检查计划。

有关文件放置和只读保护，请参阅[沙箱环境文件](/ai/sandboxes/configuration/environment-files#workspace)。

> [!WARNING]
> 像对待来自不受信任的贡献者的拉取请求一样对待沙箱修改的工作区文件：在主机上信任它们之前请检查。

### 克隆模式

当你使用 [`--clone`](/ai/sandboxes/usage#clone-mode) 启动沙箱时，代理永远不会直接针对你的主机仓库工作。即使在 VM 内拥有完全的 root 权限，它也无法修改你的 `.git` 目录、工作树或主机上的任何跟踪文件。

> [!IMPORTANT]
> 克隆模式保护你的主机仓库免受修改，**而不是免受检查**。你的仓库仍然以只读方式挂载到沙箱中，包括未跟踪的文件和被 `.gitignore` 排除的文件。像 `.env` 这样的文件仍然可以被代理读取。将机密存储在工作目录之外，或改用[凭证隔离](#credential-isolation)。

```mermaid
flowchart LR
  subgraph host["主机仓库 (未触及)"]
    direction TB
    repo[".git/ + 工作树"]
    remote["远程 sandbox-&lt;name&gt;"]
  end
  subgraph vm["沙箱 VM"]
    direction TB
    mount["/run/sandbox/source<br/>(只读绑定挂载)"]
    clone["私有克隆 (RW)<br/>代理在此编辑"]
    upload["git upload-pack"]
  end
  repo -->|"只读绑定挂载"| mount
  mount -->|"git clone"| clone
  clone --> upload
  upload -->|"通过守护进程套接字 git fetch"| remote
```

如何强制执行边界：

- 你的仓库的 Git 根目录以只读方式挂载在 `/run/sandbox/source`。挂载覆盖你的整个工作目录，包括未跟踪的文件和被 `.gitignore` 排除的文件。代理在 VM 内所做的任何事情都无法通过该挂载写回，但 Git 根目录下的所有文件在沙箱内都是可读的。这包括 Git 未跟踪的凭证文件，如 `.env`。
- 代理在沙箱内的私有克隆上工作。克隆有自己的索引、自己的引用和自己的工作树。对克隆的写入永远不会到达主机。
- 你的主机仓库获得一个 `sandbox-<sandbox-name>` Git 远程，用于从沙箱获取提交。默认情况下，获取使用守护进程套接字，仅限于你的主机用户。获取会将提交下载到主机仓库；你通过检出或合并获取的分支来选择将哪些更改带入工作树。有关兼容模式和远程生命周期详细信息，请参阅[沙箱远程行为](/ai/sandboxes/workflows/git#sandbox-remote-behavior)。

实际保证：

- 代理无法修改主机上的任何跟踪文件或 `.git/` 下的任何字节。受损或有错误的代理无法放置 `.git/hooks/pre-commit`、更改 `.github/workflows/` 或将更改偷偷放入工作树。
- 主机和沙箱内的并发 `git` 命令无法在共享的 `.git/index` 或共享的引用上竞争——没有共享的可写 Git 状态。
- 凭证、签名密钥以及仓库的 `.git/config` 中的任何设置都保留在主机上。代理的克隆有自己的独立配置。

当你希望在代理的 Git 活动和主机仓库之间建立强边界时，请使用克隆模式——例如，运行不熟悉的代理、同时在同一仓库上运行多个代理，或在代理工作时保持工作树干净。

## 凭证隔离

大多数代理需要其模型提供者的 API 密钥。主机端代理不是将密钥传递到沙箱中，而是拦截出站 API 请求，并在转发每个请求之前注入认证头。

凭证值永远不会存储在 VM 内。除非你显式设置它们，否则它们在沙箱内不可用作环境变量或文件。这意味着受损的沙箱无法从本地环境读取 API 密钥。

SSH 代理转发默认启用。私钥保留在主机上，但沙箱内的任何进程都可以要求转发的代理进行身份验证或签名数据。Docker Sandboxes 仅转发它识别为 SSH 代理的套接字。当禁用转发、配置不可用或无法使用所选套接字时，沙箱不会接收 SSH 代理。

有关如何存储和管理凭证，请参阅[凭证](/ai/sandboxes/configuration/credentials)。
