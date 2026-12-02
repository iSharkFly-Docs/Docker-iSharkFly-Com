---
title: 分页和过滤列表
description: 使用 SDK 的迭代器遍历列表的每一页，并使用过滤器和排序在服务器上缩小列表范围。
---

# 分页和过滤列表

列出资源而不会在页面边界丢失结果。SDK 集合迭代器为您请求每一页；收集将完整结果具体化到内存中。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)。对于大型账户，在项目到达时处理迭代器项目而不是全部收集。

## 遍历每个沙箱 {#1-walk-every-sandbox}

设置页面大小并迭代沙箱集合。示例为方便起见收集结果。页面大小控制每个请求，而不是返回资源的总数。

当直接使用单页方法时，不变地传递返回的下一页令牌，并保持过滤器、排序和页面大小稳定。当没有返回下一个令牌时停止，而不是当页面包含的项目少于请求的数量时。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.all({ pageSize }).collect();
```

<details>
<summary>完整 TypeScript 示例：pagination/walk.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function walkSandboxes(client: Sandboxes, pageSize: number) {
  return client.all({ pageSize }).collect();
}
```

</details>

</TabItem>

</Tabs>

## 过滤和排序结果 {#2-filter-and-order-the-result}

传递集合支持的过滤器和排序。示例使用镜像；选择如 `status=completed` 的过滤器以选择就绪的镜像。

过滤器是由服务解释的字符串。使用该列表方法文档中的字段名称和运算符，而不是语言对象的属性名称。无效的过滤器应该被修复，而不是静默删除并作为未过滤列表重试。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.images.all({ filter, orderBy }).collect();
```

<details>
<summary>完整 TypeScript 示例：pagination/filter.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function filterImages(
  client: Sandboxes,
  filter: string,
  orderBy: string,
) {
  return client.images.all({ filter, orderBy }).collect();
}
```

</details>

</TabItem>

</Tabs>
