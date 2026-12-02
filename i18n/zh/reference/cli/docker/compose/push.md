---
title: docker compose push
description: 推送服务镜像
---

# docker compose push

**描述：** 推送服务镜像

**用法：** `docker compose push [OPTIONS] [SERVICE...]`

## 描述

将服务的镜像推送到各自的注册表/仓库。

假设如下：
- 您正在推送本地构建的镜像
- 您有权访问构建密钥

示例

```yaml
services:
  service1:
    build: .
    image: localhost:5000/yourimage  ## 推送到本地注册表

  service2:
    build: .
    image: your-dockerid/yourimage  ## 推送到 Docker Hub 上的您的仓库
```

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--ignore-missing` |  | 跳过本地不可用的镜像，而不是推送失败 |
| `--include-deps` |  | 也推送声明为依赖项的服务的镜像 |
| `-q`, `--quiet` |  | 推送时不打印进度信息 |
