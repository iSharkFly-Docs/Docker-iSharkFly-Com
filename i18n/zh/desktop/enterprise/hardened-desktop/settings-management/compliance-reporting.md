---
title: 桌面设置报告
description: 使用报告仪表板跟踪和监控用户对 Docker Desktop 设置策略的合规性
---

# 桌面设置报告

> **订阅:** Business  
> **可用性:** 早期访问  
> **需要:** Docker Desktop 4.40 及更高版本  
> **适用于:** 管理员

桌面设置报告跟踪用户对 Docker Desktop 设置策略的合规性。使用此功能监控整个组织的策略应用情况,并识别需要合规协助的用户。

## 先决条件

在使用 Docker Desktop 设置报告之前,请确保您具有：

- 在整个组织中安装了 [Docker Desktop](/desktop/release-notes)
- [已验证的域](/security/authentication/single-sign-on/connect)
- 为您的组织[强制登录](/desktop/enterprise/enforce-sign-in/)
- Docker Business 订阅
- 至少配置了一个设置策略

## 访问报告仪表板

要查看合规性报告：

1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 选择 **Docker Desktop**,然后选择 **Settings Reporting**。

报告仪表板提供以下工具：

- 搜索字段,用于按用户名或电子邮件地址查找用户
- 筛选选项,用于显示分配给特定策略的用户
- 切换按钮,用于隐藏或取消隐藏合规用户
- 合规状态指示器
- CSV 导出选项,用于下载合规数据

## 用户合规状态

Docker Desktop 评估三种类型的状态以确定整体合规性：

### 合规状态

这是仪表板中显示的主要状态：

| 合规状态 | 含义 |
|---------|------|
| Compliant | 用户已获取并应用了最新分配的策略。 |
| Non-compliant | 用户获取了正确的策略,但尚未应用它。 |
| Outdated | 用户获取了策略的旧版本。 |
| No policy assigned | 用户未分配任何策略。 |
| Uncontrolled domain | 用户的电子邮件域未经验证。 |

### 域状态

显示用户的电子邮件域与您的组织的关系：

| 域状态 | 含义 |
|--------|------|
| Verified | 用户的电子邮件域已验证。 |
| Guest user | 用户的电子邮件域未验证。 |
| Domainless | 您的组织没有已验证的域,并且用户的域未知。 |

### 设置状态

指示用户的策略分配：

| 设置状态 | 含义 |
|---------|------|
| Global policy | 用户分配了您组织的默认策略。 |
| User policy | 用户分配了特定的自定义策略。 |
| No policy assigned | 用户未分配任何策略。 |

## 监控合规性

从 **Desktop settings reporting** 仪表板,您可以：

- 一目了然地审查组织范围的合规性
- 打开 **Hide compliant users** 以专注于问题
- 按特定策略筛选以检查有针对性的合规性
- 导出合规数据
- 选择任何用户的名称以获取详细的状态和解决步骤

当您选择用户的名称时,您将看到其详细的合规信息,包括当前状态、域验证、分配的策略、上次策略获取时间和 Docker Desktop 版本。

## 解决合规问题

您可以在仪表板中选择不合规用户的名称以获取建议的状态解决步骤。以下部分是不合规状态的一般解决步骤：

### 不合规或过时的用户

- 要求用户完全退出并重新启动 Docker Desktop
- 验证用户已登录到 Docker Desktop
- 确认用户拥有 Docker Desktop 4.40 或更高版本

### 未受控域用户

- 在组织设置中验证用户的电子邮件域
- 如果域应该受控,请添加并验证它,然后等待验证
- 如果用户是访客并且不应受控,则无需采取任何措施

### 未分配策略的用户

- 将用户分配给现有策略
- 为他们创建新的用户特定策略
- 验证他们包含在组织的默认策略范围内

在用户采取纠正措施后,刷新报告仪表板以验证状态更改。

## 策略更新时间

Docker Desktop 检查策略更新：

- 在启动时
- 在 Docker Desktop 运行时每 60 分钟一次
- 当用户重新启动 Docker Desktop 时

对 Docker Home 中策略的更改立即可用,但用户必须重新启动 Docker Desktop 才能应用它们。
