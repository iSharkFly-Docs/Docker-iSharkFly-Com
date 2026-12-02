---
title: WorkdirRelativePath
description: 如果基础镜像发生变化,没有在构建中声明绝对工作目录的相对工作目录可能会产生意外结果
---

# WorkdirRelativePath

## 输出

```text
Relative workdir 'app/src' can have unexpected results if the base image changes
```

## 描述

在构建阶段指定 `WORKDIR` 时,您可以使用绝对路径,如 `/build`,或相对路径,如 `./build`。使用相对路径意味着工作目录相对于之前的工作目录。因此,如果您的基础镜像使用 `/usr/local/foo` 作为工作目录,并且您指定相对目录如 `WORKDIR build`,则有效的工作目录变为 `/usr/local/foo/build`。

`WorkdirRelativePath` 构建规则会警告您,如果您使用带有相对路径的 `WORKDIR` 而没有先在同一 Dockerfile 中指定绝对路径。
此规则的原理是,对于外部构建的基础镜像使用相对工作目录容易出错,因为工作目录可能会在上游更改而没有警告,导致您的构建目录层次结构完全不同。

> [!NOTE]
>
> `WORKDIR` 不执行 shell 扩展。以 `~` 或 `~username` 开头的路径被视为字面目录名,不会解析为用户的主目录。

## 示例

❌ 错误: 这假设基础镜像中的 `WORKDIR` 是 `/`
(如果上游发生变化,`web` 阶段就会出错)。

```dockerfile
FROM nginx AS web
WORKDIR usr/share/nginx/html
COPY public .
```

✅ 正确: 前导斜杠确保 `WORKDIR` 始终最终到达所需的路径。

```dockerfile
FROM nginx AS web
WORKDIR /usr/share/nginx/html
COPY public .
```
