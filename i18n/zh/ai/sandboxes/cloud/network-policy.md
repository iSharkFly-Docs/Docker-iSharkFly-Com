---
title: 管理云网络策略
description: 使用账户级和沙箱级允许和拒绝网络规则控制 Docker 云沙箱的出站连接。
---

# 管理云网络策略

云网络策略控制云沙箱的出站连接。使用 `sbx --cloud policy` 管理账户规则并检查沙箱网络访问。

> [!IMPORTANT]
>
> 为单个本地沙箱配置的规则不会复制到云沙箱。在创建时设置云沙箱规则，并使用连接检查和策略日志验证网络访问。

## 了解策略范围

您的 Docker 治理策略为云沙箱提供账户级网络规则。账户级 `sbx --cloud policy` 命令编辑登录用户的 Docker 治理策略，该策略也适用于本地沙箱。您也可以在 https://app.docker.com 管理此策略。组织账户策略无法使用 `sbx` 编辑。

在创建时使用 `--allow-network` 和 `--deny-network` 设置沙箱特定规则。CLI 会拒绝稍后使用 `--sandbox` 的编辑。代理和 kits 也可以声明它们需要的网络访问。匹配的拒绝规则在所有适用策略中优先于允许规则。

云命令会自动将旧版云网络策略迁移到 Docker 治理。如果 CLI 报告问题，请参阅[解决迁移问题](#resolve-migration-problems)。

为您的云沙箱定义预期的策略。创建后，检查配置的规则并[验证连接决策](#inspect-network-policy)。

## 初始化账户策略

将账户策略设置为 `allow-all`、`balanced` 或 `deny-all`：

```console
$ sbx --cloud policy init deny-all
```

默认值适用于您在 Docker 账户中的云沙箱。您可以在初始化后添加规则，或在创建沙箱时指定初始规则。设置 deny-all 且没有允许或拒绝规则会写入对每个目标的显式拒绝。

`balanced` 预设将 deny-all 设置为默认值，并为常见开发服务添加允许规则。

您可以再次运行 `init` 来更改默认值。现有的允许和拒绝规则保持不变。在选择另一个预设之前使用 `reset`。

## 添加网络规则

添加账户级例外：

```console
$ sbx --cloud policy allow network api.github.com:443
```

当同一目标同时匹配允许规则和拒绝规则时，拒绝规则优先。

云规则匹配网络目标。不支持 HTTP 方法和路径限制、`--protocol` 和本地治理配置文件。

您也可以在创建沙箱时添加初始规则：

```console
$ sbx --cloud create --name cloud-project \
    --allow-network api.github.com:443 \
    --deny-network example.com claude
```

## 检查网络策略

检查您的账户策略或沙箱配置的策略：

```console
$ sbx --cloud policy ls
$ sbx --cloud policy ls cloud-project
```

这些命令显示生效的策略。沙箱视图需要正在运行的沙箱。

要验证执行情况，从沙箱尝试连接，然后查看连接决策：

```console
$ sbx --cloud exec cloud-project curl -I https://api.github.com
$ sbx --cloud policy log cloud-project
```

这些记录描述云网络策略决策。它们不是 Docker AI 治理组织审计日志。

## 删除网络规则

通过其模式从允许或拒绝列表中删除账户规则：

```console
$ sbx --cloud policy rm network --resource api.github.com:443
```

重置账户策略：

```console
$ sbx --cloud policy reset
```

重置会将您的 Docker 治理网络规则替换为对每个主机的允许。沙箱特定策略保持不变。

该命令会要求确认并打印重置后服务器存储的默认值。在脚本中使用 `--force`。该命令不会重启本地守护进程。

## 解决迁移问题

如果策略命令报告迁移被阻止，请按照其警告解决冲突，然后再次运行该命令。例如，迁移可能被冲突的 Docker 治理规则或仍然依赖旧版策略的现有沙箱阻止。在 https://app.docker.com 管理 Docker 治理规则。

在迁移完成之前，云策略命令使用旧版策略存储。在该存储中，`policy reset` 删除自定义账户策略并返回平台默认值。
