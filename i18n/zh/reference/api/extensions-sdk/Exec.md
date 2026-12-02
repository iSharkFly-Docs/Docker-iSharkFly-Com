---
title: "接口：Exec"
description: Docker 扩展 API 参考
---

# 接口：Exec

## 可调用

### Exec

▸ **Exec**(`cmd`, `args`, `options?`): `Promise`<[`ExecResult`](/reference/api/extensions-sdk/ExecResult)\>

执行命令。

**`自版本`**

0.2.0

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `cmd` | `string` | 要执行的命令。 |
| `args` | `string`[] | 要执行的命令的参数。 |
| `options?` | [`ExecOptions`](/reference/api/extensions-sdk/ExecOptions) | 选项列表。 |

#### 返回值

`Promise`<[`ExecResult`](/reference/api/extensions-sdk/ExecResult)\>

命令完成后将解析的 Promise。

### Exec

▸ **Exec**(`cmd`, `args`, `options`): [`ExecProcess`](/reference/api/extensions-sdk/ExecProcess)

如果在 `options` 参数中指定了 `stream`，则流式传输命令的结果。

如果命令的输出过长或需要无限期地流式传输内容（例如容器日志），请指定 `stream`。

**`自版本`**

0.2.2

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `cmd` | `string` | 要执行的命令。 |
| `args` | `string`[] | 要执行的命令的参数。 |
| `options` | [`SpawnOptions`](/reference/api/extensions-sdk/SpawnOptions) | 选项列表。 |

#### 返回值

[`ExecProcess`](/reference/api/extensions-sdk/ExecProcess)

派生的进程。
