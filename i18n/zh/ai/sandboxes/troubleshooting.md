---
title: 故障排除
description: 解决使用 Docker 沙盒时的常见问题。
---

# 故障排除

以下诊断和恢复步骤适用于本地沙盒。使用 [`sbx --cloud diagnose`](/ai/sandboxes/cloud/usage#diagnose-cloud-access) 检查云连接性和账户访问。有关云文件、过期和网络访问，请参阅[云沙盒](/ai/sandboxes/cloud/)。本地守护进程重启和 `sbx reset` 不会修复云沙盒状态。

## 运行诊断

在深入研究特定问题之前，运行 [`sbx diagnose`](/reference/cli/sbx/diagnose) 检查安装的常见问题，如缺少 CLI 二进制文件、守护进程可达性问题、CLI/守护进程版本不匹配、缺少存储目录或身份验证损坏。

```console
$ sbx diagnose
```

该命令打印通过、警告或失败的检查摘要，以及建议的修复。使用 `--json` 或 `--format yaml` 获取机器可读输出，或使用 `--format github-issue` 生成适合粘贴到 GitHub issue 的 Markdown 片段。

## 检查沙盒磁盘使用情况

如果磁盘空间不足，请检查本地沙盒镜像、容器和托管卷使用了多少存储空间：

```console
$ sbx df
```

摘要显示每种资源类型的大小和估计可回收空间。要识别占用空间的单个镜像、容器或卷，运行：

```console
$ sbx df --verbose
```

镜像总计只计算一次共享层，并包括您移除镜像标签后由容器保留的镜像数据。主机绑定挂载、日志和缓存不包括在内，因此报告不会计算主机上使用的所有磁盘空间。显示为 `unknown` 的测量无法确定。

要回收空间，选择要移除的未使用资源：

- 对于停止的沙盒，使用 `sbx prune --dry-run` [预览清理](/ai/sandboxes/usage#start-stop-and-remove)。
- 对于未使用的本地镜像，使用 `sbx template prune --dry-run` 预览，然后运行 `sbx template prune` 移除它们。正在运行或已停止的沙盒使用的镜像受到保护。

镜像清理默认选择仅摘要和无标签的镜像。添加 `--all` 以包括未使用的标记镜像，包括保存的模板。有关年龄过滤器和其他选项，请参阅 [`sbx template prune` 参考](/reference/cli/sbx/template/prune)。

可回收估计涵盖每种类型的未使用资源。共享存储和仍在使用的资源可能会减少或延迟恢复的空间。

## 镜像拉取在 eCryptfs 上失败

在 Linux 上，当沙盒状态目录位于 eCryptfs 上时，镜像拉取可能因 I/O 错误而失败。

如果 [`sbx diagnose`](#run-diagnostics) 报告 `state directory is on eCryptfs`，请对沙盒状态使用 eCryptfs 以外的文件系统。

## 由于不支持的内存页面大小导致构建失败

如果构建工具因需要 4 KB 内存页面而失败，请使用 `--page-size 4k` 创建本地沙盒。某些工具与 arm64 主机默认使用的较大页面不兼容。如果没有显式的页面大小，当安装了相应的内核时，访客匹配主机的页面大小，否则回退到 `4k`。

在受影响的沙盒内检查以字节为单位的页面大小：

```console
$ sbx exec <SANDBOX_NAME> getconf PAGESIZE
```

如果工具需要 4 KB 页面而沙盒报告更大的值，请创建另一个具有 4 KB 页面的沙盒并在那里重试构建：

```console
$ sbx create --name <NEW_SANDBOX_NAME> --page-size 4k claude .
```

创建沙盒时也可以将 `--page-size 4k` 传递给 `sbx run`。页面大小在重启后持续存在。重新连接到现有沙盒时传递该标志不会更改其页面大小。

## 沙盒无响应

如果 `sbx ls` 显示 `running (not responding)`，Docker 沙盒检测到沙盒没有响应命令。停止并启动该沙盒，然后重试您的命令：

```console
$ sbx stop <SANDBOX_NAME>
$ sbx start <SANDBOX_NAME>
```

停止和启动沙盒时，沙盒中保存的文件会保留。

## 查看守护进程日志

要调查本地守护进程错误，显示守护进程日志的最后 100 行：

```console
$ sbx daemon logs
```

使用 `--tail` 更改显示的最近行数：

```console
$ sbx daemon logs --tail 200
```

要在重现问题时持续打印日志行，使用 `--follow`：

```console
$ sbx daemon logs --follow
```

按 Ctrl+C 停止跟踪。

## 重启沙盒守护进程

如果沙盒命令挂起、无法连接到守护进程或持续返回守护进程错误，请在重置沙盒状态之前重启沙盒守护进程：

```console
$ sbx daemon restart
```

然后重试失败的命令。重启守护进程不会删除沙盒数据。如果问题持续存在或状态损坏，请使用 [`sbx reset`](/reference/cli/sbx/reset)。

## 重置沙盒

如果遇到持续问题或状态损坏，运行 [`sbx reset`](/reference/cli/sbx/reset) 停止所有虚拟机并删除所有沙盒数据。之后创建新的沙盒。

## 沙盒不包含我的项目文件

从 `sbx` 0.42.0 版本开始，`sbx create` 的工作空间路径是可选的。当您省略它时，该命令创建一个无挂载沙盒。例如，这些命令创建并附加到一个不挂载主机项目文件的沙盒：

```console
$ sbx create --name <sandbox-name> <agent>
$ sbx run --name <sandbox-name>
```

相比之下，当您不传递工作空间路径时，`sbx run` 挂载当前目录：

```console
$ sbx run <agent>
```

沙盒的工作空间配置在创建沙盒时固定。要重用现有无挂载沙盒的名称，首先[复制出您要保留的任何文件](/ai/sandboxes/usage#copy-files-between-host-and-sandbox)，然后使用工作空间路径删除并重新创建它：

```console
$ sbx stop <sandbox-name>
$ sbx rm <sandbox-name>
$ sbx run --name <sandbox-name> <agent>
```

有关无挂载、直接和克隆模式行为，请参阅[选择工作空间](/ai/sandboxes/usage#choose-a-workspace)。

## 沙盒报告挂载状态错误

如果沙盒报告 `saved mount metadata does not match the container`，请删除并重新创建受影响的沙盒。在删除之前，如果沙盒仍然可访问，请[复制出您要保留的任何文件](/ai/sandboxes/usage#copy-files-between-host-and-sandbox)。删除沙盒会删除其沙盒数据。

如果错误显示 `a recorded mount source now resolves to a different path`，请恢复原始主机源路径，或删除并重新创建沙盒。如果您将源目录或其父目录之一替换为指向不同位置的符号链接，可能会发生这种情况。

将主机符号链接更改为指向其他地方不会移动现有的静态挂载。沙盒保留原始源，重用沙盒时的文件系统策略检查包括该源。

## 驱动器断开连接后沙盒无法重启

如果其他工作空间在 Windows 上使用映射的 SMB 驱动器，请在重启沙盒之前恢复原始驱动器映射。保存的映射路径必须保持可用以进行文件系统策略检查，即使网络共享仍然可达。重新映射驱动器不会更改保存的工作空间源。

要使用不同的映射路径，请使用更新的工作空间路径删除并重新创建沙盒。在删除沙盒之前，如果沙盒仍然可访问，请[复制出您要保留的任何文件](/ai/sandboxes/usage#copy-files-between-host-and-sandbox)。删除沙盒会删除其沙盒数据。

## Kiro、Copilot 或 Droid 简写失败

在 Docker 沙盒 v0.42 中，`sbx run kiro`、`sbx run copilot` 和 `sbx run droid` 失败，因为这些代理从内置代理移动到公共工具包，它们的简写名称在此版本中未解析。

[升级 Docker 沙盒](/ai/sandboxes/install) 到 v0.43.0 或更高版本以再次按名称启动这些代理。如果您需要保持在 v0.42，请为您的代理使用完整的工具包引用：

```console
$ sbx run docker.io/sbx/kiro-kit:latest
$ sbx run docker.io/sbx/copilot-kit:latest
$ sbx run docker.io/sbx/droid-kit:latest
```

## 网络访问和策略

有关由网络规则、批准或组织治理引起的问题，如被阻止的请求、非活动的允许规则或缺失的审计记录，请参阅[治理故障排除](/ai/governance/troubleshooting)。

## 工具包安装失败：源不在允许列表中

如果加载工具包失败并显示消息说其源不在您的允许列表中：

```console
$ sbx run claude --kit "git+https://github.com/docker/sbx-kits-contrib.git#dir=vale"
```

`sbx` 将工具包安装限制为源的允许列表，默认仅为 Docker Hub（`docker.io/`）。将工具包的发布者添加到 [`kit.allowedSources`](/ai/sandboxes/configuration/settings#kitallowedsources) 设置，保留您要保留的条目：

```console
$ sbx settings set kit.allowedSources '["docker.io/","github.com/docker/"]'
```

然后再次运行命令。有关详细信息，包括如何允许本地工具包或任何远程源，请参阅[限制工具包源](/ai/sandboxes/customize/use-kits#restrict-kit-sources)。

## 工具包安装或启动命令失败

如果 `sbx create` 或 `sbx run` 在工具包的安装命令上显示 ✗，或警告启动命令失败，完整输出在沙盒内。使用 `sbx exec` 读取它：

```console
$ sbx exec <sandbox-name> cat /var/log/sbx-kits/<kit>/install-<n>.log
$ sbx exec <sandbox-name> cat /var/log/sbx-kit-startup.log
```

`<n>` 是安装命令在工具包 `install` 列表中的位置，从 0 开始。要在创建沙盒时流式传输每个安装命令的输出和启动日志，运行 `sbx -D create` 或 `sbx -D run`。有关如何读取输出和修复常见原因，请参阅[调试工具包](/ai/sandboxes/customize/author/debug)。

## SSH 和其他非 HTTP 连接失败

非 HTTP TCP 连接（如 SSH）可以通过为目的地添加策略规则来允许。主机名规则适用于这些连接，因为当协议不包含主机名时，沙盒从其 DNS 解析器恢复主机名：

```console
$ sbx policy allow network "myhost:22"
```

如果目的地通过 IP 地址到达而没有 DNS 查找，则无法恢复主机名。在这种情况下使用基于地址的规则：

```console
$ sbx policy allow network "10.1.2.3:22"
```

UDP 需要[实验性 UDP 出口](/ai/governance/local/network-rules#allow-outbound-udp)和 UDP 允许规则。ICMP 被阻止，无法通过策略规则解除阻止。

对于通过 SSH 的 Git 操作，您可以为 Git 服务器的主机名或 IP 地址添加允许规则，或改用 HTTPS URL：

```console
$ git clone https://github.com/owner/repo.git
```

## 无法访问主机上运行的服务

如果从沙盒内向 `127.0.0.1` 或本地网络 IP 的请求返回"连接被拒绝"，则该地址从沙盒虚拟机内无法访问。请参阅[从沙盒访问主机服务](/ai/sandboxes/workflows/development#accessing-host-services-from-a-sandbox)。

## Docker 身份验证失败

如果您看到类似 `You are not authenticated to Docker` 的消息，您的登录会话已过期。在交互式终端中，CLI 会提示您再次登录。在脚本或 CI 等非交互式环境中，运行 `sbx login` 重新进行身份验证。

## 代理身份验证失败

如果代理无法访问其模型提供商或您看到 API 密钥错误，密钥可能无效、过期或未配置。验证它是否在 shell 配置文件中设置，并且您已 source 它或打开了新终端。

对于使用[凭证代理](/ai/sandboxes/configuration/credentials)的代理，确保您没有在沙盒内将 API 密钥设置为无效值——代理在出站请求时自动注入凭证。

如果凭证配置正确但 API 调用仍然失败，请检查 `sbx policy log` 并查看 **PROXY** 列。通过 `transparent` 代理路由的请求不会获得凭证注入。当沙盒内的客户端（如 Docker 容器中的进程）未配置为使用转发代理时，可能会发生这种情况。有关详细信息，请参阅[查看网络活动](/ai/governance/local/test-monitor#view-network-activity)。

## MCP 服务器流停滞

如果远程 MCP 服务器的 HTTP/2 处理使长期连接流停滞，请使用 `--disable-http2` 注册它以使用 HTTP/1.1：

```console
$ sbx mcp add acme --url https://mcp.acme.com/mcp --disable-http2
```

将示例 URL 替换为您的 MCP 端点。该设置适用于此服务器的后续连接。该标志需要 `--url`，不能与 `--command` 或 `--local` 一起使用。有关注册选项，请参阅[注册 MCP 服务器](/ai/sandboxes/mcp-gateway#register-an-mcp-server)。

## API 调用因证书错误失败

如果您的组织使用检查 HTTPS 流量的代理，代理请求可能因证书错误而失败，如 `SSL certificate problem: self-signed certificate in certificate chain`。在沙盒内安装您组织的内部根 CA，以便代理及其 SDK 信任代理签名的证书。证书错误可能在凭证代理可以注入凭证之前停止请求。

对于使用内置代理的可重复设置，创建一个在创建沙盒时安装 CA 的[混入工具包](/ai/sandboxes/customize/author/patterns#run-setup-after-combining-kits)。将示例描述符保存为 `internal-ca/internal-ca.yaml` 并将您的证书放在旁边。

使用带有 `.crt` 扩展名的 PEM 编码证书。如果流量可能由多个内部代理签名，请在运行 `update-ca-certificates` 之前安装每个代理的根 CA。

使用工具包创建沙盒：

```console
$ sbx run claude --kit ./internal-ca/
```

要更新现有沙盒，将证书复制到沙盒中并更新信任存储：

```console
$ sbx cp ./internal-ca.crt <sandbox-name>:/tmp/internal-ca.crt
$ sbx exec <sandbox-name> -- sudo install -m 0644 /tmp/internal-ca.crt /usr/local/share/ca-certificates/internal-ca.crt
$ sbx exec <sandbox-name> -- sudo update-ca-certificates
```

> [!IMPORTANT]
> 使用 `update-ca-certificates` 将 CA 安装到系统信任存储中，如上所示。不要覆盖沙盒的 TLS 信任变量（如 `SSL_CERT_FILE`）以仅指向您的内部 CA。这样做会替换系统包并破坏凭证代理依赖的信任，因此 `forward` 出口路径上的请求会失败。

如果安装 CA 后 API 调用仍然失败，运行 `sbx policy log` 并检查 **PROXY** 列中的出口路径：

- `forward`：凭证代理终止 TLS 并呈现自己的证书，沙盒已经信任该证书。此路径上的请求不需要内部 CA，覆盖沙盒的信任变量会破坏它们，如上所述。
- `forward-bypass` 和 `transparent`：代理在不终止 TLS 的情况下将数据包转发到上游代理，因此沙盒直接看到您组织的证书。这些路径是安装内部 CA 适用的地方。它们之间的唯一区别是客户端是否知道它正在与代理通信。

### Docker 构建期间的证书错误

由沙盒的 Docker Engine 启动的容器有自己的信任存储。它们不会继承沙盒安装的证书。如果 Dockerfile 中的 HTTPS 下载因 `self signed certificate in certificate chain` 而失败，请在下载之前在构建镜像中安装代理 CA。

从沙盒内的 shell，将其代理 CA 写入构建上下文：

```console
$ printf '%s' "$PROXY_CA_CERT_B64" | base64 -d > sbx-proxy-ca.crt
```

对于安装了 `ca-certificates` 的基于 Debian 的镜像，在进行 HTTPS 请求的命令之前复制证书并更新信任存储：

```dockerfile
FROM python:3.13-slim
COPY sbx-proxy-ca.crt /usr/local/share/ca-certificates/sbx-proxy-ca.crt
RUN update-ca-certificates
```

在沙盒内构建，将其代理设置传递给构建：

```console
$ docker build --build-arg HTTP_PROXY --build-arg HTTPS_PROXY --build-arg NO_PROXY -t my-app .
```

如果您的组织也检查 TLS，请在 `update-ca-certificates` 之前在构建镜像中安装其根 CA 作为单独的 `.crt` 文件。保持系统 CA 包完整，以便镜像同时信任代理和公共证书颁发机构。早期的[证书故障排除](#api-calls-fail-with-a-certificate-error)解释了哪些代理路径需要每个 CA。

将生成的代理证书保持在版本控制之外。如果沙盒代理 CA 更改，请重新生成它并重建镜像。

## 沙盒磁盘空间不足

沙盒根（`/`）文件系统默认为 20 GB。要增加它，在创建沙盒之前设置 `DOCKER_SANDBOXES_ROOT_SIZE`：

```console
$ DOCKER_SANDBOXES_ROOT_SIZE=40g sbx run claude
```

`DOCKER_SANDBOXES_ROOT_SIZE` 控制根文件系统大小。位于 `/var/lib/docker` 的 Docker 数据磁盘是独立的，默认为 10 GB。要更改沙盒的 Docker 数据磁盘大小，在创建时设置 `DOCKER_SANDBOXES_DOCKER_SIZE`：

```console
$ DOCKER_SANDBOXES_DOCKER_SIZE=20g sbx run claude
```

Docker 数据磁盘必须至少为 512 MiB。环境变量不会调整现有卷的大小。

对于[克隆模式沙盒](/ai/sandboxes/usage#clone-mode)，在创建沙盒之前设置 `DOCKER_SANDBOXES_CLONED_WORKSPACE_SIZE` 以配置克隆的工作空间卷容量。该变量接受人类可读的大小字符串，如 `100g`：

```console
$ DOCKER_SANDBOXES_CLONED_WORKSPACE_SIZE=100g sbx run --clone claude .
```

## 大型仓库中文件系统操作缓慢

当您传递工作空间路径并使用直接模式时，`git status`、`git log` 或目录扫描等文件系统操作可能明显变慢。Virtiofs 缓存加速这些工作负载。克隆模式沙盒始终启用它，因此此调优仅适用于直接模式。

Virtiofs 缓存在所有操作系统上默认启用。如果您遇到 Git 索引损坏或意外的文件内容，请使用终止开关禁用缓存并重新创建沙盒：

```console
$ DOCKER_SANDBOXES_ENABLE_VIRTIOFS_CACHE=0 sbx run <agent>
```

## 克隆模式在 WSL 上报告"不在 Git 仓库中"

在 Windows 上，对 WSL 文件系统上的仓库（`\\wsl.localhost\...` 路径）运行 [`sbx run --clone`](/ai/sandboxes/usage#clone-mode) 可能会失败，即使该目录是有效的 Git 仓库：

```console
> sbx run --clone claude \\wsl.localhost\Ubuntu\home\you\repo
error: --clone requires a Git repository, but \\wsl.localhost\Ubuntu\home\you\repo is not in a Git repository
```

原因是 Git 的可疑所有权检查。当 Windows 上的 Git 访问跨 WSL 边界由不同用户拥有的仓库时，它拒绝对其操作，因此底层仓库检测失败：

```console
> git -C \\wsl.localhost\Ubuntu\home\you\repo rev-parse --show-toplevel
fatal: detected dubious ownership in repository at '//wsl.localhost/Ubuntu/home/you/repo'
```

将仓库添加到 Git 的 `safe.directory` 列表以允许访问，然后再次运行命令：

```console
> git config --global --add safe.directory '%(prefix)///wsl.localhost/Ubuntu/home/you/repo'
> sbx run --clone claude \\wsl.localhost\Ubuntu\home\you\repo
```

## SSH 代理套接字缺失

如果沙盒内设置了 `SSH_AUTH_SOCK` 但 `ssh-add -L` 报告 `No such file or directory`，请检查您的自定义模板是否包含 `socat`。Docker 沙盒使用它来创建将请求转发到主机 SSH 代理的套接字。仅安装 OpenSSH 客户端工具是不够的。

对于基于 Ubuntu 的自定义模板，在 Dockerfile 中以 root 身份安装的软件包中添加 `socat`，然后重建模板并从中创建沙盒。Docker 提供的沙盒模板已包含 `socat`。

如果套接字存在但转发仍然失败，请检查 [SSH 代理设置](/ai/sandboxes/configuration/credentials#ssh-agent)。

## 沙盒提交未签名

Docker 沙盒可以使用来自主机代理的 SSH 密钥签名 Git 提交。有关设置步骤，请参阅[提交签名](/ai/sandboxes/workflows/git#commit-signing)。

默认启用转发。检查 [`ssh.agentForwardingEnabled`](/ai/sandboxes/configuration/settings#sshagentforwardingenabled) 和 [`ssh.agentSocketPath`](/ai/sandboxes/configuration/settings#sshagentsocketpath) 以确认转发已启用并检查套接字选择：

```console
$ sbx settings get ssh.agentForwardingEnabled
$ sbx settings get ssh.agentSocketPath
```

如果您使用每个客户端当前的 `SSH_AUTH_SOCK`，请从指向预期代理的 shell 重新连接。如果 `ssh.agentSocketPath` 返回路径，请确认它指向活动的主机代理。更改转发或套接字选择后，运行 `sbx daemon restart`。

如果 `ssh-add -L` 打印 `The agent has no identities.`，沙盒可以到达转发的代理，但主机代理没有加载的密钥。将签名密钥加载到主机 SSH 代理中：

```console
$ ssh-add ~/.ssh/id_ed25519
```

如果提交签名在主机上有效但在沙盒中失败，请检查 Git 是否配置为使用主机文件路径（如 `/Users/me/.ssh/id_ed25519.pub`）进行签名。沙盒使用转发的 SSH 代理，而不是主机密钥文件路径。改用内联公钥形式：

```console
$ git config --global gpg.format ssh
$ git config --global user.signingkey "key::$(ssh-add -L | head -n 1)"
```

如果 Git 报告缺少 `ssh-keygen`，请使用包含 OpenSSH 客户端工具的沙盒模板。

如果 `git log --show-signature` 报告需要配置 `gpg.ssh.allowedSignersFile`，Git 无法在本地验证 SSH 签名。创建签名提交不需要此验证配置。GitHub 使用您 GitHub 账户中配置的 SSH 签名密钥来验证提交。

GPG 和 S/MIME 签名密钥在沙盒内不可用。如果您的仓库或组织需要 GPG 或 S/MIME 签名，或者未配置 SSH 签名，请使用以下解决方法之一：

- 在沙盒外提交。让代理在不提交的情况下进行更改，然后从主机终端提交和签名。

- 事后签名。让代理在沙盒内提交，然后在主机上重新签名提交：

  ```console
  $ git rebase --exec 'git commit --amend --no-edit -S' origin/main
  ```

  这会重放分支上的每个提交并使用本地签名密钥重新签名。

## 降级后守护进程无法启动

如果您将 `sbx` 降级到比上次管理本地状态的版本更旧的版本，守护进程可能因数据库版本不匹配而无法启动：

```text
error: failed to start backend in-process: start backend: creating containerd
server: ... database is at major version 6, but this binary only supports up
to major version 1
```

较新版本的 `sbx` 将本地数据库升级到较旧二进制文件不理解的模式。要恢复，重置所有沙盒状态：

```console
$ sbx reset --preserve-secrets
```

这会停止所有虚拟机并删除所有沙盒数据。之后您需要创建新的沙盒。`--preserve-secrets` 标志保留您设置的任何密钥，这样您就不必重新配置它们。

## 删除所有状态

作为最后手段，如果 `sbx reset` 无法解决您的问题，您可以完全删除 `sbx` 状态目录。这会删除所有沙盒数据、配置和缓存的镜像。首先使用 `sbx reset` 停止所有正在运行的沙盒。

对于 macOS 或 Linux 上的 root 清理，请将这些命令中的 `~` 替换为 root 注册的主目录。使用 `sudo` 不会更改 shell 展开 `~` 的方式。有关 `sbx` 忽略的环境覆盖，请参阅[以 root 身份运行时的存储路径](/ai/sandboxes/faq#which-storage-paths-are-used-when-running-as-root)。

<Tabs :tabs="[{label:'macOS',value:'macOS'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]">

<TabItem value="macOS">

```console
$ rm -rf ~/Library/Application\ Support/com.docker.sandboxes/
```

</TabItem>

<TabItem value="Windows">

```powershell
> Remove-Item -Recurse -Force "$env:LOCALAPPDATA\DockerSandboxes"
```

</TabItem>

<TabItem value="Linux">

Linux 上的沙盒状态遵循 XDG 基目录规范，分布在三个目录中：

```console
$ rm -rf ~/.local/state/sandboxes/
$ rm -rf ~/.cache/sandboxes/
$ rm -rf ~/.config/sandboxes/
```

如果您以普通用户身份运行 `sbx` 并设置了自定义的 `XDG_STATE_HOME`、`XDG_CACHE_HOME` 或 `XDG_CONFIG_HOME` 环境变量，请将 `~/.local/state`、`~/.cache` 和 `~/.config` 替换为相应的值。

</TabItem>

</Tabs>

## 启用自动诊断上传

要在某些守护进程错误后选择自动诊断上传，请将 [`diagnostics.autoUpload`](/ai/sandboxes/configuration/settings#diagnosticsautoupload) 设置为 `yes`：

```console
$ sbx settings set diagnostics.autoUpload yes
```

自动包包含基本系统信息以及客户端、守护进程、崩溃和 MCP 日志。Docker 沙盒编辑识别的身份值和凭证模式，但收集的日志仍可能包含用户内容。失败的上传保留在本地队列中以供稍后重试。

## 报告问题

如果您已用尽上述步骤而问题仍然存在，请在 [github.com/docker/sbx-releases/issues](https://github.com/docker/sbx-releases/issues) 提交 GitHub issue。

为帮助 Docker 调查，生成诊断包并在报告问题时分享：

```console
$ sbx diagnose --upload
```

包含守护进程日志、诊断检查结果和基本系统信息。确认 `--upload` 后，包会上传到 Docker 支持，命令会打印诊断 ID。在您的 issue 中包含此 ID，以便团队可以将其与上传的包关联。

没有终端输入时，`sbx diagnose --upload` 在本地保存包并跳过上传。检查诊断 ID 以确认上传成功。
