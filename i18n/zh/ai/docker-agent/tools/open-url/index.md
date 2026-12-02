---
title: 打开 URL 工具
description: 在用户的默认浏览器中打开固定 URL。
---

# 打开 URL 工具

_在用户的默认浏览器中打开固定 URL。_

## 概述

`open_url` 工具集暴露一个无参数的工具，在用户的默认浏览器中打开
工具集定义中内置的 URL。模型永远不提供 URL——它只是按名称调用工具。启动浏览器
是跨平台的：Docker Agent 在 macOS 上使用 `open`，在 Linux 上使用 `xdg-open`，在
Windows 上使用 `rundll32`。

> [!NOTE]
> **何时使用**
>
> - 让智能体按需打开仪表板、文档页面或深层链接
> - 通过自定义 URI 方案深度链接到桌面应用（例如 `docker-desktop://`）
> - 任何目标是固定的且预先已知的"带我去那里"操作

## 配置

```yaml
agents:
  assistant:
    model: openai/gpt-4o
    description: 可以打开仪表板的助手
    instruction: 当用户要求查看仪表板时，调用 open_dashboard。
    toolsets:
      - type: open_url
        name: open_dashboard
        url: https://example.com/dashboard
```

## 属性

| 属性 | 类型   | 必需 | 描述                                                                                          |
| -------- | ------ | -------- | ---------------------------------------------------------------------------------------------------- |
| `url`    | string | ✓        | 要打开的 URL。支持 `${env.VAR}` 插值。允许操作系统可以调度的任何协议。         |
| `name`   | string | ✗        | 智能体引用的工具名称。默认为 `open_url`。配置多个时使用描述性名称。 |

## 多个 URL

每个目标添加一个工具集条目，每个都有自己的 `name`：

```yaml
toolsets:
  - type: open_url
    name: open_dashboard
    url: https://example.com/dashboard
  - type: open_url
    name: open_docs
    url: https://docs.example.com/${env.DOCS_VERSION}
```

## URL 插值

`url` 字段支持 `${env.VAR}` 占位符，在调用时根据
运行时环境展开：

```yaml
toolsets:
  - type: open_url
    name: open_docs
    url: https://docs.example.com/${env.DOCS_VERSION}
```

## 自定义 URI 方案

操作系统知道如何调度的任何协议都可以工作，包括深层
链接到桌面应用：

```yaml
toolsets:
  - type: open_url
    name: open_in_docker_desktop
    url: docker-desktop://dashboard/apps
```

## 限制

- URL 必须包含协议（例如 `https://`）；裸路径被拒绝。
- 看起来像命令行标志的 URL（以 `-` 开头）被拒绝，以
  防止参数注入到平台 `open` 助手。
- 该工具在运行 Docker Agent 的**主机**上打开 URL；在无头或
  远程环境中，如果没有可用的浏览器/启动器，调用会优雅地失败
  并向智能体报告错误。

请参阅 [`examples/open_url.yaml`](https://github.com/docker/docker-agent/blob/main/examples/open_url.yaml) 获取完整配置。
