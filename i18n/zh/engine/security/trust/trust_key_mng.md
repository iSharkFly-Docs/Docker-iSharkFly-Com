---
title: 管理内容信任的密钥
description: 管理内容信任的密钥
---

# 管理内容信任的密钥

镜像标签的信任通过使用密钥来管理。Docker 的内容信任使用五种不同类型的密钥：

| 密钥        | 描述 |                                                                                                                                                                                                                         
|:-----------|:----------- |
| 根密钥（root key）   | 镜像标签内容信任的根。当启用内容信任时，您创建一次根密钥。也称为离线密钥，因为它应该保持离线状态。 |
| 目标密钥（targets）    | 此密钥允许您签署镜像标签，管理委托，包括委托密钥或允许的委托路径。也称为仓库密钥，因为此密钥决定可以将哪些标签签名到镜像仓库中。 |
| 快照密钥（snapshot）   | 此密钥签署当前的镜像标签集合，防止混合和匹配攻击。 |                                                                                                                                         
| 时间戳密钥（timestamp）  | 此密钥允许 Docker 镜像仓库具有新鲜度安全保证，而无需在客户端进行定期内容刷新。 |
| 委托密钥（delegation） | 委托密钥是可选的标记密钥，允许您将镜像标签的签名委托给其他发布者，而无需共享您的目标密钥。 |

当首次启用内容信任进行 `docker push` 时，会自动为镜像仓库生成根密钥、目标密钥、快照密钥和时间戳密钥：

- 根密钥和目标密钥在客户端本地生成并存储。

- 时间戳密钥和快照密钥在与 Docker 注册表一起部署的签名服务器中安全生成并存储。这些密钥在后端服务中生成，该服务不直接暴露在互联网上，并且在静止状态下加密。使用 Notary CLI [在本地管理您的快照密钥](https://github.com/theupdateframework/notary/blob/master/docs/advanced_usage.md#rotate-keys)。

委托密钥是可选的，不作为正常 `docker` 工作流程的一部分生成。它们需要[手动生成并添加到仓库](/engine/security/trust/trust_delegation#creating-delegation-keys)。

## 选择密码短语

您为根密钥和仓库密钥选择的密码短语应该是随机生成的，并存储在密码管理器中。拥有仓库密钥允许用户在仓库上签署镜像标签。密码短语用于在静止状态下加密您的密钥，并确保丢失的笔记本电脑或意外备份不会使私钥材料面临风险。

## 备份您的密钥

所有 Docker 信任密钥都使用您在创建时提供的密码短语进行加密存储。即便如此，您仍应注意备份它们的位置。良好的做法是创建两个加密的 USB 密钥。

> [!WARNING]
>
> 将密钥备份到安全的位置非常重要。
> 仓库密钥的丢失是可恢复的，但根密钥的丢失是不可恢复的。

Docker 客户端将密钥存储在 `~/.docker/trust/private` 目录中。在备份之前，您应该将它们打包到存档中：

```console
$ umask 077; tar -zcvf private_keys_backup.tar.gz ~/.docker/trust/private; umask 022
```

## 硬件存储和签名

Docker 内容信任可以使用 Yubikey 4 存储和签署根密钥。Yubikey 优先于文件系统中存储的密钥。当您使用内容信任初始化新仓库时，Docker Engine 会在本地查找根密钥。如果未找到密钥并且存在 Yubikey 4，Docker Engine 会在 Yubikey 4 中创建根密钥。有关更多详细信息，请参阅 [Notary 文档](https://github.com/theupdateframework/notary/blob/master/docs/advanced_usage.md#use-a-yubikey)。

在 Docker Engine 1.11 之前，此功能仅在实验分支中可用。

## 密钥丢失

> [!WARNING]
>
> 如果发布者丢失密钥，意味着失去了为相关仓库签署镜像的能力。如果您丢失了密钥，请发送电子邮件至 [Docker Hub 支持](mailto:hub-support@docker.com)。
> 再次提醒，根密钥的丢失是不可恢复的。

这种损失还需要在丢失之前使用此仓库的已签名标签的每个消费者进行手动干预。镜像消费者会收到以下错误消息，提示先前从受影响的仓库下载的内容：

```console
Warning: potential malicious behavior - trust data has insufficient signatures for remote repository docker.io/my/image: valid signatures did not meet threshold
```

要纠正这个问题，他们需要下载使用新密钥签名的新镜像标签。

## 相关信息

* [Docker 中的内容信任](/engine/security/trust/)
* [使用内容信任进行自动化](/engine/security/trust/trust_automation)
* [内容信任的委托](/engine/security/trust/trust_delegation)
* [在内容信任沙箱中操作](/engine/security/trust/trust_sandbox)
