---
title: 获取 Docker 产品支持
description: 查找 Docker 支持选项，包括付费订阅响应时间、支持门户、Docker Desktop 支持范围和社区资源。
---

# 获取 Docker 产品支持

Docker 根据您的订阅级别和需求提供多种支持渠道。

## 浏览文档

- [支持门户](/support/portal): 为您的付费订阅创建和跟踪支持案例。
- [Docker Desktop 故障排除](/desktop/troubleshoot-and-support/troubleshoot/): 收集诊断信息并调查 Docker Desktop 问题。

## 社区支持

所有 Docker 用户都可以通过社区资源寻求支持，Docker 或社区会尽力响应：

- [Docker 社区论坛](https://forums.docker.com/)
- [Docker 社区 Slack](http://dockr.ly/comm-slack)

## 付费订阅支持

所有 Docker Pro、Team 和 Business 订阅者都可以获得 Docker 产品的电子邮件支持。

> [!TIP]
>
> 在寻求支持之前，请查看您产品的故障排除文档。

付费订阅者可以在 [Docker 支持门户](/support/portal) 中创建和跟踪案例。
[谁可以访问](/support/portal#who-gets-access) 涵盖了注册信息，包括高级支持的自动访问权限。请参阅该页面上的[严重性级别](/support/portal#severity-levels)和[案例状态](/support/portal#case-statuses)。

### 支持响应时间

- Docker Pro：5 个工作日内
- Docker Team：2 个工作日内，24×5 可用性
- Docker Business：1 个工作日内，24×5 可用性

Docker 认证发布商 (DVP) 组织遵循其 Docker Pro、Team 或 Business 订阅的响应时间。如果没有这些订阅之一，则适用以下响应时间：

- DVP Starter：3 个工作日内
- DVP Growth：2 个工作日内，24×5 可用性

> [!TIP]
>
> 具有更快响应时间和 24×7 可用性的高级支持可作为
> [Docker Business 和 Docker 加固镜像订阅者](https://www.docker.com/pricing?ref=Docs&refAction=DocsSupport) 的附加服务。

## Docker Desktop 支持

Docker Desktop 支持需要付费订阅。

### 支持范围

<Tabs :tabs="[{label:'已涵盖',value:'Covered'},{label:'未涵盖',value:'Not covered'}]">

<TabItem value="Covered">

Docker Desktop 支持包括：

- 配置和安装问题
- 桌面更新
- 账户管理和计费
- 登录问题
- 推送或拉取问题，包括速率限制
- 自动构建
- 基本产品使用问题
- 应用程序崩溃或意外行为
- 在 Windows 上：在 BIOS 中启用虚拟化
- 在 Windows 上：启用 Windows 功能
- 在 Windows 上：在某些 [VM 或 VDI 环境](/desktop/setup/vm-vdi) 中运行（仅限 Docker Business）

</TabItem>

<TabItem value="Not covered">

Docker Desktop 支持不包括：

- 不支持的操作系统，包括测试版和预览版
- 早于最新版本的版本（Docker Business 除外）
- 培训、定制和集成
- 修改或变更的 Docker 软件
- Docker Engine、Docker CLI 或其他捆绑的 Linux 组件
- Docker 未提供的第三方应用程序
- 标记为实验性的功能
- 硬件故障、滥用或不当使用
- 系统和服务器管理活动
- 日常产品维护（数据备份、磁盘空间、日志轮转）
- 将 Desktop 作为生产运行时
- 使用模拟运行不同架构的容器
- Kubernetes
- 规模部署和多机器安装
- 在单台机器上运行多个实例

</TabItem>

</Tabs>

### 支持的版本

Docker Desktop 支持按计划划分：

| 计划 | 支持的版本 | 每个订阅的机器数 |
| :--- | :--- | :--- |
| Docker Pro | 仅限最新版本 | 一台 |
| Docker Team | 仅限最新版本 | 每个订阅席位一台 |
| Docker Business | 最新版本加上最多六个月前的版本（仅在最新版本上修复） | 无限制 |

### 诊断数据和隐私

- 诊断包可能包含用户名和 IP 地址等个人数据。
- 访问权限仅限于直接参与诊断问题的 Docker, Inc. 员工。
- 默认情况下，Docker, Inc. 会在 30 天后删除上传的包。
- 要请求提前删除，请提供诊断 ID 或您的 GitHub ID。
- Docker, Inc. 仅使用数据来调查特定用户问题，但可能会派生高级（非个人）指标。

有关更多信息，请参阅 [Docker 数据处理协议](https://www.docker.com/legal/data-processing-agreement)。

## 下一步

- 在 [Docker 支持门户](/support/portal) 中创建和跟踪案例
- 查看系统要求：
  [Mac](/desktop/setup/install/mac-install#system-requirements)、
  [Windows](/desktop/setup/install/windows-install#system-requirements)、
  [Linux](/desktop/setup/install/linux/#system-requirements)
- 浏览 [Docker Desktop 问题跟踪器](https://github.com/docker/desktop-feedback)
