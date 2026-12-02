---
title: Docker Skills
description: 使用 Docker 官方 Skills 为兼容的 AI 编程代理提供 Docker 任务指导。
---

# Docker Skills

Docker Skills 是 Docker 为兼容的 AI 编程代理提供的官方开源指导。它们帮助代理完成 Docker 任务，例如改进 Dockerfile、设置 Compose 应用程序或使用官方 Docker 文档回答问题。该集合持续演进，并未涵盖所有 Docker 产品。浏览[仓库目录](https://github.com/docker/skills#readme)查看可用的 Skills 及其描述。

## 浏览文档

- [安装 Docker Skills](/ai/skills/install)：选择您的编程代理支持的安装方法。
- [Skill 目录](https://github.com/docker/skills#readme)：在 Docker Skills 仓库中浏览可用的 Skills 及其描述。

## 快速入门

1. 使用代理支持的方法[安装 Docker Skills](/ai/skills/install)，然后启动新的代理会话。
2. 用自然语言描述您的需求，例如"让这个 Dockerfile 更小并以非 root 用户运行。"
3. 审查提议的更改和命令，运行项目的测试，并在批准之前确认破坏性操作。Skills 为代理提供指导，但不能替代验证。

## 代理如何使用 Skills

兼容的代理会将您的请求与其可访问的 Skills 描述进行匹配，然后加载相关指令。您无需在提示中指定 Skill 名称。Skill 是一个包含 `SKILL.md` 文件的目录，该文件描述何时以及如何使用它，并可选地包含参考资料或资源。当任务涉及多个 Docker 产品时，代理可以使用多个 Skills。
