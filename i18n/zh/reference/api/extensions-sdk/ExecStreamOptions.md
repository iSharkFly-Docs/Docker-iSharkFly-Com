---
title: "接口：ExecStreamOptions"
description: Docker 扩展 API 参考
---

# 接口：ExecStreamOptions

**`Since`**

0.2.2

## 属性

### onOutput

• `Optional` **onOutput**: (`data`: { `stdout`: `string` ; `stderr?`: `undefined`  } \| { `stdout?`: `undefined` ; `stderr`: `string`  }) => `void`

#### 类型声明

▸ (`data`): `void`

在接收到命令执行的输出时调用。
默认情况下，输出在任意边界处拆分为块。
如果您希望将输出拆分为完整的行，请将 `splitOutputLines` 设置为 true。
然后，每行都会调用一次回调。

**`Since`**

0.2.0

##### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `data` | `{ stdout: string; stderr?: undefined } \| { stdout?: undefined; stderr: string }` | 输出内容。可以包含 stdout 字符串或 stderr 字符串，一次一个。 |

##### 返回

`void`

___

### onError

• `Optional` **onError**: (`error`: `any`) => `void`

#### 类型声明

▸ (`error`): `void`

如果执行的命令出错，则调用以报告错误。

##### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `error` | `any` | 执行命令中发生的错误 |

##### 返回

`void`

___

### onClose

• `Optional` **onClose**: (`exitCode`: `number`) => `void`

#### 类型声明

▸ (`exitCode`): `void`

在进程退出时调用。

##### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `exitCode` | `number` | 进程退出码 |

##### 返回

`void`

___

### splitOutputLines

• `Optional` `Readonly` **splitOutputLines**: `boolean`

指定调用 `onOutput(data)` 的行为。默认情况下为原始输出，在任意位置拆分输出。如果设置为 true，则每行调用一次 `onOutput`。
