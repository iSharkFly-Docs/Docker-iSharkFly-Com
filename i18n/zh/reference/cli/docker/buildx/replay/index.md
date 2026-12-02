---
title: docker buildx replay
description: 从出处重放构建
---

# docker buildx replay

**描述：** 从出处重放构建

**用法：** `docker buildx replay`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈,因为它们的功能或设计可能在版本之间发生变化而不发出警告,或者可能在未来版本中完全删除。

## 描述

`buildx replay` 读取现有构建的 SLSA 出处证明,并使用记录的前端、选项和源摘要重现构建。重放在所选构建器上运行,需要 BuildKit v0.27 或更高版本。

主体接受三种形式:

- `docker-image://<ref>` 或裸引用 `<ref>` — 通过注册表解析。
- `oci-layout://<path>[:<tag>]` — 从本地 OCI 布局读取。
- 本地证明文件: in-toto 语句 (`.intoto.jsonl`)、未签名的 DSSE 信封、Sigstore 包或裸 SLSA 出处谓词。

在以下情况下可以重放构建:

- 其出处使用 `mode=max` 记录(`--provenance=mode=max` 或 `--attest=type=provenance,mode=max`)。`mode=min` 出处省略了重放所需的构建参数、密钥和 SSH;
- 其构建上下文是 Git 仓库或 HTTP(S) URL。使用本地目录、stdin、OCI 布局或其他 Bake 目标作为构建上下文的构建无法重放;
- 它没有使用 `--network=host`,除非向重放传递了不同的 `--network`;
- 记录的源仍然可用。

重放一次重建一个平台。对于多平台镜像,使用 `--platform` 选择平台。默认情况下,使用镜像的唯一平台或构建器的默认平台。

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker buildx replay build`](/reference/cli/docker/buildx/replay/build) | 从出处和固定材料重建镜像 |
