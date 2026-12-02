---
title: 扩展镜像标签
description: Docker 扩展标签
---

# 扩展镜像标签

扩展使用镜像标签提供附加信息，例如标题、描述、截图等。

然后，这些信息会显示为扩展的概述，以便用户可以选择安装它。

您可以在扩展的 `Dockerfile` 中定义[镜像标签](/reference/dockerfile#label)。

> [!IMPORTANT]
>
> 如果 `Dockerfile` 中缺少任何**必需的**标签，Docker Desktop 会将该扩展视为无效，并且不会在市场中列出它。


以下是您在构建扩展时可以或需要指定的标签列表：

| 标签                                       | 必需 | 描述                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | 示例                                                                                                                                                                                                                                                         |
| ------------------------------------------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `org.opencontainers.image.title`            | 是      | 镜像的人类可读标题（字符串）。这将显示在 Docker Desktop 的 UI 中。                                                                                                                                                                                                                                                                                                | my-extension                                                                                                                                                                                                                                                    |
| `org.opencontainers.image.description`      | 是      | 镜像中打包的软件的人类可读描述（字符串）                                                                                                                                                                                                                                                                                                             | This extension is cool.                                                                                                                                                                                                                                         |
| `org.opencontainers.image.vendor`           | 是      | 分发实体、组织或个人的名称。                                                                                                                                                                                                                                                                                                                         | Acme, Inc.                                                                                                                                                                                                                                                      |
| `com.docker.desktop.extension.api.version`  | 是      | 扩展兼容的 Docker Extension 管理器版本。必须遵循[语义化版本控制](https://semver.org/)。                                                                                                                                                                                                                             | 特定版本如 `0.1.0` 或约束表达式：`>= 0.1.0`，`>= 1.4.7, < 2.0`。对于您的第一个扩展，您可以使用 `docker extension version` 来了解 SDK API 版本，并指定 `>= <SDK_API_VERSION>`。                                   |
| `com.docker.desktop.extension.icon`         | 是      | 扩展图标（格式：.svg .png .jpg）                                                                                                                                                                                                                                                                                                                                                                                                                                           | `https://example.com/assets/image.svg`                                                                                                                                                                                                                          |
| `com.docker.extension.screenshots`          | 是      | 一个 JSON 数组，包含图像 URL 和向用户显示的替代文本（按照它们在元数据中出现的顺序）在扩展的详情页面中。**注意：** 建议的截图尺寸为 2400x1600 像素。                                                                                                                                                                               | `[{"alt":"alternative text for image 1",` `"url":"https://example.com/image1.png"},` `{"alt":"alternative text for image2",` `"url":"https://example.com/image2.jpg"}]`                                                                                         |
| `com.docker.extension.detailed-description` | 是      | 在详情对话框中显示的关于扩展的纯文本或 HTML 格式的附加信息。                                                                                                                                                                                                                                                                                                    | `My detailed description` 或 `<h1>My detailed description</h1>`                                                                                                                                                                                                 |
| `com.docker.extension.publisher-url`        | 是      | 在详情对话框中显示的发布者网站 URL。                                                                                                                                                                                                                                                                                                                           | `https://example.com`                                                                                                                                                                                                                                           |
| `com.docker.extension.additional-urls`      | 否       | 一个 JSON 数组，包含向用户显示的标题和附加 URL（按照它们在元数据中出现的顺序）在扩展的详情页面中。Docker 建议您显示以下适用的链接：文档、支持、服务条款和隐私政策链接。                                                                                                                      | `[{"title":"Documentation","url":"https://example.com/docs"},` `{"title":"Support","url":"https://example.com/bar/support"},` `{"title":"Terms of Service","url":"https://example.com/tos"},` `{"title":"Privacy policy","url":"https://example.com/privacy"}]` |
| `com.docker.extension.changelog`            | 是      | 纯文本或 HTML 格式的变更日志，仅包含当前版本的变更。                                                                                                                                                                                                                                                                                                   | `Extension changelog` 或 `<p>Extension changelog<ul>` `<li>New feature A</li>` `<li>Bug fix on feature B</li></ul></p>`                                                                                                                                         |
| `com.docker.extension.account-info`         | 否       | 用户是否需要注册到 SaaS 平台才能使用扩展的某些功能。                                                                                                                                                                                                                                                                                          | 如果需要，则为 `required`，否则留空。                                                                                                                                                                                                           |
| `com.docker.extension.categories`           | 否       | 您的扩展所属的市场类别列表：`ci-cd`、`container-orchestration`、`cloud-deployment`、`cloud-development`、`database`、`kubernetes`、`networking`、`image-registry`、`security`、`testing-tools`、`utility-tools`、`volumes`。如果您不指定此标签，用户在按类别筛选时将无法在扩展市场中找到您的扩展。在 2022 年 9 月 22 日之前发布到市场的扩展已由 Docker 自动分类。 | 如果有多个类别，以逗号分隔的值指定，例如：`kubernetes,security` 或单个值，例如 `kubernetes`。                                                                                                   |

> [!TIP]
>
> Docker Desktop 对提供的 HTML 内容应用 CSS 样式。您可以确保它正确渲染
> [在市场中](#preview-the-extension-in-the-marketplace)。建议您遵循
> [样式指南](/extensions/extensions-sdk/design/)。

## 在市场中预览扩展

您可以验证镜像标签是否按预期渲染。

当您创建并安装未发布的扩展时，您可以在市场的 **Managed** 选项卡中预览扩展。您可以查看扩展标签在列表和扩展详情页面中的呈现方式。

> 预览市场中已列出的扩展
>
> 当您安装市场中已发布的扩展的本地镜像时，例如使用标签 `latest`，您的本地镜像不会被检测为"未发布"。
>
> 您可以重新标记镜像，以便拥有未作为已发布扩展列出的不同镜像名称。
> 使用 `docker tag org/published-extension unpublished-extension`，然后使用 `docker extension install unpublished-extension`。
