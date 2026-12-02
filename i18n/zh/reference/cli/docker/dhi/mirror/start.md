---
title: docker dhi mirror start
description: 开始镜像 Docker 加固镜像
---

# docker dhi mirror start

**描述：** 开始镜像 Docker 加固镜像

**用法：** `docker dhi mirror start`

## 描述

开始将一个或多个 Docker 加固镜像镜像到您组织的镜像仓库。

仓库映射以参数形式指定。支持以下格式：

  source                  仅指定源仓库；目标将自动生成为
                          &lt;org>/dhi-&lt;source-name>
  source,destination      源和目标；如果省略目标命名空间，则从配置中填充
  ns/source,ns/dest       完全限定的源和目标

未指定源命名空间时，默认为 "dhi"。
未指定目标命名空间时，默认为已配置的组织（--org 或配置）。

注意：镜像仓库不会自动授予组织中每个成员访问权限。
对目标仓库没有访问权限的成员需要适当的团队仓库权限，
这些权限可以在 Docker Hub 中设置。

示例：
  docker dhi mirror start --org myorg dhi/golang,myorg/dhi-golang dhi/node,myorg/dhi-node
  docker dhi mirror start --org myorg golang,dhi-golang node,dhi-node
  docker dhi mirror start --org myorg golang node

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--dependencies` |  | 镜像所有现有的依赖项 |
| `--json` |  | 以 JSON 格式输出 |
