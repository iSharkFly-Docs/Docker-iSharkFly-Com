---
title: "接口：BackendV0"
description: Docker 扩展 API 参考
---

# 接口：BackendV0

## 容器方法

### execInContainer

▸ **execInContainer**(`container`, `cmd`): `Promise`<[`ExecResultV0`](/reference/api/extensions-sdk/ExecResultV0)\>

在容器内执行命令。

```typescript
const output = await window.ddClient.backend.execInContainer(container, cmd);

console.log(output);
```

> [!WARNING]
>
> 此方法将在未来版本中移除。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `container` | `string` | - |
| `cmd` | `string` | 要执行的命令。 |

#### 返回值

`Promise`<[`ExecResultV0`](/reference/api/extensions-sdk/ExecResultV0)\>

___

## HTTP 方法

### get

▸ **get**(`url`): `Promise`<`unknown`\>

对后端服务执行 HTTP GET 请求。

```typescript
window.ddClient.backend
 .get("/some/service")
 .then((value: any) => console.log(value));
```

> [!WARNING]
>
> 此方法将在未来版本中移除。请使用 [get](/reference/api/extensions-sdk/HttpService#get) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `url` | `string` | 后端服务的 URL。 |

#### 返回值

`Promise`<`unknown`\>

___

### post

▸ **post**(`url`, `data`): `Promise`<`unknown`\>

对后端服务执行 HTTP POST 请求。

```typescript
window.ddClient.backend
 .post("/some/service", { ... })
 .then((value: any) => console.log(value));
```

> [!WARNING]
>
> 此方法将在未来版本中移除。请使用 [post](/reference/api/extensions-sdk/HttpService#post) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `url` | `string` | 后端服务的 URL。 |
| `data` | `any` | 请求主体。 |

#### 返回值

`Promise`<`unknown`\>

___

### put

▸ **put**(`url`, `data`): `Promise`<`unknown`\>

对后端服务执行 HTTP PUT 请求。

```typescript
window.ddClient.backend
 .put("/some/service", { ... })
 .then((value: any) => console.log(value));
```

> [!WARNING]
> 
> 此方法将在未来版本中移除。请使用 [put](/reference/api/extensions-sdk/HttpService#put) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `url` | `string` | 后端服务的 URL。 |
| `data` | `any` | 请求主体。 |

#### 返回值

`Promise`<`unknown`\>

___

### patch

▸ **patch**(`url`, `data`): `Promise`<`unknown`\>

对后端服务执行 HTTP PATCH 请求。

```typescript
window.ddClient.backend
 .patch("/some/service", { ... })
 .then((value: any) => console.log(value));
```

> [!WARNING]
>
> 此方法将在未来版本中移除。请使用 [patch](/reference/api/extensions-sdk/HttpService#patch) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `url` | `string` | 后端服务的 URL。 |
| `data` | `any` | 请求主体。 |

#### 返回值

`Promise`<`unknown`\>

___

### delete

▸ **delete**(`url`): `Promise`<`unknown`\>

对后端服务执行 HTTP DELETE 请求。

```typescript
window.ddClient.backend
 .delete("/some/service")
 .then((value: any) => console.log(value));
```

> [!WARNING]
>
> 此方法将在未来版本中移除。请使用 [delete](/reference/api/extensions-sdk/HttpService#delete) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `url` | `string` | 后端服务的 URL。 |

#### 返回值

`Promise`<`unknown`\>

___

### head

▸ **head**(`url`): `Promise`<`unknown`\>

对后端服务执行 HTTP HEAD 请求。

```typescript
window.ddClient.backend
 .head("/some/service")
 .then((value: any) => console.log(value));
```

> [!WARNING]
>
> 此方法将在未来版本中移除。请使用 [head](/reference/api/extensions-sdk/HttpService#head) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `url` | `string` | 后端服务的 URL。 |

#### 返回值

`Promise`<`unknown`\>

___

### request

▸ **request**(`config`): `Promise`<`unknown`\>

对后端服务执行 HTTP 请求。

```typescript
window.ddClient.backend
 .request({ url: "/url", method: "GET", headers: { 'header-key': 'header-value' }, data: { ... }})
 .then((value: any) => console.log(value));
```

> [!WARNING]
>
> 此方法将在未来版本中移除。请使用 [request](/reference/api/extensions-sdk/HttpService#request) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `config` | [`RequestConfigV0`](/reference/api/extensions-sdk/RequestConfigV0) | 后端服务的 URL。 |

#### 返回值

`Promise`<`unknown`\>

___

## VM 方法

### execInVMExtension

▸ **execInVMExtension**(`cmd`): `Promise`<[`ExecResultV0`](/reference/api/extensions-sdk/ExecResultV0)\>

在后端容器内执行命令。
如果您的扩展附带了应在后端容器内运行的其他二进制文件，可以使用 `execInVMExtension` 函数。

```typescript
const output = await window.ddClient.backend.execInVMExtension(
  `cliShippedInTheVm xxx`
);

console.log(output);
```

> [!WARNING]
>
> 此方法将在未来版本中移除。请使用 [exec](/reference/api/extensions-sdk/ExtensionCli#exec) 代替。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `cmd` | `string` | 要执行的命令。 |

#### 返回值

`Promise`<[`ExecResultV0`](/reference/api/extensions-sdk/ExecResultV0)\>

___

### spawnInVMExtension

▸ **spawnInVMExtension**(`cmd`, `args`, `callback`): `void`

返回从后端容器中执行的命令的流。

```typescript
window.ddClient.spawnInVMExtension(
  `cmd`,
  [`arg1`, `arg2`],
  (data: any, err: any) => {
    console.log(data.stdout, data.stderr);
    // 命令退出后，我们会获得状态码
    if (data.code) {
      console.log(data.code);
    }
  }
);
```

> [!WARNING]
>
> 此方法将在未来版本中移除。

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `cmd` | `string` | 要执行的命令。 |
| `args` | `string`[] | 要执行的命令的参数。 |
| `callback` | (`data`: `any`, `error`: `any`) => `void` | 用于监听命令输出数据和错误的回调函数。 |

#### 返回值

`void`
