---
title: 在 Docker Desktop 中使用 Gordon
description: 通过 Docker Desktop 图形界面访问和使用 Gordon
---

# 在 Docker Desktop 中使用 Gordon

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

Gordon 集成在 Docker Desktop 中。从侧边栏访问它以打开 Gordon 视图。

## 基本用法

要访问 Gordon：

1. 打开 Docker Desktop 并登录您的 Docker 账户。
2. 在侧边栏中选择 **Gordon**。
3. 在输入框中输入您的问题或请求。
4. 按 <kbd>Enter</kbd> 或选择发送按钮。

Gordon 在聊天视图中响应，并在整个会话期间保持上下文。

## 工作目录

工作目录设置 Gordon 文件操作的默认上下文。
在启动 Gordon 时选择您的工作目录，或在对话期间使用目录图标更改它：

1. 选择 Gordon 输入区域中的目录图标。
2. 浏览并选择不同的目录。

## 上下文帮助

Gordon 图标出现在整个 Docker Desktop 中。选择它会打开 Gordon，
并预加载您正在处理的项目的上下文，例如容器日志或构建输出。

## 使用指示器

Docker Desktop 显示使用指示器，让您可以看到距离使用限制还有多少。
详情请参阅[使用限制](/ai/gordon/usage-limits)。

## 禁用 Gordon

要禁用 Gordon：

1. 打开 Docker Desktop 设置。
2. 导航到 **AI** 部分。
3. 取消选中**启用 Gordon**选项。
4. 选择**应用**。

## 配置工具

您可以控制 Gordon 可以访问哪些工具。详情请参阅
[配置工具](/ai/gordon/how-to/configure-tools)以了解如何启用、禁用
和微调工具权限。
