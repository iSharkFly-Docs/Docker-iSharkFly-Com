---
title: 响应审批请求
description: 在本地策略或组织策略下，批准或驳回需要您确认的沙盒网络请求。
---

# 响应审批请求

当沙盒尝试访问需要您批准的目标时，请求会被阻止，`sbx` 会记录一个审批请求。批准它以允许该沙盒访问该目标，或驳回它以保持目标被阻止。无论是本地策略还是组织策略要求审批，您的响应方式都是一样的。

在以下情况下，请求需要审批：

- 本地策略：在平衡或锁定[预设](/ai/governance/local/#start-from-a-preset)下，沙盒访问没有规则允许或拒绝的目标。在开放预设下，请求永远不会要求审批，因为开放允许每个目标。这仅在没有为您强制执行组织策略时适用。
- 组织策略：网络访问策略允许目标但需要先批准。有关更多详细信息，请参阅[需要审批的访问](/ai/governance/organization/policies/network#approval-required-access)。

匹配拒绝规则的请求会被阻止而不询问。

## 列出待处理的审批请求

当请求需要审批时，沙盒会收到一条命名目标的消息：

```plaintext
Approval required for api.example.com.

Review and respond with:
  sbx policy approval ls
```

列出等待响应的目标：

```console
$ sbx policy approval ls
APPROVAL                                              SANDBOX      TITLE                 DETAIL                                                                              OPTIONS
network:cWtN-4xUrNjxh4ouezcstgjrky6Rg57QfeRe3WEkyyY   my-sandbox   api.example.com:443   Protocol: TCP Resource type: domain approval required by policy "default network"   allow (Allow), dismiss (Dismiss)
```

每个条目命名目标、请求它的沙盒以及需要审批的原因。当组织策略为您强制执行时，该原因会命名策略（如上所示）。在本地策略下，原因是没有匹配的允许规则覆盖目标。匹配 HTTP 规则的请求还会显示方法和路径，例如 `GET api.example.com:443/v1/data`。

重复尝试会合并为单个条目，因此在循环中重试的沙盒会留下一个要回答的请求，而不是重复的队列。

要查看单个条目的详细信息，请将其 ID 传递给 `sbx policy approval inspect`：

```console
$ sbx policy approval inspect network:cWtN-4xUrNjxh4ouezcstgjrky6Rg57QfeRe3WEkyyY
```

## 批准或驳回请求

通过选择条目提供的选项之一进行响应：

```console
$ sbx policy approval respond network:cWtN-4xUrNjxh4ouezcstgjrky6Rg57QfeRe3WEkyyY --option allow
```

选择 `allow` 授予对该目标的访问权限。选择 `dismiss` 保持阻止，下次沙盒尝试访问该目标时会再次请求。

触发审批的请求不会等待您的回答。它被拒绝，批准目标会影响以后的请求。重试失败请求的代理会在下次尝试时获得新的访问权限。对于其他工具，请再次运行操作。

批准会记录一条规则，允许沙盒实际请求的目标，范围限定为请求的沙盒：

- 规则覆盖一个目标，而不是一个模式。允许带审批的 `*.example.com` 的策略会分别询问 `api.example.com` 和 `cdn.example.com`。
- 目标包括其端口，因此 `api.example.com:443` 和 `api.example.com:8443` 是分别批准的。
- 访问同一目标的另一个沙盒会再次询问。

当策略中的 [HTTP 规则](/ai/governance/reference/network-rules#http-method-and-path)匹配请求时，批准覆盖沙盒请求的方法和确切路径，而不是整个目标。同一主机上的 `GET /v1/data` 和 `POST /v1/data` 是分别批准的。方法或路径无法记录为规则的请求（例如带百分号编码的路径）会被阻止而没有要响应的条目。

## 查看和删除已批准的目标

已批准的目标保持允许状态，直到您删除规则。列出它们：

```console
$ sbx policy ls --wide --created-via approval
```

通过规则 ID 删除一个，与任何其他本地规则的方式相同：

```console
$ sbx policy rm network --sandbox my-sandbox --id <RULE_ID>
```

有关更多详细信息，请参阅[删除规则](/ai/governance/local/network-rules#remove-a-rule)。
