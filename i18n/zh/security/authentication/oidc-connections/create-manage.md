---
title: 创建和管理 OIDC 连接
description: 在 Docker Home 中创建和管理 OIDC 连接，然后使用 docker/login-action 和短期令牌对 GitHub Actions 到 Docker Hub 进行身份验证
---

# 创建和管理 OIDC 连接

> **订阅：** Team、Business  
> **适用于：** 管理员

组织所有者和编辑者可以在 Docker Home 的 **OIDC 连接**中创建和管理 OIDC 连接。创建连接后，配置你的 GitHub Actions 工作流，以便它可以使用短期令牌登录 Docker Hub。

> [!NOTE]
> OIDC 连接仅支持 GitHub 作为受信任的第三方。
> 不支持 GitHub Enterprise Cloud (GHEC) 和 GitHub Enterprise Server (GHES)。

## 创建 OIDC 连接

1. 登录到 [Docker Home](https://app.docker.com/)，选择你的组织，然后转到**身份与认证**。
1. 选择 **OIDC 连接**。
1. 选择**创建 OIDC 连接**并填写表单。
   - **连接名称**、**规则集名称**和**主题声明**是必填项。**描述**是可选的。
   - 有关规则集、主题声明和资源的信息，请参阅 [OIDC 连接规则集和主题声明](/security/authentication/oidc-connections/rulesets-claims)。
1. 选择**创建连接**。
1. 复制你的 OIDC 连接 ID。

## 配置 GitHub Actions 工作流

使用 `docker/login-action` 版本 4.5.0 或更高版本。该操作会交换 GitHub OIDC 令牌并在单个步骤中登录到 Docker Hub。

1. 将以下内容添加到你的工作流 YAML 中。将 `<YOUR_ORG_NAMESPACE>` 替换为你的 Docker 组织命名空间，将 `<YOUR_CONNECTION_ID>` 替换为从 Docker Home 复制的 ID：

   ```yaml
   permissions:
     contents: read
     id-token: write

   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - name: Docker login
           uses: docker/login-action@v4 # v4.5.0+
           with:
             username: <YOUR_ORG_NAMESPACE>
           env:
             DOCKERHUB_OIDC_CONNECTIONID: <YOUR_CONNECTION_ID>
   ```

   `username` 值必须是 Docker 组织命名空间。只有组织账户可以使用 OIDC 登录。

1. 运行工作流并确认它可以登录到 Docker。

### 读取 Docker 加固镜像和证明

Docker 颁发的 OIDC 访问令牌也可以对从 `dhi.io` 和 `registry.scout.docker.com` 读取进行身份验证。这些注册表之间的访问要求有所不同。
`docker/login-action` 中的自动 OIDC 交换适用于 Docker Hub。
设置 `registry: dhi.io` 或 `registry: registry.scout.docker.com` 不会执行该交换。首先交换 GitHub 身份令牌，然后使用 Docker 颁发的访问令牌作为注册表密码，并将你的组织命名空间作为用户名。请参阅 [DHI 证明工作流](/dhi/how-to/use#authenticate-with-oidc-in-github-actions)。

## 管理 OIDC 连接

你可以从 **OIDC 连接**页面查看、编辑、停用或删除连接。

1. 选择**身份与认证**，然后选择 **OIDC 连接**。
1. 找到包含目标连接 ID 的行。
1. 选择操作菜单图标以查看选项。
   - **编辑**打开**编辑 OIDC 连接**页面，你可以在其中复制连接 ID、更新规则集或打开**失败**选项卡。
     请参阅[查看连接失败](#view-connection-failures)。
   - **停用**临时禁用对 GitHub 工作流的访问。
   - **激活**恢复对 GitHub 工作流的访问。
   - **删除**永久删除连接。

## 停用或删除连接

停用 OIDC 连接可以暂停 GitHub 工作流对 Docker 资源的访问，而无需删除连接。停用的连接不会发出 Docker 访问令牌，因此 `docker/login-action` 会在令牌交换步骤失败，直到你激活连接。

> [!WARNING]
> 删除 OIDC 连接是永久性的。任何仍然将 `DOCKERHUB_OIDC_CONNECTIONID` 设置为已删除 ID 的工作流都会在令牌交换步骤失败。在每个受影响的工作流再次运行之前，使用替换连接 ID 更新该环境变量。

## 查看连接失败

当工作流到达你的连接的令牌交换步骤且没有规则集与令牌的声明匹配时，Docker 会记录失败。对于 GitHub Actions，只有当令牌的存储库命名空间与连接上的 `sub` 规则中的命名空间匹配时，Docker 才会记录失败。不相关的存储库仍然可以收到 `access denied`，而不会在**失败**中出现行。

1. 登录到 [Docker Home](https://app.docker.com/)，选择你的组织，然后转到**身份与认证**。
1. 选择 **OIDC 连接**。
1. 找到连接，打开操作菜单，然后选择**编辑**。
1. 在**编辑 OIDC 连接**页面上，选择**失败**选项卡。

**失败**选项卡是只读的。它列出过去失败的交换，以便你可以将声明与规则集进行比较。它不会运行测试或接受输入。

如果 Docker 没有记录该连接的任何失败，该选项卡会显示**此连接没有报告任何失败**。

> [!NOTE]
> 错误的连接 ID、停用的连接以及在声明匹配之前失败的令牌问题不会出现在**失败**上。请参阅 [OIDC 连接故障排除](/security/authentication/oidc-connections/troubleshoot)。

### 读取失败条目

每个失败行包括：

- 失败交换的日期和时间
- 不匹配的规则集规则，显示为 `声明 = 预期值`（例如，`sub = repo:my-org/my-repo:ref:refs/heads/main`）
- 来自 GitHub ID 令牌的传入声明值，当不匹配时标记为 ❌

要检查令牌中的每个声明，请展开**显示所有声明**。展开的表格列出了**传入声明**和**值**。验证失败的声明显示为 ❌。

使用不匹配的预期值和传入值一起决定是更新规则集还是生成令牌的工作流。

## 下一步

- [OIDC 连接规则集和主题声明](/security/authentication/oidc-connections/rulesets-claims)
- [OIDC 连接故障排除](/security/authentication/oidc-connections/troubleshoot)
