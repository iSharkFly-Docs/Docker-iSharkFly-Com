---
title: docker scout policy
description: 针对镜像评估本地 Rego 策略并显示结果（实验性）
---

# docker scout policy

**描述：** 针对镜像评估本地 Rego 策略并显示结果（实验性）


**用法：** `docker scout policy [IMAGE | REPO]`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在未来版本中完全删除。

## 描述

`docker scout policy` 命令针对镜像评估策略。
镜像分析将上传到 Docker Scout，在那里评估策略。

策略评估结果可能需要几分钟才能可用。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-e`, `--exit-code` |  | 如果策略不满足则返回退出代码 '2'，否则返回 '0' |
| `--only-policy` |  | 要评估的策略的逗号分隔列表 |
| `--org` |  | Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要评估策略的镜像平台 |
| `--policy-bundle` |  | 要评估的策略包的 OCI 引用（可重复） |
| `--policy-config` |  | 配置策略启用和输入的 JSON 文件的路径或 http(s) URL |
| `--policy-dir` |  | 本地 .rego 策略文件目录的路径（可重复） |
| `--policy-file` |  | .rego 策略文件的路径或 http(s) URL（可重复） |
| `--result-file` |  | 将每个评估策略的完整 Rego 评估结果（通过、违规、查询绑定和 OPA 指标）写入 JSON 文件（在迭代本地 --policy-file 策略时很有用） |

## 示例

### 针对镜像评估策略并显示结果

```console
$ docker scout policy dockerscoutpolicy/customers-api-service:0.0.1
```

### 针对特定组织的镜像评估策略

```console
$ docker scout policy dockerscoutpolicy/customers-api-service:0.0.1 --org dockerscoutpolicy
```

### 针对特定平台的镜像评估策略

```console
$ docker scout policy dockerscoutpolicy/customers-api-service:0.0.1 --platform linux/amd64
```

### 比较特定环境中仓库的策略结果

```console
$ docker scout policy dockerscoutpolicy/customers-api-service --to-env production
```

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker scout policy publish`](/reference/cli/docker/scout/policy/publish) | 将本地 Rego 策略打包到 OCI 包中并推送到注册表（实验性） |
