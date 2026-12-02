---
title: 配置 OIDC 规则集和主题声明
description: 规则集和主题声明控制哪些 GitHub Actions 工作流可以推送镜像、拉取镜像、读取公共存储库以及连接到 Docker Build Cloud。
outline:
  - 2
  - 2
---

# 配置 OIDC 规则集和主题声明

> **订阅：** Team、Business  
> **适用于：** 管理员

规则集和主题声明授权哪些 GitHub 工作流可以在 OIDC 连接上使用哪些 Docker 资源。

## 规则集

当工作流触发 OIDC 交换时，Docker 会根据连接上的每个规则集检查令牌的主题声明。如果主题声明匹配，Docker 将授予该规则集上的资源和作用域。

每个规则集都有以下字段：

- **规则集名称**：规则集的名称。
- **主题声明**：来自 GitHub ID 令牌的一个 `sub` 字符串。
- **资源**：工作流可以访问的内容。
- **作用域**：在这些资源上授予的访问权限。

你可以在连接上添加一到五个规则集。如果多个规则集与令牌匹配，Docker 将授予它们的资源和作用域的并集。你的订阅还限制了你的组织可以拥有的连接数量。请参阅[连接限制](/security/authentication/oidc-connections/#connection-limits)。

## 主题声明

主题声明是 GitHub 颁发的 JWT ID 令牌中的 `sub` 字段。它将工作流的组织、存储库、分支、环境和相关详细信息编码为单个字符串。存储库、分支、标签、拉取请求或环境是该字符串的一部分，而不是单独的字段。

默认格式为：

```text
repo:<org>/<repo>:ref:refs/heads/<branch>
```

你可以使用通配符匹配存储库或分支：

| 模式                                        | 匹配                                              |
| :--------------------------------------------- | :--------------------------------------------------- |
| `repo:my-org/my-repo:ref:refs/heads/main`      | 仅特定存储库的 `main` 分支      |
| `repo:my-org/*`                                | 组织中的所有存储库                 |
| `repo:my-org/my-repo:ref:refs/heads/release-*` | 以 `release-` 开头的所有分支                |

> [!NOTE]
> 在 2026 年 7 月 15 日之后创建的 GitHub 存储库对默认主题声明使用不可变标识符。例如：
> `repo:octocat@123456/my-repo@456789:ref:refs/heads/main`。有关更多详细信息，请参阅 [GitHub 更改日志](https://github.blog/changelog/2026-04-23-immutable-subject-claims-for-github-actions-oidc-tokens/)。

有关完整的格式列表，请参阅 [GitHub 的 OpenID Connect 参考](https://docs.github.com/en/actions/reference/security/oidc)。

## 资源

资源是 Docker Hub 存储库或 Docker Build Cloud 构建器。匹配规则集上的作用域决定工作流可以对定义的资源执行什么操作。

- 存储库资源是你的组织中的 Docker Hub 存储库。
  **镜像拉取**和**镜像推送**适用于该存储库。**读取公共存储库**适用于公共存储库。
- Docker Build Cloud 资源使用 **Cloud Connect** 作用域，因此工作流可以连接并在 Docker Build Cloud 中构建。

存储库授权在所有匹配的规则集中合并。**镜像推送**包括拉取访问权限。精确存储库的**镜像拉取**授权不会限制也匹配该存储库的更广泛的**镜像推送**授权。删除每个匹配的推送授权以使访问仅限于拉取。

**读取公共存储库**授予跨 Docker Hub 命名空间的拉取访问权限。它不授予对私有存储库、自定义管理或组织设置的访问权限。特定于产品的要求（例如 DHI 订阅和变体资格）仍然适用。

### DHI 和 Scout 兼容性例外

为了保留现有集成，DHI 和 Docker Scout 保留了不完全受连接资源作用域限制的访问权限：

- 省略镜像授权或不选中**读取公共存储库**不会阻止经过身份验证的连接通过 `dhi.io` 拉取免费的 DHI 镜像和证明。这是对资源作用域模型的兼容性例外。
- 在连接的组织内，即使连接没有镜像授权，Docker Scout 也接受 `listEnabledRepos` 和 `listBlockedRepos` GraphQL 查询以及 `ingestImagePackages` 变更。这些查询列出为 Scout 启用或阻止的存储库，包括连接的存储库授权之外的名称。该变更将镜像的包清单写入 Scout。这些操作也仍然可以仅使用**镜像拉取**或 **Cloud Connect**，因此这些作用域不会使 Scout GraphQL API 只读。存储库过滤的镜像和漏洞查询仍然强制执行存储库访问，DHI 自定义更改仍然需要在适用的存储库上使用**镜像推送**。

**镜像推送**仍然控制注册表推送访问权限；Scout 行为不授予注册表推送权限。

## 规则集示例

以下示例是你可以调整的工作设置。它们不是详尽无遗的，也不是配置连接的唯一有效方式。当你决定如何分配五个规则集时使用它们。

从一个规则集开始。当不同的分支或权限需要独立更改时添加更多。每个示例本身就是一个完整的设置。

### 从 main 发布并使用 Build Cloud

当相同的工作流需要多个权限并且你想要一起更改这些权限时，使用一个规则集。

| 规则集名称 | 主题声明                                 | 资源和作用域                                                                               |
| :----------- | :-------------------------------------------- | :------------------------------------------------------------------------------------------------- |
| `main`       | `repo:octo-org/octo-repo:ref:refs/heads/main` | 存储库 `octo-org/octo-repo` 具有**镜像推送**，Docker Build Cloud 具有 **Cloud Connect** |

除非添加另一个规则集，否则其他分支将收到 `access denied`。

### release 分支和 main 的不同访问权限

当发布工作应该只拉取镜像，但 `main` 应该发布它时，拆分为两个规则集。然后，你可以在不编辑发布规则的情况下收紧发布访问权限。

| 规则集名称   | 主题声明                                      | 资源和作用域                                |
| :------------- | :------------------------------------------------- | :-------------------------------------------------- |
| `release-pull` | `repo:octo-org/octo-repo:ref:refs/heads/release-*` | 存储库 `octo-org/octo-repo` 具有**镜像拉取** |
| `main-push`    | `repo:octo-org/octo-repo:ref:refs/heads/main`      | 存储库 `octo-org/octo-repo` 具有**镜像推送** |

通过此设置：

- 名称以 `release-` 开头的分支可以拉取镜像。
- `main` 上的工作流可以发布镜像。
- 其他分支（例如 `feature-x`）将收到 `access denied`。

### 将广泛的读取规则与狭窄的推送规则结合

当 GitHub org 中的每个存储库都应该读取公共镜像，但只有一个存储库中的 `main` 应该发布时，使用两个重叠的规则集。

| 规则集名称 | 主题声明                                 | 资源和作用域                                   |
| :----------- | :-------------------------------------------- | :----------------------------------------------------- |
| `main-push`  | `repo:octo-org/octo-repo:ref:refs/heads/main` | 存储库 `octo-org/octo-repo` 具有**镜像推送**    |
| `org-read`   | `repo:octo-org/*`                             | 公共存储库具有**读取公共存储库** |

通过此设置：

- `main` 上的工作流匹配两个规则集，因此它可以发布镜像并读取公共存储库。
- `octo-org` 中任何其他分支或存储库上的工作流仅匹配 `org-read`，因此它可以读取公共存储库。
- 删除 `org-read` 会删除共享的读取权限，并保留发布规则不变。

## 下一步

- [OIDC 连接概览](/security/authentication/oidc-connections/)
- [创建或管理 OIDC 连接](/security/authentication/oidc-connections/create-manage)
- [OIDC 连接故障排除](/security/authentication/oidc-connections/troubleshoot)
