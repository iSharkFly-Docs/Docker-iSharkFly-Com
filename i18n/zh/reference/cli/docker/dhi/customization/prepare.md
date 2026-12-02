---
title: docker dhi customization prepare
description: 从 DHI 基础镜像标签准备新的自定义 YAML 文件
---

# docker dhi customization prepare

**描述：** 从 DHI 基础镜像标签准备新的自定义 YAML 文件

**用法：** `docker dhi customization prepare <dhi-repository> <tag>`

## 描述

通过从 Docker Hardened Images 获取标签详细信息来准备新的单个或批量自定义 YAML 文件。
这将创建一个可与 create 命令一起使用的脚手架 YAML 文件。

单个自定义 — 提供 DHI 源仓库和标签作为位置参数：
  docker dhi customization prepare golang 1.24-dev --destination myorg/dhi-golang

批量自定义 — 通过 stdin 传递 {destination, tag-definition-id} 对象的 JSON 数组：
  echo '[{"destination":"myorg/dhi-golang","tag-definition-id":"golang/alpine-3.23/1.24-dev"}]' \
    | docker dhi customization prepare --name my-custo

自定义从标签定义继承的值（环境变量、入口点、cmd、账户和工作目录）
以注释形式列出。省略或注释掉的字段将被继承；取消注释字段将覆盖继承的值：
  - environment、labels 和 annotations 按键覆盖；省略的键仍会被继承。
  - entrypoint 和 cmd 被您提供的列表完全替换。
  - accounts 按子键覆盖；users 或 groups 列表替换整个继承的列表。
批量自定义以相同的方式继承，每个目标与其自己的标签定义合并。

镜像脚手架将压缩设置为 ZSTD，这是推荐的默认值。这是可选的：删除该行以
保持压缩未设置，或将其更改为 GZIP。

文件和符号链接路径必须是绝对路径。

对于 Helm chart，chart 的每个引用都列在 variable_mappings 下，指向 dhi.io。
要将引用指向其他位置，请取消注释其 repository，以及 tag_definition_id（镜像
镜像的另一个标签定义）或 customization_id（自定义）。子 chart 只能指向
自定义或 dhi.io。不要更改变量名称。

自定义的名称在创建后无法更改：edit 会忽略与现有名称不同的名称。

脚手架被写入 stdout；如果需要，可以重定向到文件：
  docker dhi customization prepare golang 1.24-dev > customization.yaml

运行 'docker dhi customization list' 查看可用的源仓库，
或使用 shell 补全来发现仓库名称和标签。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--destination` |  | 目标仓库（例如 myorg/dhi-golang） |
| `-n`, `--name` |  | 自定义的名称 |
