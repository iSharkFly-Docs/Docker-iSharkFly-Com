---
title: 安全模型
description: Docker Sandboxes 的信任边界、隔离层和安全属性。
---

# 安全模型

本页面描述本地沙箱。有关云行为和限制，请参阅
[比较本地和云沙箱](/ai/sandboxes/cloud/local-vs-cloud)。

Docker Sandboxes 在 microVM 中运行 AI 代理，使它们能够执行代码、安装包和使用工具，而无需访问你共享的资源之外的主机资源。多个隔离层保护你的主机系统。

## 信任边界

主要的信任边界是 microVM。代理在 VM 内具有完全控制权，包括 sudo 访问权限。VM 边界防止代理访问主机上除显式共享之外的任何内容。

进入 VM 的内容：

- **主机工作区目录：** 当你传递工作区路径或使用 `sbx run`（默认为当前目录）时共享。直接挂载是读写的，因此代理会就地编辑你的工作树。使用 [`--clone`](/ai/sandboxes/usage#clone-mode) 时，你的仓库会以只读方式挂载，代理在私有克隆上工作。无挂载的沙箱不共享主机工作区。
- **凭证：** 主机端代理将认证头注入到出站 HTTP 请求中。原始凭证值永远不会进入 VM。
- **网络访问：** 通过[网络策略](/ai/sandboxes/security/defaults)允许的目标的出站 TCP 连接会通过主机代理。
- 共享代理技能：默认情况下，为支持的代理创建的沙箱以只读方式在代理的技能目录挂载持久化的主机端存储。在创建时使用 `--skills` 或 [`skills.defaultMode`](/ai/sandboxes/configuration/settings#skillsdefaultmode) 选择另一种模式。现有的沙箱会保留它们的挂载，直到重新创建。
- **MCP 网关流量：** 支持的代理连接到主机端 MCP 网关端点。网关代理访问注册的 MCP 服务器。

从 VM 返回到主机的内容：

- **工作区文件更改：** 当你使用直接挂载时，在主机上实时可见。
- **出站 TCP 连接：** 通过主机代理发送到允许的目标。
- 共享技能更改：具有 `readwrite` 访问权限的沙箱可以写入主机端存储。这些更改对共享它的其他沙箱可见。

在工作区和共享技能存储之外，代理无法访问你的主机文件系统。它也无法访问你的主机 Docker 守护进程、直接访问主机网络或任何不被网络策略允许的目标。沙箱无法通过网络直接通信。除非你开启[实验性 UDP 功能](/ai/governance/local/network-rules#allow-outbound-udp)并通过网络策略允许，否则出站 UDP 被阻止。ICMP 被阻止。

MCP 服务器是一个显式的集成点。远程 MCP 服务器在 Docker Sandboxes 之外运行，本地 stdio MCP 服务器在主机上运行，而不是在沙箱 VM 内。代理可以通过 MCP 网关调用这些服务器公开的工具，在组织治理启用时受 MCP 策略约束。将本地 MCP 服务器视为可信的主机集成。

### MicroVM 隔离

这个拓扑显示了 microVM 私有的内容、显式挂载的内容以及哪些主机资源仍然在代理的范围之外。

**探索 microVM 隔离边界**

选择一个组件或标记的连接来检查什么是私有的、挂载的或不可访问的。


要跟踪通过网络策略和凭证注入的出站请求，请参阅[架构](/ai/sandboxes/architecture#follow-an-authenticated-request)。

## 隔离层

沙箱安全模型有五个层次。有关每个层次的技术细节，请参阅[隔离层](/ai/sandboxes/security/isolation)。

- **虚拟化隔离：** 每个沙箱有单独的内核。与主机没有共享内存或进程。
- **网络隔离：** 出站 TCP 流量通过主机代理，并受[默认拒绝策略](/ai/sandboxes/security/defaults)管理。实验性 UDP 出站也遵循网络策略。ICMP 被阻止。
- **Docker Engine 隔离：** 每个沙箱都有自己的 Docker Engine，没有到主机守护进程的路径。
- **工作区隔离：** 无挂载的沙箱没有主机工作区挂载。克隆模式为代理提供私有的 VM 内克隆，并以只读方式挂载你的仓库。直接模式以读写方式共享你的工作树。
- **凭证隔离：** API 密钥由主机端代理注入到 HTTP 头中。凭证值永远不会进入 VM。

## 代理在沙箱内可以做什么

在 VM 内，代理拥有完全权限：sudo 访问权限、包安装、私有 Docker Engine 以及对其沙箱内文件系统和配置的工作区的读写访问。安装的包、Docker 镜像和其他 VM 状态在重启之间持久化。有关允许和阻止的内容的完整细分，请参阅[默认安全策略](/ai/sandboxes/security/defaults)。

## 安全注意事项

沙箱将代理与主机系统隔离，但代理的操作仍然可以通过显式共享的资源和允许的网络通道影响你。

在直接模式下，工作区更改在主机上是实时的。代理编辑的文件与你在主机上看到的文件相同。这包括在正常开发过程中隐式执行的文件：Git 钩子、CI 配置、IDE 任务配置、AI 项目配置和设置、`Makefile`、`package.json` 脚本和类似的构建文件。在运行任何修改过的代码之前，请检查更改。请注意，Git 钩子位于 `.git/` 内，不会出现在 `git diff` 输出中——请单独检查它们。有关完整列表以及替代克隆模式边界，请参阅[工作区隔离](/ai/sandboxes/security/isolation#workspace-isolation)。

默认允许的域包括广泛的通配符。某些默认值（如 `*.googleapis.com`）涵盖 AI API 之外的许多服务。运行 `sbx policy ls` 查看活动规则的完整列表，并删除你不需要的条目。请参阅[默认安全策略](/ai/sandboxes/security/defaults)。

工具包以沙箱内的 root 权限运行安装命令。为了限制供应链风险，`sbx` 将工具包安装限制为默认仅允许 Docker Hub 的来源允许列表。请参阅[限制工具包来源](/ai/sandboxes/customize/use-kits#restrict-kit-sources)。

共享代理技能为跨沙箱隔离创建了一个狭窄的例外。存储可以以 `readwrite` 访问权限挂载，因此一个沙箱可以修改代理稍后在另一个沙箱中使用的指令或脚本，包括具有 `readonly` 访问权限的沙箱。这不会暴露主机文件系统的其余部分或在沙箱之间创建直接的网络路径，但它确实将参与的沙箱置于相同的信任边界内。有关详细信息和每个沙箱的选择退出，请参阅[共享代理技能](/ai/sandboxes/workflows/agent-skills)。

本地 stdio MCP 服务器在沙箱 VM 之外运行。如果你注册一个启动主机进程或主机 Docker 容器的本地 MCP 服务器，该进程或容器使用主机权限和主机隔离，而不是沙箱隔离。请参阅 [MCP 网关](/ai/sandboxes/mcp-gateway)。

## 组织范围的控制

在单个开发人员的机器上，安全和策略是在本地配置的——例如，使用 `sbx policy` 设置的网络和文件系统规则。管理员可以将这些控制转移到组织级别，以便安全、策略和访问在每个开发人员的沙箱中一致地应用，而不是依赖于本地配置。

有关组织管理员可用的控制，请参阅[组织治理](/ai/governance/organization/)。

## 了解更多

- [隔离层](/ai/sandboxes/security/isolation)：虚拟化、网络、Docker、工作区和凭证隔离如何工作
- [默认安全策略](/ai/sandboxes/security/defaults)：新沙箱允许和阻止的内容
- [管理凭证](/ai/sandboxes/configuration/credentials)：在保持值在沙箱外的同时提供和管理 API 密钥
- [沙箱治理](/ai/governance/)：在本地或整个组织中配置网络、文件系统和 MCP 策略
