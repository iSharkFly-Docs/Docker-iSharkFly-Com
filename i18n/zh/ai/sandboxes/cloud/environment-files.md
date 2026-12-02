---
title: 在云中使用环境文件
description: 使用 sbx env 创建可重复的云沙箱，复制您的项目，与代理一起工作，并检索您的更改。
---

# 在云中使用环境文件

使用环境文件与项目贡献者共享云沙箱的代理、工具、环境变量和资源限制。运行 `sbx --cloud env` 在 Docker 托管的基础设施上应用该配置。

云环境有自己的文件系统。它不会挂载或同步您机器上的目录，因此请在文件中省略 `workspace`。将您的项目复制到沙箱中或在那里克隆它，并在删除沙箱之前将结果复制回来或推送您的提交。凭据和网络策略也与您的本地沙箱配置分开。主机生命周期命令仍在您的机器上运行，具有您的权限。

> [!NOTE]
> `sbx env` 是实验性的。命令接口和文件格式可能会更改。

## 准备您的环境

完成[云前提条件](/ai/sandboxes/cloud/#prerequisites)，包括激活云访问权限和使用 `sbx login` 登录。将收取云计算费用。

本演练使用 Claude Code 处理名为 `web-app` 的本地项目。在创建沙箱之前，在云密钥存储中配置 Anthropic API 密钥：

```console
$ sbx --cloud secret set anthropic
```

该命令会提示输入密钥。有关其他代理和身份验证选项，请参阅[云代理身份验证](/ai/sandboxes/cloud/credentials)。为本地沙箱配置的凭据在云中不可用。

如果您希望代理将更改推送到 GitHub，请在创建沙箱之前配置 GitHub 令牌：

```console
$ sbx --cloud secret set github --sandbox cloud-web-app
```

该命令会提示输入令牌。使用具有仓库写入权限的令牌。`--sandbox` 值必须与环境的 `name` 匹配。云环境在创建时选择其凭据：之后添加 GitHub 密钥不会使其对现有环境可用。如果您稍后决定推送，请先复制您的工作，然后使用该密钥重新创建环境。

将以下内容保存为项目根目录中的 `cloud.sbxenv.yaml`。如果您愿意，可以将文件保存在其他地方：它的位置不决定哪些文件在云沙箱中可用。

```yaml
schemaVersion: "1"
name: cloud-web-app
agent: claude

env:
  NODE_ENV: test

sandboxOptions:
  cpus: 2
  memory: 4g
```

这选择 Claude Code，为沙箱设置 `NODE_ENV`，并请求两个 CPU 和 4 GiB 内存。资源限制必须匹配[云大小](/ai/sandboxes/cloud/usage#choose-resources-and-platform)。您还可以添加 [`kits`](/ai/sandboxes/configuration/environment-files#kits) 来安装项目工具。

## 创建沙箱并添加您的项目

从您的项目目录，查看计划并创建沙箱但不附加：

```console
$ sbx --cloud env plan ./cloud.sbxenv.yaml
$ sbx --cloud env create --ttl 2h --on-timeout delete ./cloud.sbxenv.yaml
```

该计划显示配置和继承的云凭据。创建会要求您在应用之前批准该计划。此示例在两小时后明确删除沙箱，因此请在此之前检索您的工作。如果没有超时标志，云沙箱会在一小时后过期，服务会停止可恢复的沙箱并删除其余的。有关其他选项，请参阅[配置过期时间](/ai/sandboxes/cloud/usage#configure-expiration)。

将您的项目复制到沙箱的工作区：

```console
$ sbx --cloud cp . cloud-web-app:/home/agent/workspace/web-app
```

首次复制时使用不存在的目标。将目录复制到现有目录会将其嵌套在源名称下。查看您正在上传的文件：`cp .` 不遵守 `.gitignore`。它包含隐藏文件如 `.env`、Git 历史记录、依赖项和构建输出。对于较大的项目，准备一个仅包含要上传文件的干净暂存目录，然后复制该目录。复制是一次性传输：之后任何一方的编辑都不会同步。目录上传会跳过符号链接和空目录，并报告跳过的内容。在沙箱内安装依赖项，而不是复制本地依赖目录。

对于 Git 工作流程，您也可以在沙箱内克隆仓库并将提交推送到远程。为私有仓库访问配置[云凭据](/ai/sandboxes/cloud/credentials)，并为项目需要的目标配置[云网络策略](/ai/sandboxes/cloud/network-policy)。复制包含未提交的本地工作；克隆特定提交为贡献者提供可重现的起点。

### 自动化初始上传

要在每次创建新沙箱时上传您的项目，请在环境文件中添加 `postCreate` 命令。这会将初始上传作为设置的一部分自动化。

```yaml
lifecycle:
  postCreate:
    - name: Upload project
      command: sbx --cloud cp . "$SBX_SANDBOX_NAME:/home/agent/workspace/web-app"
```

这里，`.` 解析为包含环境文件的目录。如果您将文件保存在其他地方或从暂存目录上传，请将命令的 `workdir` 设置为项目或暂存目录。与手动复制相同的文件选择规则适用，包括复制被忽略的文件和跳过符号链接和空目录。

该命令在沙箱创建后和 `run` 附加到代理之前在您的机器上运行。`SBX_SANDBOX_NAME` 包含沙箱名称，包括任何 `--name` 覆盖。重新连接会跳过 `postCreate`，保留代理的工作。之后的本地编辑不会自动上传。

有了这个块，使用 `sbx --cloud env run ./cloud.sbxenv.yaml` 创建沙箱、上传项目并附加到代理。它替代了未来沙箱创建的手动上传步骤。

如果上传失败，沙箱已经创建并保持可用。检查它并手动完成文件传输，或在尝试新创建之前使用 `sbx --cloud env rm ./cloud.sbxenv.yaml` 删除它。

有关生命周期命令和批准的更多信息，请参阅[使用主机命令自动化设置](#automate-setup-with-host-commands)。

## 与代理一起工作

使用相同的环境文件附加到 Claude Code：

```console
$ sbx --cloud env run ./cloud.sbxenv.yaml
```

例如，请求代理：

```text
在 /home/agent/workspace/web-app 中工作。在 package.json 中找到测试和 lint 命令，
安装依赖项，并运行这些检查。修复任何失败并解释您的更改。在更改依赖项之前先询问。
```

再次使用 `run` 重新连接到现有沙箱。如果不存在，它会创建一个沙箱。仅在创建沙箱时传递 `--ttl` 和 `--on-timeout`：当附加到现有沙箱时，`run` 会拒绝这些标志。

如果您设置了 [`entrypoint` 或 `cmd`](/ai/sandboxes/configuration/environment-files#set-the-launch-command)，或在 `--` 后传递参数，`run` 会启动一个新会话而不是重新加入现有的代理进程。`--` 后的参数替换 `cmd` 并保留 `entrypoint`。例如：

```console
$ sbx --cloud env run ./cloud.sbxenv.yaml -- 'Explain this project'
```

这些会话不支持分离和重新连接。

对于没有启动覆盖或显式参数的运行，按 `Ctrl+\` 分离同时保持代理运行。您也可以在没有代理会话的情况下运行命令，例如检查复制的 Git 项目的工作树：

```console
$ sbx --cloud env exec ./cloud.sbxenv.yaml -- \
    git -C /home/agent/workspace/web-app diff --stat
```

对于后续的环境命令，保持相同的机器、云端点、Docker 账户和有序的环境文件路径。CLI 在本地记录云沙箱的身份，以便跨调用管理它。

## 检索您的工作并清理

代理完成后，将项目复制回单独的本地目录，以便您可以在更新原始文件之前查看它：

```console
$ sbx --cloud cp cloud-web-app:/home/agent/workspace/web-app ../web-app-result
```

使用不存在的目标。

### 改为将更改推送到 GitHub

如果您在创建环境之前配置了 GitHub 密钥，您可以通过 Git 而不是复制文件来检索更改。这适用于在沙箱内克隆的仓库或其 `.git` 目录包含仓库历史记录的复制的 Git 仓库。使用您的令牌可以推送到的 HTTPS GitHub 远程。

例如，请求代理：

```text
在 /home/agent/workspace/web-app 中，查看差异，创建一个名为 cloud-fixes 的分支，
提交此任务的更改，并将该分支推送到 origin。
```

然后，从您的本地检出，获取分支并检出以供查看：

```console
$ git fetch origin
$ git switch --track origin/cloud-fixes
```

即使沙箱被删除，提交在 GitHub 上仍然可用。

### 删除环境

保存工作后，删除环境：

```console
$ sbx --cloud env rm ./cloud.sbxenv.yaml
```

删除会要求批准并删除此环境配置的沙箱和密钥。继承的凭据（如之前配置的 Anthropic 密钥）会保留。全局绑定会保留，除非您传递 `--prune-bindings`。仅存储在沙箱中的文件会在删除时丢失。

对于无人值守的命令，使用 `--force` 与 `create`、`run` 或 `rm` 一起批准该调用的计划。当没有交互式终端可用时，使用 `run --detach`。

## 调整现有环境文件

云环境支持代理、kits、环境变量、CPU 和内存限制、支持的提供商的凭据以及主机生命周期命令。它们支持[环境文件字段](/ai/sandboxes/configuration/environment-files#file-reference)的子集。在重用本地文件之前，请使用以下检查。

### 删除本地设置

删除这些声明：

- `workspace`、`additionalWorkspaces` 和克隆选项
- `ports`、`registries` 和 `mcp.servers`
- `sandboxOptions.template`、`profile`、`pullPolicy`、`skills`、`display`、`gpu`、`usb` 和 `writableEnvFiles`

在主机命令或配置运行之前，不支持的设置会被拒绝。显式传递云文件路径以避免从 `~/.sbxenv.yaml` 加载本地设置。对于服务和集成，使用云命令[暴露端口](/ai/sandboxes/cloud/usage#expose-a-port)和[加载 MCP 服务器](/ai/sandboxes/cloud/usage#load-an-mcp-server)。

### 使用主机命令自动化设置

生命周期命令将云环境的生命周期连接到您机器上的工作。当设置或清理依赖于本地文件、工具或凭据时，它们很有用。将这些步骤包含在环境文件中可使工作流程可重复，即使它跨越您的机器和云沙箱。

使用 `initialize` 在创建之前准备文件，使用 `preRemove` 在运行 `sbx --cloud env rm` 时检索结果。当云服务删除过期的沙箱时，`preRemove` 不会运行，失败的命令不会阻止删除。在删除环境之前保存您需要保留的工作。

主机命令会出现在计划中并需要批准。有关阶段时间、工作目录和批准选项，请参阅[生命周期命令](/ai/sandboxes/configuration/environment-files#lifecycle)。

### 配置云凭据

计划显示继承的云凭据。沙箱范围的凭据覆盖账户默认值，`secrets` 中声明的凭据覆盖两者。使用 [`snapshot: true`](/ai/sandboxes/configuration/environment-files#secrets) 一次性解析主机命令或保管库引用并上传值。快照不会刷新。不支持动态密钥源和自定义凭据提供程序。凭据绑定需要云支持 kit 凭据并明确批准 kit 的注入域。

### 应用更改并恢复中断的创建

对密钥、绑定、kits 或资源限制的更改需要重新创建沙箱。更新的 `env` 值适用于后续会话。重新加入正在运行的代理会保留该进程的环境。

如果创建被中断，请在 23 小时内重试相同的命令和未更改的声明。未解决的请求会阻止删除。按照恢复消息操作并保留其日志，直到原始请求得到解决。
