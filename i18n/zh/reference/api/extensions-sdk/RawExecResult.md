---
title: "接口：RawExecResult"
description: Docker 扩展 API 参考
---

# 接口：RawExecResult

**`起始版本`**

0.2.0

## 层次结构

- **`RawExecResult`**

  ↳ [`ExecResult`](/reference/api/extensions-sdk/ExecResult)

## 属性

### cmd

• `Optional` `Readonly` **cmd**: `string`

___

### killed

• `Optional` `Readonly` **killed**: `boolean`

___

### signal

• `Optional` `Readonly` **signal**: `string`

___

### code

• `Optional` `Readonly` **code**: `number`

___

### stdout

• `Readonly` **stdout**: `string`

___

### stderr

• `Readonly` **stderr**: `string`
