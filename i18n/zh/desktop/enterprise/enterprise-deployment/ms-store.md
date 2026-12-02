---
title: 在 Windows 上从 Microsoft Store 安装 Docker Desktop
description: 通过 Microsoft Store 安装 Docker Desktop for Windows。了解其更新行为和限制。
---

# 在 Windows 上从 Microsoft Store 安装 Docker Desktop

您可以通过 [Microsoft 应用商店](https://apps.microsoft.com/detail/xp8cbj40xlbwkx?hl=en-GB&gl=GB)部署 Docker Desktop for Windows。

Microsoft Store 版本的 Docker Desktop 提供与标准安装程序相同的功能，但根据您的开发人员是自己安装还是由 Intune 等 MDM 工具处理安装，具有不同的更新行为。这将在以下部分中描述。

选择最符合您环境要求和管理实践的安装方法。

## 更新行为

### 开发人员管理的安装

对于直接安装 Docker Desktop 的开发人员：

- Microsoft Store 不会为大多数用户自动更新像 Docker Desktop 这样的 Win32 应用程序。
- 只有一小部分用户（大约 20%）可能会在 Microsoft Store 页面上收到更新通知。
- 大多数用户必须手动在 Store 中检查并应用更新。

### Intune 管理的安装

在使用 Intune 管理的环境中：
- Intune 定期检查更新，通常每天数次。确切的时间间隔由 Intune 控制，而不是由 Docker 控制。
- 当检测到新版本时，Intune 会触发 `winget` 升级。
- 如果配置了适当的策略，更新可以在没有用户干预的情况下自动进行。
- 更新由 Intune 的管理基础设施处理，而不是由 Microsoft Store 本身处理。

## WSL 注意事项

Docker Desktop for Windows 与 WSL 紧密集成。从 Microsoft Store 更新安装的 Docker Desktop 时：
- 确保已退出 Docker Desktop 且不再运行，以便更新能够成功完成
- 在某些环境中，虚拟硬盘（VHDX）文件锁可能会阻止更新完成。

## Intune 管理建议

如果使用 Intune 管理 Docker Desktop for Windows：
- 确保您的 Intune 策略已配置为处理应用程序更新
- 注意更新过程使用 WinGet API 而不是直接的 Store 机制
- 考虑在受控环境中测试更新过程以验证正常功能

## 安装模式

从 Docker Desktop 版本 4.85 及更高版本开始，从 Microsoft Store 进行的全新安装默认使用单用户安装模式，这消除了对管理员权限的需求。

从版本 4.97 及更高版本开始，从 Microsoft Store 进行的单用户安装除了 WSL 2 外还可以使用 Docker VMM 后端。有关更多信息，请参阅[虚拟机管理器](/desktop/features/vmm/)。
