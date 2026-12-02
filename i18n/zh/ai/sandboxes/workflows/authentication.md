---
title: 认证命令行工具
description: 在 Docker Sandboxes 中使用经过认证的命令行工具和动态密钥源。
---

# 认证命令行工具

这些工作流程为本地沙箱在宿主机上解析凭据。有关云密钥设置，请参见[认证云智能体](/ai/sandboxes/cloud/credentials)。

沙箱代理自动处理模型提供商的 API 凭据，但智能体通常还需要 `gh`、`docker` 或密钥管理器等工具的凭据。在宿主机上配置凭据源，代理会将解析的值注入到来自沙箱的匹配请求中。动态密钥源可以从经过认证的宿主机 CLI 检索值，而无需将值复制到密钥存储中。

有关密钥作用域以及更改如何应用于现有沙箱的信息，请参见[存储密钥](/ai/sandboxes/configuration/credentials#store-a-secret)。

## GitHub CLI

将你的 GitHub 令牌存储为沙箱密钥。代理将其注入到出站请求中，因此 `gh` 可以在沙箱内工作，无需任何额外配置：

```console
$ sbx secret set github --command 'gh auth token'
```

守护进程在宿主机上运行 `gh auth token` 并默认缓存其输出 55 分钟。缓存过期后，它会再次运行该命令，因此来自 `gh` 的令牌更新不需要手动复制到 `sbx` 中。使用 `--refresh on-demand` 可以为每次凭据使用运行该命令。

然后，智能体可以创建拉取请求、打开问题、评论 PR，并以与从宿主机相同的方式与 GitHub API 交互：

```console
# 在沙箱内
$ gh pr create --title "feat: my feature" --body "..."
$ gh issue list
```

令牌永远不会以明文形式存储在沙箱内。详情请参见 [GitHub 令牌](/ai/sandboxes/configuration/credentials#github-token)。

## Docker 仓库

使用 Docker Hub 时，身份验证会自动处理；`sbx` 会重用你现有的登录会话。对于其他仓库，你需要为 `sbx` 配置凭据，以便它可以在创建沙箱时拉取私有[模板](/ai/sandboxes/usage#load-a-template)和工具包：

```console
$ gh auth token | sbx secret set --all-sandboxes --registry ghcr.io \
    --username <github-username> --password-stdin
$ echo "$ACR_PASSWORD" | sbx secret set --all-sandboxes \
    --registry myregistry.azurecr.io \
    --username myuser --password-stdin
```

当智能体需要从沙箱内运行经过认证的 `docker pull` 或 `docker push` 命令时，添加 `-g` 或沙箱名称。宿主机端代理处理仓库登录，而不将凭据写入沙箱。

在沙箱内构建的镜像和容器运行在沙箱的私有 Docker 守护进程上，而不是你的宿主机上。它们在沙箱被删除时会被删除。

有关仓库凭据与其他密钥的区别、每个仓库的用户名要求以及全部沙箱与每个沙箱作用域的信息，请参见[仓库凭据](/ai/sandboxes/configuration/credentials#registry-credentials)。

## 从 1Password 获取凭据

安装 1Password CLI，在宿主机上登录，并将 `op://` 引用传递给 `sbx secret set`。密钥存储记录该引用，当代理需要凭据时，守护进程在宿主机上使用 `op read`：

```console
$ sbx secret set github --ref 'op://Work/GitHub/token'
$ sbx secret set anthropic --ref 'op://Work/Anthropic/credential'
```

真实值保留在你的宿主机上，沙箱看到的是代理管理的占位符。服务密钥默认缓存 55 分钟。要为每次凭据使用从 1Password 检索值，请设置刷新策略：

```console
$ sbx secret set anthropic \
    --ref 'op://Work/Anthropic/credential' \
    --refresh on-demand
```

有关提供商安装和配置要求，请参见[使用动态密钥源](/ai/sandboxes/configuration/credentials#use-a-dynamic-secret-source)。

## 从 AWS Secrets Manager 获取凭据

在宿主机上安装并认证 AWS CLI，然后注册密钥的 ARN。当代理需要该值时，守护进程会调用 AWS Secrets Manager：

```console
$ sbx secret set anthropic \
    --ref 'arn:aws:secretsmanager:us-west-2:123456789012:secret:anthropic-api-key'
```

有关提供商安装和配置要求、刷新策略、验证选项、自定义密钥以及账户或配置文件选择的信息，请参见[使用动态密钥源](/ai/sandboxes/configuration/credentials#use-a-dynamic-secret-source)。
