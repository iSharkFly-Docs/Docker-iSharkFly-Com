---
title: 杀毒软件和 Docker
description: 在 Docker 中使用杀毒软件的一般指南
---

# 杀毒软件和 Docker

当杀毒软件扫描 Docker 使用的文件时，这些文件可能会被锁定，从而导致 Docker 命令挂起。

减少这些问题的一种方法是将 Docker 数据目录（Linux 上的 `/var/lib/docker`、Windows Server 上的 `%ProgramData%\docker`，或 Mac 上的 `$HOME/Library/Containers/com.docker.docker/`）添加到杀毒软件的排除列表中。但是，这样做的代价是无法检测到 Docker 镜像、容器的可写层或卷中的病毒或恶意软件。如果你确实选择将 Docker 的数据目录从后台病毒扫描中排除，你可能希望安排一个定期任务，停止 Docker，扫描数据目录，然后重新启动 Docker。
