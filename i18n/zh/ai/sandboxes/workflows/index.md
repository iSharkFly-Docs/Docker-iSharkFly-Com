---
title: 工作流模式
description: 为智能体技能、Git、本地开发、认证工具或无头自动化选择 Docker Sandboxes 工作流。
outline:
  - 2
  - 2
---

# 工作流模式

根据你希望如何开发、认证工具或在自动化中运行本地沙箱来选择工作流。有关命令语法和生命周期基础知识，请参见[使用](/ai/sandboxes/usage)。

## 选择代码移动方式

你的工作区策略决定了智能体的更改何时出现在宿主机上。直接模式就地编辑宿主机工作树。克隆模式将更改保留在私有克隆中，直到你获取或推送它们。宿主机工作树提供分支隔离，同时保持 Git 操作在宿主机上。无挂载沙箱将仓库保留在沙箱内，分支推送到 Git 远程以供审查或在宿主机上使用。参见 [Git 工作流](/ai/sandboxes/workflows/git)以选择单个或并行任务的策略。

## 在沙箱中开发

每个沙箱都有一个私有的 Docker 守护进程和运行时，用于构建镜像、安装依赖项和运行测试。你可以从沙箱发布服务或连接到宿主机上的服务。参见[本地开发和测试](/ai/sandboxes/workflows/development)。

沙箱内的工具可以使用在宿主机上配置的凭据，而无需将密钥值复制到虚拟机中。有关 GitHub CLI、仓库和外部密钥提供商工作流，请参见[认证命令行工具](/ai/sandboxes/workflows/authentication)。

## 重用和自动化工作流

沙箱环境文件类似于 Compose 文件：它们在版本化的 YAML 文件中捕获项目配置。使用 `sbxenv.yaml` 定义智能体、工作区、工具、资源、凭据和端口，以便贡献者可以启动一致的环境，而无需重复 CLI 标志和设置步骤。参见[沙箱环境文件](/ai/sandboxes/configuration/environment-files)。

你还可以从 Git 仓库添加技能，或从支持的宿主机智能体导入技能到与新沙箱共享的持久化存储中。参见[共享智能体技能](/ai/sandboxes/workflows/agent-skills)。

对于无人值守的作业，使用无头身份验证并从脚本管理沙箱生命周期。参见[在 CI 中运行沙箱](/ai/sandboxes/workflows/automation)。
