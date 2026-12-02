---
title: "接口：ExecResult"
description: Docker 扩展 API 参考
---

# 接口：ExecResult

**`自版本`**

0.2.0

## 层次结构

- [`RawExecResult`](/reference/api/extensions-sdk/RawExecResult)

  ↳ **`ExecResult`**

## 方法

### lines

▸ **lines**(): `string`[]

分割输出行。

#### 返回值

`string`[]

行列表。

___

### parseJsonLines

▸ **parseJsonLines**(): `any`[]

将每个输出行解析为 JSON 对象。

#### 返回值

`any`[]

行列表，其中每行都是一个 JSON 对象。

___

### parseJsonObject

▸ **parseJsonObject**(): `any`

解析格式良好的 JSON 输出。

#### 返回值

`any`

JSON 对象。

## 属性

### cmd

• `Optional` `Readonly` **cmd**: `string`

#### 继承自

[RawExecResult](/reference/api/extensions-sdk/RawExecResult).[cmd](/reference/api/extensions-sdk/RawExecResult#cmd)

___

### killed

• `Optional` `Readonly` **killed**: `boolean`

#### 继承自

[RawExecResult](/reference/api/extensions-sdk/RawExecResult).[killed](/reference/api/extensions-sdk/RawExecResult#killed)

___

### signal

• `Optional` `Readonly` **signal**: `string`

#### 继承自

[RawExecResult](/reference/api/extensions-sdk/RawExecResult).[signal](/reference/api/extensions-sdk/RawExecResult#signal)

___

### code

• `Optional` `Readonly` **code**: `number`

#### 继承自

[RawExecResult](/reference/api/extensions-sdk/RawExecResult).[code](/reference/api/extensions-sdk/RawExecResult#code)

___

### stdout

• `Readonly` **stdout**: `string`

#### 继承自

[RawExecResult](/reference/api/extensions-sdk/RawExecResult).[stdout](/reference/api/extensions-sdk/RawExecResult#stdout)

___

### stderr

• `Readonly` **stderr**: `string`

#### 继承自

[RawExecResult](/reference/api/extensions-sdk/RawExecResult).[stderr](/reference/api/extensions-sdk/RawExecResult#stderr)
