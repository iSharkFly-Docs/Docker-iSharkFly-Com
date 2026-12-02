---
title: OIDC 连接故障排除
description: 使用 GitHub Actions 排除常见的 OIDC 连接令牌交换错误
outline:
  - 2
  - 2
---

# OIDC 连接故障排除

> **订阅：** Team、Business  
> **适用于：** 管理员

OIDC 连接问题可能源于不匹配的规则集、非活动或不正确的连接 ID，或者你的 GitHub Actions 工作流。以下部分描述了常见错误以及如何解决它们。

要在 Docker Home 中检查失败的令牌交换，请参阅[查看连接失败](/security/authentication/oidc-connections/create-manage#view-connection-failures)。

## 主题声明与规则集不匹配

### 错误消息

在 GitHub Actions 中，登录步骤在令牌交换期间失败。Docker 返回：

```text
access denied
```

当 Docker 记录失败时，**失败**选项卡会在来自 GitHub 的传入 `sub` 值旁边显示预期的主题声明。如果没有失败行，请确认工作流使用正确的连接 ID，并且规则集 `sub` 模式涵盖该存储库的命名空间。请参阅[查看连接失败](/security/authentication/oidc-connections/create-manage#view-connection-failures)。

### 原因

- 工作流的存储库、分支、标签、拉取请求或环境生成的 `sub` 值与规则集预期的不同。
- 规则集使用狭窄的模式，工作流从不同的引用运行（例如，功能分支而不是 `main`）。
- 规则集仍然使用可变的 `repo:org/repo:...` 主题，而 GitHub 存储库发出不可变的主题声明。请参阅[主题声明](/security/authentication/oidc-connections/rulesets-claims#subject-claims)。

### 解决方案

1. 如果存在行，请打开连接的**失败**选项卡，并将预期的 `sub` 值与标记为 ❌ 的传入值进行比较。
1. 更新**规则集**选项卡上规则集的**主题声明**，使其与工作流匹配，或在适当的地方使用通配符。请参阅[规则集和主题声明](/security/authentication/oidc-connections/rulesets-claims)。
1. 选择**保存连接**，然后重新运行 GitHub Actions 工作流。

## 连接 ID 无效或连接处于非活动状态

### 错误消息

在 GitHub Actions 中，登录步骤在令牌交换期间失败。Docker 返回：

```text
connection_id is invalid
```

如果工作流完全省略连接 ID，Docker 将返回 `connection_id is required when subject_token_type is id_token`。

当 ID 格式错误、不存在或连接被停用或删除时，也会出现 `connection_id is invalid`。停用和删除的连接不可用于令牌交换，因此 Docker 将 ID 视为无效。

此失败不会在**失败**选项卡上添加行。

### 原因

- 工作流中缺少 `DOCKERHUB_OIDC_CONNECTIONID`，或其值与 Docker Home 中显示的连接 ID 不匹配。
- 连接已从 **OIDC 连接**操作菜单中停用。非活动连接使用与未知 ID 相同的无效 ID 错误。
- 连接已被删除，工作流仍然引用旧 ID。

### 解决方案

1. 在 Docker Home 中，打开 **OIDC 连接**并确认连接状态。
1. 如果连接处于非活动状态，请打开操作菜单并选择**激活**。
1. 如果连接已被删除，请创建新连接并在每个受影响的工作流中更新 `DOCKERHUB_OIDC_CONNECTIONID`。请参阅[创建和管理 OIDC 连接](/security/authentication/oidc-connections/create-manage)。
1. 如果连接处于活动状态，请从**编辑 OIDC 连接**页面复制连接 ID，并确认工作流使用该确切值。

## 主题令牌错误

### 错误消息

在 GitHub Actions 中，登录步骤在令牌交换之前或期间失败。Docker 可能返回以下之一：

```text
subject_token is required
subject_token is invalid
subject_token has expired
subject_token audience mismatch
subject_token issuer mismatch
```

这些失败不会出现在**失败**选项卡上，因为交换在 Docker 评估你的规则集之前失败。

### 原因

- 工作流没有向登录步骤提供 GitHub OIDC ID 令牌。
- 令牌已过期、尚未生效或与预期的发行者或受众不匹配。
- 无法根据提供商的密钥验证令牌。

### 解决方案

1. 确认作业授予 GitHub 发出 OIDC 令牌的权限：

   ```yaml
   permissions:
     contents: read
     id-token: write
   ```

1. 使用 `docker/login-action` 版本 4.5.0 或更高版本以及你的组织名称和连接 ID。请参阅[配置 GitHub Actions 工作流](/security/authentication/oidc-connections/create-manage#configure-a-github-actions-workflow)。
1. 重新运行工作流，以便 GitHub 发出新的 ID 令牌。

## 用户名不是组织

### 原因

- `docker/login-action` 的 `username` 输入是个人 Docker Hub 账户，而不是组织名称。
- 只有组织账户可以使用 OIDC 连接登录。

### 解决方案

1. 将 `username` 设置为拥有 OIDC 连接的 Docker 组织。
1. 确认该组织与你在 Docker Home 中创建连接的组织匹配。

## 相关信息

- [创建和管理 OIDC 连接](/security/authentication/oidc-connections/create-manage)
- [查看连接失败](/security/authentication/oidc-connections/create-manage#view-connection-failures)
- [OIDC 规则集和主题声明](/security/authentication/oidc-connections/rulesets-claims)
- [OIDC 连接概览](/security/authentication/oidc-connections/)
