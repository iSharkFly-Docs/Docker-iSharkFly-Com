---
title: docker model package
description: 将模型打包为 Docker Model OCI 制品
---

# docker model package

**描述：** 将模型打包为 Docker Model OCI 制品

**用法：** `docker model package (--gguf <path> | --safetensors-dir <path> | --dduf <path> | --from <model>) [--license <path>...] [--mmproj <path>] [--context-size <tokens>] [--push] MODEL`

## 描述

将模型打包为 Docker Model OCI 制品。

模型源必须是以下之一：
  --gguf               一个 GGUF 文件（单个文件或分片模型的第一个分片）
  --safetensors-dir    包含 .safetensors 和配置文件的目录
  --dduf               一个 .dduf（Diffusers 统一格式）归档文件
  --from               现有的已打包模型引用

默认情况下，打包的制品会加载到本地 Model Runner 内容存储中。
使用 --push 将模型发布到注册表。

MODEL 指定目标模型引用（例如：myorg/llama3:8b）。
使用 --push 时，MODEL 必须是注册表限定的引用。

打包行为：

  GGUF
    --gguf 必须指向一个 .gguf 文件。
    对于分片模型，指向第一个分片。所有分片必须：
      • 位于同一目录中
      • 遵循索引命名约定（例如 model-00001-of-00015.gguf）
    所有分片会自动发现并一起打包。

  Safetensors
    --safetensors-dir 必须指向包含 .safetensors 文件
    和必需配置文件（例如模型配置、分词器文件）的目录。
    目录下的所有文件（包括嵌套子目录）会自动发现。
    每个文件作为单独的 OCI 层打包。

  DDUF
    --dduf 必须指向一个 .dduf 归档文件。

  重新打包
    --from 重新打包现有模型。您可以覆盖选定的属性
    如 --context-size 来创建原始模型的变体。

  多模态模型
    使用 --mmproj 包含多模态投影器文件。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--chat-template` |  | 聊天模板文件的绝对路径（必须是 Jinja 格式） |
| `--context-size` |  | 以 token 为单位的上下文大小 |
| `--dduf` |  | DDUF 归档文件的绝对路径（Diffusers 统一格式） |
| `--format` | `docker` | 输出制品格式："docker"（默认）或 "cncf"（CNCF ModelPack 规范） |
| `--from` |  | 要重新打包的现有模型引用 |
| `--gguf` |  | gguf 文件的绝对路径 |
| `-l`, `--license` |  | 许可证文件的绝对路径 |
| `--mmproj` |  | 多模态投影器文件的绝对路径 |
| `--push` |  | 推送到注册表（如未设置，模型将加载到 Model Runner 内容存储中） |
| `--safetensors-dir` |  | 包含 safetensors 文件和配置的目录的绝对路径 |
