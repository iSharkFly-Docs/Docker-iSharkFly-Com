---
title: docker buildx stop
description: 停止构建器实例
---

# docker buildx stop

**描述：** 停止构建器实例

**用法：** `docker buildx stop [NAME]`

## 描述

停止指定的或当前的构建器。这不会阻止 buildx build 重新启动构建器。stop 的实现取决于驱动程序。

## 示例

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。
