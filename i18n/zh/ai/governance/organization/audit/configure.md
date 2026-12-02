---
title: 配置审计交付
description: 配置 Docker AI 治理审计日志的本地和云交付，并查看谁更改了交付设置。
---

# 配置审计交付

> **订阅：** AI 治理  
> **适用于：** 管理员

配置 Docker 将组织审计记录交付到哪里，并查看谁更改了这些设置。您可以将记录交付到每台主机的本地磁盘、Docker Cloud 或两者。有关两种交付模式的区别，请参阅[交付模式](/ai/governance/organization/audit/#delivery-modes)。

## 开始之前

您的组织需要：

- Docker [AI 治理计划](/subscription-billing/plans/ai-governance)
- 组织所有者访问权限，或具有 AI 治理审计权限的[自定义角色](/security/roles-and-permissions/custom-roles/)

## 配置交付

要配置审计交付：

1. 登录 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 转到 **AI Platform** > **Audit logs**。
1. 打开 **Audit delivery**。
1. 选择一种或两种交付模式：
   - **Local disk** 将审计记录写入每台主机上的 JSON Lines 文件。
   - **Docker Cloud** 将审计记录存储在 Docker Cloud 中，用于托管搜索、CSV 导出和 SIEM 转发。
1. 保存您的更改。

默认情况下云交付是开启的，除了在托管审计日志可用之前使用本地审计日志的组织。这些组织在所有者启用之前保持云交付关闭。要将记录保留在您的主机本地，请关闭 **Docker Cloud** 并保持 **Local disk** 开启。

**Audit delivery** 页面显示 Docker Cloud 保留审计记录的时间。

## 查看交付更改历史

Docker 保留对组织审计交付设置所做的每项更改的记录。每个条目显示谁进行了更改、何时发生以及更改前后的值。使用此历史记录审计配置更改并验证何时修改了交付模式。

要查看历史记录：

1. 登录 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 转到 **AI Platform** > **Audit logs**。
1. 打开 **History**。
