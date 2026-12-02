---
title: 调试套件
description: 阅读设置进度输出，在沙箱内查找安装和启动日志，并修复安装或启动命令失败的套件。
---

# 调试套件

> **可用性：** 早期访问

当套件的安装或启动命令失败时，`sbx` 会显示哪个命令失败、在哪个套件中以及完整输出在哪里。本页展示如何阅读该输出，在沙箱内查找日志，并修复常见原因。

## 阅读进度输出

在 `sbx create` 和 `sbx run` 期间，配置代理阶段为每个套件操作打印一行：安装命令、初始化文件、文件复制、环境变量和它注册的启动命令。完成的行显示 ✓ 和经过的时间，或 ✗ 和退出代码。

每个命令行在套件设置时显示命令的 `description`。否则显示命令的前 60 个字符。它还显示拥有命令的套件（`kit=<name>`）和运行它的用户（`user=<uid>`）。

在每个安装和启动命令上设置 `description`，以便行说明命令的用途。保持简短：行最多显示 60 个字符。

```yaml [my-kit/my-kit.yaml]
capabilities:
  - type: com.docker.sandbox/lifecycle@1
    config:
      install:
        - command: apt-get update && apt-get install -y ripgrep
          user: "0"
          description: Install ripgrep
      startup:
        - command: rg --version > /tmp/rg-version
          description: Record the ripgrep version
```

此套件的行如下所示：

```text
AGENT
    running 1 install command
      ✓ Install ripgrep (kit=my-kit, user=0, 12.4s)
      view install logs: ls /var/log/sbx-kits
    registering 1 startup command, run on every container start
      ○ Record the ripgrep version (kit=my-kit, user=agent)
      view startup log: cat /var/log/sbx-kit-startup.log
```

## 阅读失败的安装命令

失败的安装命令在行下打印其输出的最后 40 行，然后是针对套件基础镜像运行相同命令的 `docker run` 行：

```text
  ✗ Install ripgrep (kit=my-kit, user=0, exit 100)
    ── captured output ──
    E: Failed to fetch http://deb.debian.org/debian/dists/bookworm/InRelease  403  Forbidden
    E: Unable to locate package ripgrep
    ──────────────────────
  hint: reproduce locally with:
    docker run --rm -u 0 <base-image> sh -c 'apt-get update && apt-get install -y ripgrep'
```

复制 `docker run` 行以迭代命令，而无需每次重新创建沙箱。更改命令，再次运行它，并将工作版本复制回套件。重现在普通 Docker 中运行，在沙箱之外，因此沙箱的网络策略不适用。如果命令在那里工作但在沙箱中失败，请首先检查套件的网络规则。

## 在沙箱内查找日志

进度输出仅显示失败命令的结尾。沙箱保留完整记录：

| 日志 | 内容 |
| --- | --- |
| `/var/log/sbx-kits/<kit>/install-<n>.log` | 一个安装命令的完整输出。`<n>` 是命令在该套件 `install` 列表中的位置，从 0 开始。 |
| `/var/log/sbx-kit-startup.log` | 每次容器启动的每个启动命令的输出。 |

使用 `sbx exec` 读取任一日志：

```console
$ sbx exec my-sandbox cat /var/log/sbx-kits/my-kit/install-0.log
$ sbx exec my-sandbox cat /var/log/sbx-kit-startup.log
```

启动命令在每次容器启动时运行。每个命令向启动日志写入这些行：

```text
> <script>
# <kit>: <description or command>
<the command's output>
ok <script>
```

失败的命令以 `fail <script> exit=<code>` 而不是 `ok` 结尾。它还会停止其后的启动命令，启动沙箱的命令（`sbx create`、`sbx run`、`sbx stop` 后的 `sbx exec` 或 `sbx kit add`）打印指向启动日志及其最后几行的警告。沙箱保持可用。

创建阶段之后，代理接管终端。沙箱中的日志是您可以回来查看的记录。

## 使用 -D 显示所有内容

将全局调试标志传递给 `sbx create` 或 `sbx run`：

```console
$ sbx -D create --name my-sandbox shell --kit ./my-kit
```

使用 `-D`，每个成功的安装命令也会在其行下流式传输其完整输出，`sbx` 在沙箱启动后打印启动日志。

### `sbx` 编辑的内容

套件命令打印的所有内容都通过一个过滤器到达您的终端。它删除终端转义序列并将已知凭据形状（如 GitHub、GitLab、OpenAI、Anthropic 和 AWS 令牌、JSON Web 令牌、私钥和 `Authorization` 头）替换为像 `<GITHUB_TOKEN>` 这样的占位符。过滤器保护您免受意外回显您自己的密钥的命令的影响，例如 `env` 输出中的令牌或配置转储中的密钥。这不是对编写来打败它的输出的防御，它也不会更改您写入套件自己命令文本中的密钥。沙箱内的安装日志保留原始输出。

## 常见原因

### 安装命令无法访问其包源

日志显示无法解析的名称，或来自沙箱代理的 HTTP 403 响应，来自 `apt`、`pip` 或 `npm`。套件的安装阶段网络规则不包括包镜像。将其添加到 `com.docker.sandbox/network-policy@1` 功能中的 `install.allow`。例如，`apt` 镜像可能位于与命令命名的不同主机上。

### 两个套件同时运行 `apt`

日志显示 `Could not get lock /var/lib/dpkg/lock-frontend`。另一个安装命令或基础镜像设置持有 dpkg 锁。在套件中重试包命令，例如在 `apt-get` 上使用 `-o DPkg::Lock::Timeout=120`。

### 启动命令需要未安装的工具

启动日志在该工具的安装命令失败后显示 `exec: <tool>: not found`。首先修复安装命令。检查其 `install-<n>.log`，然后重新运行沙箱。

### 命令需要 root

当命令写入系统路径或安装包时，日志显示 `Permission denied`，行显示 `user=1000`。在安装命令上设置 `user: "0"`，或写入代理用户拥有的位置。

## 后续步骤

- [套件创作模式](/ai/sandboxes/customize/author/patterns)展示上下文中的设置命令。
- [沙箱故障排除](/ai/sandboxes/troubleshooting)涵盖其他沙箱问题。
