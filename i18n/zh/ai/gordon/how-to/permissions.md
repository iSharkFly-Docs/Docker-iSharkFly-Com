---
title: Gordon 的权限模型
description: Gordon 的先询问后执行方式如何让您保持控制
---

# Gordon 的权限模型

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

在 Gordon 使用可能修改您系统的工具或操作之前，它会提议该操作
并等待您的批准后再执行。

## 需要批准的操作

默认情况下，以下操作需要在 Gordon 使用之前获得批准：

- 在您的 shell 中执行的命令
- 写入或更改文件
- 从互联网获取信息

## 不需要批准的操作

- 读取文件、列出目录（即使在 Gordon 的工作目录之外）
- 搜索 Docker 文档
- 分析代码或解释错误

## 配置权限设置

要更改 Gordon 的默认权限设置：

1. 打开 Docker Desktop。
2. 在侧边栏中选择 **Gordon**。
3. 选择文本输入框底部的设置图标。

   ![会话设置图标](/assets/ai/gordon/images/gordon_permission_settings.avif)

在**基本**选项卡中，您可以配置 Gordon 在使用工具之前是否应该请求权限。

您还可以启用 YOLO 模式来完全绕过权限检查。

新的权限设置立即适用于所有会话。

## 会话级权限

当您选择"为此会话批准"（Desktop）或"A"（CLI）时，Gordon 可以
在当前对话期间使用该特定工具而无需再次询问。

示例：

```console
$ docker ai "检查我的容器并清理已停止的容器"

Gordon 提议：
  docker ps -a

批准？[Y/n/a]: a

[Gordon 执行 docker ps -a]

Gordon 提议：
  docker container prune -f

[自动执行 - 您已为此会话批准 shell 访问]
```

会话权限在以下情况下重置：

- 您关闭 Gordon 视图（Desktop）
- 您退出 `docker ai`（CLI）
- 您开始新对话

## 安全注意事项

工作目录
: 工作目录设置文件操作的默认上下文。它不限制 Gordon 对文件或目录的访问；
  Gordon 可以读取此目录之外的文件。

批准前验证
: Gordon 可能会犯错。批准之前：

  - 确认命令符合您的意图
  - 检查容器名称和镜像标签是否正确
  - 验证卷挂载和端口映射
  - 审查文件更改中的重要逻辑

  如果您不理解某个操作，请让 Gordon 解释它，或者拒绝并请求不同的方法。

破坏性操作
: Gordon 会警告破坏性操作，但不会阻止它们。像 `docker container rm`、
  `docker system prune` 和 `docker volume rm` 这样的操作可能导致永久数据丢失。
  请先备份重要数据。

## 停止和恢复

在执行过程中按 `Ctrl+C`（CLI）或选择**取消**（Desktop）来停止 Gordon。

使用 Docker 命令或版本控制恢复 Gordon 的操作：

- 从 Git 恢复文件
- 重启已停止的容器
- 重建镜像
- 从备份重新创建卷

对工作目录中的所有文件使用版本控制。

## 组织级控制

管理员可以使用设置管理在组织级别控制 Gordon 的功能。

可用控制：

- 完全禁用 Gordon
- 限制工具功能
- 设置工作目录边界

对于 Business 订阅，Gordon 必须由管理员启用后用户才能访问。

详情请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)。
