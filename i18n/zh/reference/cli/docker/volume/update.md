---
title: docker volume update
description: 更新卷（仅限集群卷）
---

# docker volume update

**描述：** 更新卷（仅限集群卷）

**用法：** `docker volume update [OPTIONS] [VOLUME]`

**编排器：** Swarm

## 描述

更新卷（仅限集群卷）

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--availability` | `active` | API 1.42+ **Swarm** 集群卷可用性（`active`、`pause`、`drain`） |
