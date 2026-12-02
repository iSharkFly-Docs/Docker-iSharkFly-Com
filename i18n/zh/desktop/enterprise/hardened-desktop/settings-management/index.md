---
title: 设置管理
description: 了解设置管理的工作原理、适用对象以及它提供的好处
---

# 设置管理

> **订阅:** Business  
> **适用于:** 管理员

设置管理允许管理员配置和强制执行跨终端用户机器的 Docker Desktop 设置。它有助于维护一致的配置并增强组织内的安全性。

## 谁应该使用设置管理？

设置管理专为以下组织设计：

- 需要集中控制 Docker Desktop 配置
- 希望在团队之间标准化 Docker Desktop 环境
- 在受监管的环境中运营并必须执行合规策略

## 设置管理的工作原理

管理员可以使用以下方法之一定义设置：

- [Docker Home](/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console): 通过 Docker Home 创建和分配设置策略。这提供了一个基于 Web 的界面,用于管理整个组织的设置。
- [`admin-settings.json` 文件](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file): 在用户的机器上放置一个配置文件来强制执行设置。这种方法适用于自动化部署和脚本安装。

强制执行的设置会覆盖用户定义的配置,开发人员无法修改。

## 可配置的设置

设置管理支持广泛的 Docker Desktop 功能,包括：

- 代理配置
- 网络设置
- 容器隔离选项
- 注册表访问控制
- 资源限制
- 安全策略
- 云策略

有关可以强制执行的完整设置列表,请参阅[设置参考](/desktop/enterprise/hardened-desktop/settings-management/settings-reference)。

## 策略优先级

当存在多个策略时,Docker Desktop 按以下顺序应用它们：

1. 用户特定策略：最高优先级
1. 组织默认策略：在不存在用户特定策略时应用
1. 本地 `admin-settings.json` 文件：最低优先级,被 Docker Home 策略覆盖
1. [配置配置文件](/desktop/enterprise/enforce-sign-in/methods#configuration-profiles-method-mac-only)用于控制代理设置时

## 设置设置管理

您可以随时创建设置管理策略,但在策略生效之前,您的组织需要验证域。

1. 检查您是否已[添加并验证](/security/provisioning/domain-management#add-and-verify-a-domain)组织的域。
2. [强制登录](/desktop/enterprise/enforce-sign-in/)以确保所有开发人员使用您的组织进行身份验证。
3. 选择配置方法：
   - 在 [macOS](/desktop/setup/install/mac-install#install-from-the-command-line) 或 [Windows](/desktop/setup/install/windows-install#install-from-the-command-line) 上使用 `--admin-settings` 安装程序标志来自动创建 `admin-settings.json`。
   - 手动创建和配置 [`admin-settings.json` 文件](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file)。
   - 在 [Docker Home](/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console) 中创建设置策略。

配置后,当开发人员执行以下操作时,他们会收到强制执行的设置：

- 退出并重新启动 Docker Desktop,然后登录
- 首次启动并登录到 Docker Desktop

> [!NOTE]
>
> Docker Desktop 不会在设置更改后自动提示用户重新启动或重新认证。您可能需要将这些要求传达给您的开发人员。

## 开发人员体验

当设置被强制执行时：

- 设置选项在 Docker Desktop 中显示为灰色,无法通过仪表板、CLI 或配置文件进行修改
- 如果启用了增强容器隔离,开发人员无法使用特权容器或类似方法在 Docker Desktop Linux VM 中更改强制执行的设置

这确保了一致的环境,同时保持对哪些设置由管理员管理的清晰视觉指示。

## 查看应用的设置

当管理员应用设置管理策略时,Docker Desktop 会将大多数强制执行的设置在 GUI 中显示为灰色。

Docker Desktop GUI 目前不显示所有集中式设置,特别是管理员通过 Docker Home 应用的增强容器隔离 (ECI) 设置。

作为变通方法,您可以检查 `settings-store.json` 文件以查看所有应用的设置：

- Mac: `~/Library/Application Support/Docker/settings-store.json`
- Windows: `%APPDATA%\Docker\settings-store.json`
- Linux: `~/.docker/desktop/settings-store.json`

`settings-store.json` 文件包含所有设置,包括那些可能不会出现在 Docker Desktop GUI 中的设置。

## 限制

设置管理有以下限制：

- 在离线或离线环境中不起作用
- 与限制 Docker Hub 身份验证的环境不兼容

## 下一步

开始使用设置管理：

- [使用 `admin-settings.json` 文件配置设置管理](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file)
- [使用 Docker Home 配置设置管理](/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console)
