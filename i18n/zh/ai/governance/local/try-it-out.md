---
title: 试用本地策略
description: 通过一个示例来允许和阻止网络目标以及针对单个沙盒的 HTTP 方法的本地策略。
---

# 试用本地策略

在此示例中，您将创建一个沙盒，为其允许和阻止目标，阻止 HTTP 方法，并查看发生了什么。它使用 `shell` 代理，因此您无需登录代理。

## 开始之前

[安装 Docker 沙盒](/ai/sandboxes/install)。

如果您的组织为您强制执行策略，某些步骤的行为会有所不同。有关更多详细信息，请参阅[组织策略与本地和工具包规则的关系](/ai/governance/organization/policies/#how-organization-policy-relates-to-local-and-kit-rules)。

## 步骤 1：创建沙盒

创建一个名为 `policy-demo` 的沙盒，使用当前目录作为其工作区：

```console
$ sbx create --name policy-demo shell .
```

如果您尚未选择网络[预设](/ai/governance/local/#start-from-a-preset)，`sbx` 会要求您选择一个。此示例适用于任何预设。

## 步骤 2：为此沙盒允许目标

添加一个仅适用于 `policy-demo` 的 `example.com` 允许规则：

```console
$ sbx policy allow network --sandbox policy-demo example.com
```

该规则不影响您的其他沙盒。列出您添加的适用于该沙盒的规则：

```console
$ sbx policy ls policy-demo --wide --created-via added
```

列表包括 `example.com` 规则，`APPLIES TO` 列中显示 `sandbox:policy-demo`。来自预设的规则未列出，因为 `--created-via added` 仅显示您添加的规则。有关更多详细信息，请参阅[检查策略状态和规则](/ai/governance/local/inspect)。

从沙盒内部访问目标：

```console
$ sbx exec policy-demo -- curl -sI https://example.com
```

有关更多详细信息，请参阅[管理本地网络规则](/ai/governance/local/network-rules)。

## 步骤 3：为此沙盒阻止目标

添加一个仅适用于 `policy-demo` 的 `registry.npmjs.org` 拒绝规则：

```console
$ sbx policy deny network --sandbox policy-demo registry.npmjs.org
```

检查目标：

```console
$ sbx policy check network --sandbox policy-demo registry.npmjs.org
```

检查报告 `Denied`。拒绝规则优先于允许规则，包括您的预设和工具包添加的规则。

## 步骤 4：为此沙盒阻止 HTTP 方法

HTTP 规则匹配主机上的方法和路径，而不是整个主机。使用 HTTP 规则允许或阻止特定的 API 请求，例如让代理从 API 读取而不让它写入。为 `policy-demo` 阻止到 `example.com` 的 `POST` 请求：

```console
$ sbx policy deny network --sandbox policy-demo example.com --method POST
```

从沙盒内部发送 `POST` 请求：

```console
$ sbx exec policy-demo -- curl -s -X POST https://example.com
```

响应以 `Blocked by local rule` 开头。其他方法仍然被允许。向同一目标发送 `GET` 请求：

```console
$ sbx exec policy-demo -- curl -s https://example.com
```

响应是 `example.com` 页面的 HTML。

`sbx policy check network` 报告的是主机的决策，而不是方法或路径，因此使用这样的请求来测试 HTTP 规则。有关更多详细信息，请参阅[允许或阻止 HTTP 方法和路径](/ai/governance/local/network-rules#allow-or-block-http-methods-and-paths)。

## 步骤 5：查看网络活动

查看沙盒的网络活动：

```console
$ sbx policy log policy-demo
```

有关更多详细信息，请参阅[测试和监控网络策略](/ai/governance/local/test-monitor)。

## 步骤 6：清理

删除沙盒：

```console
$ sbx rm policy-demo
```

删除沙盒也会删除限定于它的规则，因此您不需要删除在此示例中添加的规则。

## 后续步骤

- 在[本地策略](/ai/governance/local/)中了解预设、单个沙盒的规则和工具包规则如何组合。
- 在平衡和锁定预设下，在[响应审批请求](/ai/governance/local/approvals)中批准没有规则允许的目标。
- 参考[网络和 HTTP 规则语法](/ai/governance/reference/network-rules#http-method-and-path)。
