---
title: 默认安全策略
description: 在你更改任何设置之前，沙箱允许和阻止的内容。
---

# 默认安全策略

本页面描述本地沙箱。有关云行为和限制，请参阅
[比较本地和云沙箱](/ai/sandboxes/cloud/local-vs-cloud)。

使用 `sbx run claude` 创建的沙箱，在没有额外标志的情况下，具有以下安全策略。

## 网络默认设置

所有出站 TCP 流量（包括 HTTP、HTTPS 和 SSH）都会被阻止，除非显式规则允许目标。出站 UDP 默认禁用。要使用它，请开启[实验性 UDP 功能](/ai/governance/local/network-rules#allow-outbound-udp)
并添加 UDP 允许规则。ICMP 被阻止。DNS 查询使用沙箱的内部解析器，该解析器会强制执行网络策略。

运行 `sbx policy ls` 查看你的安装的活动网络规则。规则可以通过 `sbx policy` CLI 在每台机器上进行自定义，也可以在组织范围内集中管理。组织级别的规则优先于本地规则。请参阅[沙箱治理](/ai/governance/)。

## 工作区默认设置

当你不传递工作区路径时，`sbx run` 会挂载当前目录。代理可以读取、写入和删除该目录中的任何文件，包括隐藏文件、配置文件、构建脚本和 Git 钩子。

如果解析后的路径与 Docker Sandboxes 的配置、状态或文件系统凭证目录重叠，工作区和额外的主机挂载会默认被拒绝，即使是只读访问也是如此。家目录工作区可以包含这些目录。选择更窄的项目目录，或使用 [`mounts.allowSensitiveState`](/ai/sandboxes/configuration/settings#mountsallowsensitivestate) 显式授予访问权限。

[组织文件系统策略](/ai/governance/organization/policies/filesystem)也可以阻止工作区和额外的主机挂载。如果你受到治理，策略必须允许主机路径以满足挂载所需的访问权限：只读挂载需要 `read` 权限，可写挂载需要 `read` 和 `write` 权限。拒绝规则优先于允许规则。启用 `mounts.allowSensitiveState` 不会绕过这些策略。

当你从 `sbx create` 中省略工作区路径时，沙箱不会挂载主机工作区。代理使用沙箱模板的默认工作目录。Docker 提供的代理模板使用 `/home/agent/workspace`。如果模板没有定义可用的绝对工作目录，守护进程会使用该路径。此目录中的文件在停止和重启之间持久化，并在你删除沙箱时被删除。有关可用的工作区模式以及在直接挂载会话后需要检查的内容，请参阅[工作区隔离](/ai/sandboxes/security/isolation#workspace-isolation)。

## 共享技能默认设置

默认情况下，为支持的代理创建的沙箱以只读方式挂载持久化的共享技能存储。
[`skills.defaultMode`](/ai/sandboxes/configuration/settings#skillsdefaultmode) 设置可以更改此默认值，`--skills` 在创建时会覆盖它。具有 `readwrite` 访问权限的沙箱可以更改其他参与沙箱加载的技能，包括那些具有 `readonly` 访问权限的沙箱。在创建沙箱时使用 `--skills=off` 来省略共享存储。现有的沙箱会保留它们的挂载，直到重新创建。请参阅[共享代理技能](/ai/sandboxes/workflows/agent-skills)。

## 凭证默认设置

除非你使用 `sbx secret` 或环境变量提供凭证，否则沙箱无法使用任何凭证。当提供凭证时，主机端代理会将它们注入到出站 HTTP 头中。代理无法读取原始凭证值。

有关设置说明，请参阅[凭证](/ai/sandboxes/configuration/credentials)。

## 代理在沙箱内的能力

代理在沙箱 VM 内具有完全控制权：

- `sudo` 访问权限（代理以非 root 用户运行，具有 sudo 权限）
- 用于构建镜像和运行容器的私有 Docker Engine
- 通过 `apt`、`pip`、`npm` 和其他包管理器安装包
- 对 VM 文件系统的完全读写访问

代理在 VM 内安装或创建的所有内容，包括包、Docker 镜像、无挂载的工作区文件和配置更改，都会在停止和重启周期之间持久化。当你使用 `sbx rm` 删除沙箱时，VM 及其内容会被删除。直接挂载的工作区文件和共享技能存储会保留在主机上，作为克隆源使用的仓库也是如此。

## 默认阻止的内容

以下内容对所有沙箱都被阻止，无法通过策略配置进行更改：

- 显式挂载的工作区和共享技能存储之外的主机文件系统访问
- 主机 Docker 守护进程
- 沙箱之间的直接网络通信
- 直接的外部 ICMP 连接

到不在允许列表中的目标的出站 TCP 默认也被阻止，但你可以使用 `sbx policy allow` 添加允许规则。
