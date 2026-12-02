---
title: 在沙箱中使用 Git
description: 选择 Git 检出的位置，并使用 Docker Sandboxes 管理分支、并行任务和签名提交。
---

# 在沙箱中使用 Git

这些工作区模式适用于本地沙箱。在云沙箱中，[传输文件或克隆远程仓库](/ai/sandboxes/cloud/usage#transfer-files)。要在环境之间复制沙箱文件系统，请参见[移动沙箱](/ai/sandboxes/cloud/move)。宿主机挂载和克隆模式卷不包含在该快照中。

根据你希望如何审查和运行智能体的更改来选择检出的位置：

- 使用[直接模式](#direct-mode)共享宿主机检出，以便在本地编辑器中实时查看编辑。[宿主机工作树](#host-worktree)为任务提供自己的分支和目录，同时保持编辑在宿主机上可见。
- 使用[克隆模式](#clone-mode)根据你的本地仓库为智能体提供单独的检出。获取或推送已提交的工作以将其带回。
- 使用[无挂载沙箱](#mountless-sandbox)在沙箱内克隆仓库，而不附加宿主机工作区。将分支推送到 Git 远程以共享结果。

| 检出 | 在宿主机检出中可见的更改 | 智能体可以使用 Git |
| --- | --- | --- |
| 直接挂载 | 立即 | 是 |
| 挂载的宿主机工作树 | 立即，在工作树中 | 否 |
| 克隆模式 (`--clone`) | 在检出或合并获取的分支后 | 是 |
| 无挂载沙箱 | 在从 Git 远程拉取已提交的工作后 | 是 |

随着你赋予智能体更多管理工作的责任，请考虑使用无挂载沙箱。智能体可以管理分支、创建工作树，并推送结果以供审查，而无需协调宿主机检出中的更改。你通过 Git 审查和取回已提交的工作，并通过发布的沙箱端口运行预览。

对于同时进行的任务，让智能体在沙箱内为每个任务创建单独的工作树或克隆。这在无挂载沙箱和克隆模式中都有效，并保持智能体可以使用 Git。单独的分支不会隔离共享工作目录中的编辑。一个沙箱内的工作树共享其工具和服务。当任务还需要独立的环境时，使用单独的沙箱。

## 直接模式

沙箱直接挂载你的宿主机工作树。智能体就地编辑文件，更改立即出现。你和智能体都可以使用 Git，因此请就谁管理分支和提交达成一致。从任一侧切换分支会更改双方看到的文件。

从宿主机管理 Git 操作：

1. 检出你想要工作的分支：

   ```console
   $ git checkout -b feat/my-feature
   ```

2. 启动沙箱。不需要特殊标志：

   ```console
   $ sbx run claude
   ```

3. 智能体在你的工作树中编辑文件。像往常一样审查差异、暂存和提交：

   ```console
   $ git diff
   $ git add -p
   $ git commit
   $ git push -u origin feat/my-feature
   ```

直接模式适合与智能体逐轮协作的专注的单分支工作。

## 克隆模式

在克隆模式下，`sbx` 在沙箱内创建一个单独的 Git 克隆。智能体编辑此克隆而不是你的宿主机工作树。它的更改保留在沙箱内，直到你获取分支或智能体将其推送到远程。你的宿主机仓库也可在 `/run/sandbox/source` 获得，但只有读访问权限。沙箱克隆不是链接到宿主机检出的 Git 工作树。

单个克隆模式沙箱可以容纳多个分支和工作树以进行并行任务。`--clone` 标志创建克隆，但它不会将一个任务与另一个任务分开。要保持并行任务隔离，请指示你的智能体工具为每个任务创建单独的工作树或克隆。

> [!NOTE]
> `--clone` 是创建时标志，无法在现有沙箱上更改。要将沙箱从克隆模式更改为直接模式，请删除并重新创建它。要对同一个仓库同时运行两种模式，请创建具有不同名称的单独沙箱。

### 沙箱远程行为

默认情况下，沙箱内克隆从你的宿主机仓库接收 Git 远程，例如 `origin` 和 `upstream`。本地路径远程（例如 `file://` URL 和文件系统路径）不会被复制，因为它们无法从沙箱内访问。

要改为通过 `origin` 获取已提交的宿主机更改，请启用 [`clone.originFromSource`](/ai/sandboxes/configuration/settings#cloneoriginfromsource)。这会将 `origin` 指向 `/run/sandbox/source` 的只读宿主机仓库。其他传播的远程保持不变。

你的宿主机仓库获得一个 `sandbox-<name>` 远程，用于从沙箱获取提交。默认情况下，从此远程获取会通过守护进程套接字传输提交，其访问权限仅限于你的宿主机用户。

- `sbx stop` 使远程不可用。获取会失败，直到你再次启动沙箱；获取不会自动启动它。
- 启动沙箱会刷新宿主机仓库中的远程配置，因此你可以继续使用相同的获取命令。
- `sbx rm` 删除沙箱及其在宿主机仓库中的 `sandbox-<name>` 远程条目。

对于忽略远程的 `uploadpack` 设置的 Git 客户端，使用 `sbx settings set clone.legacyTcpRemote true` 来使用 TCP 传输。该设置在下次沙箱启动时生效。此兼容模式通过未经身份验证的 localhost Git 端口公开仓库及其历史记录，宿主机上的其他本地账户可以访问它。

使用默认传输的克隆模式沙箱拒绝通过 `sbx ports --publish` 或 `sbx create -p` 发布沙箱 TCP 端口 9418。该端口保留给兼容模式的 Git 守护进程。

### 单个任务

1. 启动克隆模式沙箱：

   ```console
   $ sbx run --clone claude .
   ```

2. 要求智能体在开始编辑之前创建分支：

   > 创建一个分支 `feat/my-feature` 并进行更改。

3. 完成后获取智能体的分支：

   ```console
   $ git fetch sandbox-<name>
   $ git log sandbox-<name>/feat/my-feature
   $ git diff main..sandbox-<name>/feat/my-feature
   ```

4. 将分支拉取到宿主机并推送，或要求智能体直接推送：

   ```console
   # 拉取到宿主机，然后推送
   $ git checkout -b feat/my-feature sandbox-<name>/feat/my-feature
   $ git push -u origin feat/my-feature
   $ gh pr create

   # 或要求智能体
   # "将 feat/my-feature 推送到 origin 并打开 PR。"
   ```

### 并行任务

1. 启动克隆模式沙箱并打开[智能体视图](/ai/sandboxes/agents/claude-code#agents-view)：

   ```console
   $ sbx run --clone claude .
   ```

2. 将每个独立任务分派到单独的后台会话。你的智能体工具控制它如何分离其工作目录。要为每个任务要求单独的工作树，请添加项目指令，例如：

   ```markdown
   对于每个同时进行的任务，创建一个单独的 Git 工作树及其自己的分支，
   并在该工作树中进行该任务的所有更改。
   ```

3. 智能体完成后获取所有分支：

   ```console
   $ git fetch sandbox-<name>
   $ git log sandbox-<name>/feat/task-a
   $ git log sandbox-<name>/feat/task-b
   ```

4. 检出你想要保留的分支并像往常一样打开 PR。

## 宿主机工作树

你可以在宿主机上创建一个 Git 工作树并将沙箱指向它。智能体直接在工作树中编辑文件——但因为沙箱只挂载工作树目录（而不是父仓库），它无法解析 `.git` 指针文件并且没有 Git 访问权限。智能体可以读取和写入文件，但不能提交、创建分支或检查状态。

当你希望编辑在单独的宿主机目录中可见并希望自己处理 Git 操作时，使用此方法。要在每个工作目录中为智能体提供 Git 访问权限，请在无挂载或克隆模式沙箱内使用工作树。

1. 在宿主机上创建工作树：

   ```console
   $ git worktree add -b feat/my-feature ../my-feature-work
   ```

2. 使用工作树作为工作区启动沙箱：

   ```console
   $ sbx run claude ../my-feature-work
   ```

3. 智能体编辑文件。完成后，从宿主机提交并推送：

   ```console
   $ cd ../my-feature-work
   $ git diff
   $ git add -p && git commit
   $ git push -u origin feat/my-feature
   $ gh pr create
   ```

## 无挂载沙箱

无挂载沙箱没有附加宿主机工作区。在其中克隆仓库以将检出、依赖项和开发工具保留在沙箱中。文件在停止和重启之间持久保存，但删除沙箱会删除它们。

你可以为每个项目保留一个沙箱，并在任务之间重用它。智能体可以准备其工具并根据需要创建工作树，因此启动另一个任务不需要另一个宿主机检出或沙箱。

1. 创建一个没有工作区路径的命名沙箱，然后附加：

   ```console
   $ sbx create --name my-project claude
   $ sbx run --name my-project
   ```

   从 `sbx create` 中省略路径会创建无挂载沙箱。从 `sbx run claude` 中省略它会改为挂载你当前的宿主机目录。参见[选择工作区](/ai/sandboxes/usage#choose-a-workspace)。

2. 要求智能体在沙箱内克隆你的仓库，并在编辑之前创建分支。对于同时进行的任务，要求它为每个任务创建单独的工作树。

3. 在沙箱内审查和提交更改，然后将分支推送到你的 Git 远程。你可以在宿主机检出中获取该分支或在拉取请求中审查它。在删除沙箱之前推送你想要保留的任何工作。

你还可以使用 `sbxenv.yaml` 环境文件创建无挂载沙箱。省略 `workspace` 和任何 `additionalWorkspaces` 挂载，然后运行 `sbx env run`。有关配置选项，请参见[沙箱环境文件](/ai/sandboxes/configuration/environment-files#workspace)。

要从宿主机浏览器运行应用程序并打开预览，请参见[本地开发和测试](/ai/sandboxes/workflows/development#accessing-services-in-the-sandbox)。要在一个沙箱中使用多个宿主机仓库，请参见[多个工作区](/ai/sandboxes/usage#multiple-workspaces)。

## Git 忽略规则

本地沙箱内的 Git 为创建沙箱时存在的路径保留宿主机特定的忽略决策。这适用于主工作区位于 Git 仓库根目录时。

沙箱接收被忽略路径的快照，而不是宿主机特定的模式。这些模式不适用于稍后创建的文件，但被忽略的目录仍然涵盖在其中添加的文件。其他仓库和仓库根目录下的主工作区不会接收此快照。仓库 `.gitignore` 文件继续像往常一样工作。

Git 忽略规则不会限制智能体对工作区中文件的访问。

## 提交签名

SSH 代理转发默认启用。当设置了 `SSH_AUTH_SOCK` 时，沙箱会将你的宿主机 SSH 代理转发到沙箱中，因此智能体可以使用你的 SSH 密钥签名提交，而私钥永远不会离开你的宿主机。如果你关闭了转发或使用固定的 SSH 代理套接字，请参见 [SSH 代理配置](/ai/sandboxes/configuration/credentials#ssh-agent)。

1. 确保签名密钥已加载到宿主机 SSH 代理中：

   ```console
   $ ssh-add ~/.ssh/id_ed25519
   $ ssh-add -L  # 确认密钥出现
   ```

2. 在沙箱内，配置 Git 使用 SSH 签名。直接使用转发的密钥而不是文件路径，因为宿主机路径在沙箱内不存在：

   ```console
   $ git config --global gpg.format ssh
   $ git config --global user.signingkey "key::$(ssh-add -L | head -n 1)"
   ```

3. 像往常一样签名提交：

   ```console
   $ git commit -S -m "feat: my change"
   ```

要将此配置自动应用于内置智能体，请将其打包为混入。参见[构建工具混入](/ai/sandboxes/customize/author/tool-mixins)和[添加混入](/ai/sandboxes/customize/use-kits#add-mixins)。

有关故障排除，请参见[沙箱提交未签名](/ai/sandboxes/troubleshooting#sandbox-commits-arent-signed)。
