---
title: Devin
description: 在 Docker 沙盒中使用 Devin CLI，具有可重用的代理管理身份验证。
---

# Devin

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

官方文档：[Devin CLI](https://docs.devin.ai/work-with-devin/devin-cli)

## 快速开始

创建沙盒并为项目目录运行 Devin：

```console
$ sbx run devin ~/my-project
```

工作空间参数是可选的，默认为当前目录：

```console
$ cd ~/my-project
$ sbx run devin
```

## 身份验证

首次运行时，Devin 会提示您在沙盒内交互式登录。登录后，Docker 沙盒在主机上管理可重用的凭证，并通过代理将其提供给未来的 Devin 沙盒。

## 配置

沙盒不会从主机获取用户级 Devin 配置。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

Devin 从工作空间读取 `AGENTS.md` 以获取代理特定的说明，并使用[共享代理技能](/ai/sandboxes/workflows/agent-skills)存储。

### 默认启动命令

如果没有额外参数，沙盒运行：

```text
devin --permission-mode dangerous --respect-workspace-trust=false
```

## 基础镜像

模板：`docker/sandbox-templates:devin-docker`

请参阅[自定义](/ai/sandboxes/customize/)以预安装工具或自定义此环境。
