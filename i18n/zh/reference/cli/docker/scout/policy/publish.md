---
title: docker scout policy publish
description: 将本地 Rego 策略打包到 OCI 包中并推送到注册表（实验性）
---

# docker scout policy publish

**描述：** 将本地 Rego 策略打包到 OCI 包中并推送到注册表（实验性）


**用法：** `docker scout policy publish [OPTIONS] REFERENCE`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在未来版本中完全删除。

## 描述

docker scout policy publish 命令将 Rego 策略打包到 OCI 策略包中并推送到注册表。然后可以使用 docker scout policy --policy-bundle REFERENCE 评估已发布的包。

当没有给出 --policy-file 或 --policy-dir 时，将发布内置的默认策略集。身份验证使用您现有的注册表凭据（首先运行 "docker login"）。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--policy-dir` |  | 要包含的本地 .rego 策略文件目录的路径（可重复） |
| `--policy-file` |  | 要包含的 .rego 策略文件的路径或 http(s) URL（可重复） |

## 示例

  发布内置的默认策略：
  $ docker scout policy publish registry.example.com/policies:latest[0m

  发布本地策略目录：
  $ docker scout policy publish --policy-dir ./rego registry.example.com/policies:latest[0m

  发布特定的策略文件：
  $ docker scout policy publish --policy-file fixable.rego --policy-file licenses.rego registry.example.com/policies:latest[0m
