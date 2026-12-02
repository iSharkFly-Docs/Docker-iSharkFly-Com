---
title: GitHub Actions 缓存
description: 使用 GitHub Actions 缓存在 CI 中管理构建缓存
---

# GitHub Actions 缓存

> **可用性:** 实验性

GitHub Actions 缓存利用 [GitHub 提供的 Action 缓存](https://github.com/actions/cache)或其他支持 GitHub Actions 缓存协议的缓存服务。只要您的用例符合 [GitHub 设置的大小和使用限制](https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows#usage-limits-and-eviction-policy),这是在 GitHub Actions 工作流中推荐使用的缓存。

此缓存存储后端仅在启用 [containerd 镜像存储](/desktop/features/containerd)时才能与默认的 `docker` 驱动一起使用。如果未启用 containerd 镜像存储,请使用不同的驱动。有关更多信息,请参阅[构建驱动](/build/builders/drivers/)。

## 概要

```console
$ docker buildx build --push -t <registry>/<image> \
  --cache-to type=gha[,parameters...] \
  --cache-from type=gha[,parameters...] .
```

下表描述了可以传递给 `--cache-to` 和 `--cache-from` 的可用 CSV 参数。

| 名称           | 选项                    | 类型        | 默认值                                         | 描述                                                                 |
|----------------|-------------------------|-------------|------------------------------------------------|----------------------------------------------------------------------|
| `url`          | `cache-to`,`cache-from` | String      | `$ACTIONS_CACHE_URL` 或 `$ACTIONS_RESULTS_URL` | 缓存服务器 URL,请参阅[身份验证][1]和[版本][4]。                      |
| `url_v2`       | `cache-to`,`cache-from` | String      | `$ACTIONS_RESULTS_URL`                         | 缓存 v2 服务器 URL,请参阅[身份验证][1]。                             |
| `token`        | `cache-to`,`cache-from` | String      | `$ACTIONS_RUNTIME_TOKEN`                       | 访问令牌,请参阅[身份验证][1]。                                       |
| `scope`        | `cache-to`,`cache-from` | String      | `buildkit`                                     | 缓存对象所属的作用域,请参阅[作用域][2]。                              |
| `mode`         | `cache-to`              | `min`,`max` | `min`                                          | 要导出的缓存层,请参阅[缓存模式][3]。                                 |
| `ignore-error` | `cache-to`              | Boolean     | `false`                                        | 忽略因缓存导出失败而导致的错误。                                      |
| `timeout`      | `cache-to`,`cache-from` | String      | `10m`                                          | 导入或导出缓存在超时前的最大持续时间。                                |
| `repository`   | `cache-to`              | String      |                                                | 用于缓存存储的 GitHub 仓库。                                         |
| `ghtoken`      | `cache-to`              | String      |                                                | 访问 GitHub API 所需的 GitHub 令牌。                                 |
| `version`      | `cache-to`,`cache-from` | String      | 从缓存服务器 URL 推断                           | 选择 GitHub Actions 缓存版本,请参阅[版本][4]。                       |

[1]: #authentication
[2]: #scope
[3]: /build/cache/backends/#cache-mode
[4]: #version

## 身份验证

如果未指定 `url`、`url_v2` 或 `token` 参数,`gha` 缓存后端将回退到使用环境变量。如果您从内联步骤手动调用 `docker buildx` 命令,则必须手动公开这些变量。考虑使用 [`crazy-max/ghaction-github-runtime`](https://github.com/crazy-max/ghaction-github-runtime) GitHub Action 作为公开变量的辅助工具。

## 作用域

作用域是用于识别缓存对象的键。默认情况下,它设置为 `buildkit`。如果您构建多个镜像,每次构建都会覆盖前一个的缓存,只留下最终的缓存。

要为多个构建保留缓存,您可以使用特定名称指定此作用域属性。在以下示例中,缓存设置为镜像名称,以确保每个镜像都有自己的缓存:

```console
$ docker buildx build --push -t <registry>/<image> \
  --cache-to type=gha,url=...,token=...,scope=image \
  --cache-from type=gha,url=...,token=...,scope=image .
$ docker buildx build --push -t <registry>/<image2> \
  --cache-to type=gha,url=...,token=...,scope=image2 \
  --cache-from type=gha,url=...,token=...,scope=image2 .
```

GitHub 的[缓存访问限制](https://docs.github.com/en/actions/advanced-guides/caching-dependencies-to-speed-up-workflows#restrictions-for-accessing-a-cache)仍然适用。工作流只能访问当前分支、基础分支和默认分支的缓存。

缓存写入也取决于工作流的缓存访问权限。某些事件在默认分支上下文中接收只读访问权限。有关受影响的触发器以及如何配置缓存导入和导出,请参阅[缓存写入限制](/build/ci/github-actions/cache#cache-write-restrictions)。

## 版本

如果您显式设置 `version`,BuildKit 将使用该版本。否则,它会从缓存服务器 URL 中选择版本:

- 设置 `url_v2` 选择 v2。
- 否则,指向 v2 缓存服务(`results-receiver.actions.githubusercontent.com`)的 `url` 选择 v2,任何其他 `url` 选择 v1。

在工作流中,Buildx 从环境中填充未指定的 URL 参数。当您传递 `version=2` 时,或者当您省略 `version` 且 `$ACTIONS_CACHE_SERVICE_V2` 包含真值(如 `1` 或 `true`)时,它从 `$ACTIONS_RESULTS_URL` 设置 `url_v2`。当 `$ACTIONS_CACHE_URL` 未设置时,它从 `$ACTIONS_CACHE_URL` 设置 `url`,回退到 `$ACTIONS_RESULTS_URL`。

一次构建只使用一个 URL。使用 v2 时,BuildKit 使用 `url_v2`,当 `url_v2` 未设置时回退到 `url`。使用 v1 时,它使用 `url`。

### 使用 `docker/build-push-action`

使用 [`docker/build-push-action`](https://github.com/docker/build-push-action) 时,`url` 和 `token` 参数会自动填充。无需手动指定它们或包含任何其他变通方法。

例如:

```yaml
- name: Build and push
  uses: docker/build-push-action@v7
  with:
    context: .
    push: true
    tags: "<registry>/<image>:latest"
    cache-from: type=gha
    cache-to: type=gha,mode=max
```

## 避免 GitHub Actions 缓存 API 节流

GitHub 的[使用限制和驱逐策略](https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows#usage-limits-and-eviction-policy)会导致陈旧的缓存条目在一定时间后被删除。默认情况下,`gha` 缓存后端使用 GitHub Actions 缓存 API 来检查缓存条目的状态。

如果您在短时间内发出过多请求,GitHub Actions 缓存 API 会受到速率限制,这可能是由于使用 `gha` 缓存后端的构建期间的缓存查找而发生的。

```text
#31 exporting to GitHub Actions Cache
#31 preparing build cache for export
#31 preparing build cache for export 600.3s done
#31 ERROR: maximum timeout reached
------
 > exporting to GitHub Actions Cache:
------
ERROR: failed to solve: maximum timeout reached
make: *** [Makefile:35: release] Error 1
Error: Process completed with exit code 2.
```

要缓解此问题,您可以向 BuildKit 提供 GitHub 令牌。这使 BuildKit 能够利用标准的 GitHub API 来检查缓存键,从而减少对缓存 API 发出的请求数量。

要提供 GitHub 令牌,您可以使用 `ghtoken` 参数和 `repository` 参数来指定用于缓存存储的仓库。`ghtoken` 参数是具有 `repo` 作用域的 GitHub 令牌,这是访问 GitHub Actions 缓存 API 所必需的。

当您使用 `docker/build-push-action` action 进行构建时,`ghtoken` 参数会自动设置为 `secrets.GITHUB_TOKEN` 的值。您也可以使用 `github-token` 输入手动设置 `ghtoken` 参数,如以下示例所示:

```yaml
- name: Build and push
  uses: docker/build-push-action@v7
  with:
    context: .
    push: true
    tags: "<registry>/<image>:latest"
    cache-from: type=gha
    cache-to: type=gha,mode=max
    github-token: ${{ secrets.MY_CUSTOM_TOKEN }}
```

## 延伸阅读

有关缓存的介绍,请参阅 [Docker 构建缓存](/build/cache/)。

有关 `gha` 缓存后端的更多信息,请参阅 [BuildKit README](https://github.com/moby/buildkit#github-actions-cache-experimental)。

有关将 GitHub Actions 与 Docker 结合使用的更多信息,请参阅 [GitHub Actions 简介](/build/ci/github-actions/)。
