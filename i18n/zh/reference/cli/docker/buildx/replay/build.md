---
title: docker buildx replay build
description: 从出处和固定材料重建镜像
---

# docker buildx replay build

**描述：** 从出处和固定材料重建镜像

**用法：** `docker buildx replay build [OPTIONS] SUBJECT`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈,因为它们的功能或设计可能在版本之间发生变化而不发出警告,或者可能在未来版本中完全删除。

## 描述

`replay build` 从附加到现有主体的出处证明重建镜像。

重放模式控制如何解析源:

- `materials`(默认)将每个源固定到出处中记录的摘要。未记录的源或内容已更改的源将导致构建失败。
- `frontend` 重放记录的前端和选项,但再次解析源,因此结果可能与原始构建不同。

重放构建不添加新的出处或 SBOM 证明。不支持带有 `mode=delete` 的本地输出。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--dry-run` |  | 打印重放计划而不求解或导出 |
| `--format` | `pretty` | 格式化试运行输出 (`pretty` \| `json`) |
| `--load` |  | `--output=type=docker` 的简写 |
| `--network` |  | RUN 指令的网络模式 (`default` \| `none`;默认为原始构建的模式) |
| `-o`, `--output` |  | 输出目标 (格式: `type=local,dest=path`) |
| `--platform` |  | 要重放的主体的平台(默认为主体的唯一平台或构建器的默认平台) |
| `--progress` | `auto` | 设置进度输出类型 (`auto` \| `plain` \| `tty` \| `quiet` \| `rawjson`) |
| `--push` |  | `--output=type=registry,unpack=false` 的简写 |
| `--replay-mode` | `materials` | 重放模式 (`materials` \| `frontend`) |
| `--secret` |  | 向重放构建公开的密钥 (格式: `id=mysecret[,src=/local/secret]`) |
| `--ssh` |  | 要公开的 SSH 代理套接字或密钥 (格式: `default\|<id>[=<socket>\|<key>[,<key>]]`) |
| `-t`, `--tag` |  | 镜像标识符 (格式: `[registry/]repository[:tag]`) |

## 示例

### 重放注册表镜像并导出为 OCI tar

```console
docker buildx replay build docker-image://example.com/app@sha256:deadbeef \
  --output=type=oci,dest=replay.oci.tar
```

### 试运行重放以检查计划

```console
docker buildx replay build docker-image://example.com/app@sha256:deadbeef --dry-run --format=json | jq
```

试运行执行与真实重放相同的检查,因此无法重放的主体将在任何构建开始之前失败。
