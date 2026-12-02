---
title: Shell
description: 运行带有 Bash 登录 shell 的无代理沙盒，用于手动设置、测试自定义代理实现或检查运行环境。
---

# Shell

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

`sbx run shell` 将您放入沙盒内没有预安装代理二进制文件的 Bash 登录 shell。它对于手动安装和配置代理、测试自定义实现或检查运行环境很有用。

```console
$ sbx run shell ~/my-project
```

`sbx run` 默认将工作空间设置为当前目录。要运行一次性命令而不是交互式 shell，请在 `--` 之后传递它：

```console
$ sbx run shell -- -c "echo 'Hello from sandbox'"
```

要创建[无挂载沙盒](/ai/sandboxes/usage#choose-a-workspace)，使用不带工作空间路径的 `sbx create`，然后按名称附加：

```console
$ sbx create --name scratch shell
$ sbx run --name scratch
```

## 默认启动命令

如果没有额外参数，沙盒运行 `bash -l`。当 `--` 之后的第一个参数是标志（以 `-` 开头）时，它会添加到 `-l` 之后，因此登录 shell 行为被保留：

```console
$ sbx run shell -- -c "echo hi"   # 运行 bash -l -c "echo hi"
```

当第一个参数是裸词时，它会替换 `-l`。

在运行沙盒之前使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储凭证。代理将它们注入出站 API 请求；凭证永远不会存储在虚拟机内：

```console
$ sbx secret set anthropic
$ sbx secret set openai
```

进入 shell 后，您可以使用标准方法安装代理，例如 `npm install -g @continuedev/cli`。对于复杂的设置，构建[工作负载工具包](/ai/sandboxes/customize/)而不是每次都交互式安装。

## 基础镜像

shell 沙盒使用 `shell` 基础镜像——没有预安装代理的通用基础环境。
