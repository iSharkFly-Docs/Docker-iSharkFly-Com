---
title: "接口：Dialog"
description: Docker 扩展 API 参考
---

# 接口：Dialog

允许打开本地对话框。

**`自版本`**

0.2.3

## 方法

### showOpenDialog

▸ **showOpenDialog**(`dialogProperties`): `Promise`<[`OpenDialogResult`](/reference/api/extensions-sdk/OpenDialogResult)\>

显示本地打开对话框。允许您选择文件或文件夹。

```typescript
ddClient.desktopUI.dialog.showOpenDialog({properties: ['openFile']});
```

#### 参数

| 名称 | 类型 | 描述 |
| :------ | :------ | :------ |
| `dialogProperties` | `any` | 用于指定打开对话框行为的属性，详见 https://www.electronjs.org/docs/latest/api/dialog#dialogshowopendialogbrowserwindow-options。 |

#### 返回值

`Promise`<[`OpenDialogResult`](/reference/api/extensions-sdk/OpenDialogResult)\>
