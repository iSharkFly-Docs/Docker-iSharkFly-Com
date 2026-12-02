---
title: Webhooks
description: Docker Hub Webhooks
---

# Webhooks

您可以使用 webhook 在仓库中发生推送事件时在另一个服务中触发操作。Webhook 是发送到您在 Docker Hub 中定义的 URL 的 POST 请求。

## 前提条件

对于个人仓库，只有仓库所有者才能创建 webhook。协作者无法创建 webhook。

对于组织仓库，您必须是组织所有者或编辑者，或者是对仓库具有管理员权限的团队成员。有关更多详细信息，请参阅[组织团队](/docker-hub/repos/manage/access#organization-teams)。

要使用 Docker Hub API 创建 webhook，请使用以下之一进行身份验证:

- 具有删除权限的[个人访问令牌](/security/access-tokens/personal-access-tokens)
- 具有 `scope-webhook-edit` 范围或更高范围的[组织访问令牌](/security/access-tokens/organization-access-tokens)

## 创建 webhook

要创建 webhook:
1. 在您选择的仓库中，选择 **Webhooks** 选项卡。
2. 为 webhook 提供名称。
3. 提供目标 webhook URL。这是 webhook POST 请求传送到的位置。URL 必须是 255 个字符或更少。
4. 选择 **Create**。

## 查看 webhook 传送历史记录

要查看 webhook 的历史记录:
1. 将鼠标悬停在 **Current Webhooks section** 下的 webhook 上。
2. 选择 **Menu options** 图标。
3. 选择 **View History**。

然后您可以查看传送历史记录，以及传送 POST 请求是否成功。

## Webhook 有效负载示例

Webhook 有效负载具有以下 JSON 格式:

```json
{
  "callback_url": "https://registry.hub.docker.com/u/svendowideit/testhook/hook/2141b5bi5i5b02bec211i4eeih0242eg11000a/",
  "push_data": {
    "pushed_at": 1417566161,
    "pusher": "trustedbuilder",
    "tag": "latest"
  },
  "repository": {
    "comment_count": 0,
    "date_created": 1417494799,
    "description": "",
    "dockerfile": "#\n# BUILD\u0009\u0009docker build -t svendowideit/apt-cacher .\n# RUN\u0009\u0009docker run -d -p 3142:3142 -name apt-cacher-run apt-cacher\n#\n# and then you can run containers with:\n# \u0009\u0009docker run -t -i -rm -e http_proxy http://192.168.1.2:3142/ debian bash\n#\nFROM\u0009\u0009ubuntu\n\n\nVOLUME\u0009\u0009[/var/cache/apt-cacher-ng]\nRUN\u0009\u0009apt-get update ; apt-get install -yq apt-cacher-ng\n\nEXPOSE \u0009\u00093142\nCMD\u0009\u0009chmod 777 /var/cache/apt-cacher-ng ; /etc/init.d/apt-cacher-ng start ; tail -f /var/log/apt-cacher-ng/*\n",
    "full_description": "Docker Hub based automated build from a GitHub repo",
    "is_official": false,
    "is_private": true,
    "is_trusted": true,
    "name": "testhook",
    "namespace": "svendowideit",
    "owner": "svendowideit",
    "repo_name": "svendowideit/testhook",
    "repo_url": "https://registry.hub.docker.com/u/svendowideit/testhook/",
    "star_count": 0,
    "status": "Active"
  }
}
```

> [!NOTE]
>
> `callback_url` 字段是一个遗留字段，不再受支持。

镜像 [Docker Hardened Image](/dhi/) 仓库上的 Webhook 包括一个额外的 `dhi_metadata` 对象，描述推送构建中的漏洞和包更改。有关详细信息，请参阅[使用 webhook 自动同步](/dhi/how-to/mirror#automate-syncing-with-webhooks)。
