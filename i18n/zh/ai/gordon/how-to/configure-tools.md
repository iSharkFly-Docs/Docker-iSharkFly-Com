---
title: 配置 Gordon 的工具
description: 根据您的需求启用和禁用 Gordon 的内置工具
---

# 配置 Gordon 的工具

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

Gordon 包含扩展其功能的内置工具。您可以根据安全要求和
工作流需求配置 Gordon 可以访问哪些工具。

工具配置提供额外的控制层：

- 已启用的工具：Gordon 可以提议使用这些工具的操作（需要您的批准）
- 已禁用的工具：Gordon 无法使用这些工具，也不会请求使用它们的权限

## 访问工具设置

要配置 Gordon 的工具：

1. 打开 Docker Desktop。
2. 在侧边栏中选择 **Gordon**。
3. 选择文本输入区域底部的设置图标。

   ![会话设置图标](/assets/ai/gordon/images/gordon_permission_settings.avif)

工具设置对话框打开，有两个选项卡：**基本**和**高级**。

## 基本工具设置

在**基本**选项卡中，您可以全局启用或禁用各个工具。

要禁用工具：

1. 在列表中找到要禁用的工具。
2. 将其切换为关闭。
3. 选择**保存**。

禁用的工具无法被 Gordon 使用，即使有您的批准也不行。

## 高级工具设置

**高级**选项卡允许您为特定命令或模式创建细粒度的允许列表和拒绝列表。

允许列表：
即使主工具被禁用，Gordon 也可以使用允许列表中的命令。例如，
禁用 shell 工具但允许 `cat`、`grep` 和 `ls`。

拒绝列表：
在保持工具启用的同时阻止特定命令。例如，允许 shell 工具但拒绝
`chown` 和 `chmod`。

要配置：

1. 切换到**高级**选项卡。
2. 将命令添加到**允许规则**或**拒绝规则**。
3. 选择**保存**。

![高级工具配置](/assets/ai/gordon/images/gordon_advanced_tool_config.avif)

Gordon 在运行允许列表中的工具之前仍会请求批准，除非启用了
YOLO 模式（绕过权限检查的自动批准模式）。

## 组织级控制

对于 Business 订阅，管理员可以使用设置管理控制整个组织的工具访问。

管理员可以：

- 为所有用户禁用特定工具
- 锁定工具配置以防止用户更改
- 设置组织范围的工具策略

详情请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)。
