---
title: 身份验证
description: Docker 扩展 OAuth 2.0 流程
---

# 身份验证

> [!NOTE]
>
> 本页假设你已经有一个身份提供者（IdP），例如 Google、Entra ID（以前称为 Azure AD）或 Okta，它处理身份验证过程并返回访问令牌。

了解如何让用户通过 Web 浏览器使用 OAuth 2.0 从你的扩展进行身份验证，并返回到你的扩展。

在 OAuth 2.0 中，术语"授权类型"是指应用程序获取访问令牌的方式。尽管 OAuth 2.0 定义了几种授权类型，但本页仅描述如何使用授权码授权类型从你的扩展授权用户。

## 授权码授权流程

授权码授权类型由机密和公共客户端使用，用于交换授权码以获取访问令牌。

在用户通过重定向 URL 返回到客户端后，应用程序从 URL 中获取授权码并使用它来请求访问令牌。

![OAuth 2.0 流程](/assets/extensions/extensions-sdk/guides/images/oauth.png)

上图显示：

- Docker 扩展要求用户授权访问他们的数据。
- 如果用户授予访问权限，扩展随后从服务提供商请求访问令牌，传递来自用户的访问授权和身份验证详细信息以识别客户端。
- 服务提供商随后验证这些详细信息并返回访问令牌。
- 扩展使用访问令牌向服务提供商请求用户数据。

### OAuth 2.0 术语

- Auth URL：API 提供商授权服务器的端点，用于检索授权码。
- Redirect URI：客户端应用程序的回调 URL，用于在授权后重定向。这必须在 API 提供商处注册。

一旦用户输入用户名和密码，他们就成功通过身份验证。

## 打开浏览器页面对用户进行身份验证

从扩展 UI，你可以提供一个按钮，当选中时，会在浏览器中打开一个新窗口来对用户进行身份验证。

使用 [ddClient.host.openExternal](/extensions/extensions-sdk/dev/api/dashboard#open-a-url) API 打开浏览器到授权 URL。例如：

```typescript
window.ddClient.openExternal("https://authorization-server.com/authorize?
  response_type=code
  &client_id=T70hJ3ls5VTYG8ylX3CZsfIu
  &redirect_uri=${REDIRECT_URI});
```

## 获取授权码和访问令牌

你可以通过将 `docker-desktop://dashboard/extension-tab?extensionId=awesome/my-extension` 列为你正在使用的 OAuth 应用程序中的 `redirect_uri`，并将授权码连接作为查询参数，从扩展 UI 获取授权码。然后，扩展 UI 代码将能够读取相应的代码查询参数。

> [!IMPORTANT]
>
> 使用此功能需要 Docker Desktop 中的扩展 SDK 0.3.3。你需要确保使用 [image labels](/extensions/extensions-sdk/extensions/labels) 中的 `com.docker.desktop.extension.api.version` 为你的扩展设置的所需 SDK 版本高于 0.3.3。

#### 授权

这一步是用户在浏览器中输入他们的凭据。授权完成后，用户被重定向回你的扩展用户界面，扩展 UI 代码可以使用作为 URL 中查询参数一部分的授权码。

#### 交换授权码

接下来，你交换授权码以获取访问令牌。

扩展必须向 OAuth 授权服务器发送 `POST` 请求，包含以下参数：

```text
POST https://authorization-server.com/token
&client_id=T70hJ3ls5VTYG8ylX3CZsfIu
&client_secret=YABbyHQShPeO1T3NDQZP8q5m3Jpb_UPNmIzqhLDCScSnRyVG
&redirect_uri=${REDIRECT_URI}
&code=N949tDLuf9ai_DaOKyuFBXStCNMQzuQbtC1QbvLv-AXqPJ_f
```

> [!NOTE]
>
> 在此示例中，客户端的凭据包含在 `POST` 查询参数中。OAuth 授权服务器可能要求凭据作为 HTTP Basic Authentication 标头发送，或可能支持不同的格式。有关详细信息，请参见你的 OAuth 提供商文档。

### 存储访问令牌

Docker Extensions SDK 不提供存储机密的特定机制。

强烈建议你使用外部存储源来存储访问令牌。

> [!NOTE]
>
> 用户界面本地存储在扩展之间是隔离的（一个扩展无法访问另一个扩展的本地存储），并且当用户卸载扩展时，每个扩展的本地存储都会被删除。

## 下一步

了解如何[发布和分发你的扩展](/extensions/extensions-sdk/extensions/)
