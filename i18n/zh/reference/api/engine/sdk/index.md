---
title: 使用 Docker Engine SDK 进行开发
description: 了解如何使用 Docker Engine SDK 以您选择的语言自动化 Docker 任务
---

# 使用 Docker Engine SDK 进行开发

Docker 提供了一个用于与 Docker 守护进程交互的 API（称为 Docker Engine API），以及 Go 和 Python 的 SDK。这些 SDK 允许您高效地构建和扩展 Docker 应用程序和解决方案。如果 Go 或 Python 不适合您，您可以直接使用 Docker Engine API。

Docker Engine API 是一个 RESTful API，可以通过 HTTP 客户端访问，例如 `wget` 或 `curl`，或者大多数现代编程语言中包含的 HTTP 库。

## 安装 SDK

使用以下命令安装 Go 或 Python SDK。两个 SDK 都可以安装并共存。

### Go SDK

```console
$ go get github.com/moby/moby/client
```

客户端需要最新版本的 Go。运行 `go version` 并确保您正在运行当前支持的 Go 版本。

有关更多信息，请参阅 [Go 客户端参考](https://pkg.go.dev/github.com/moby/moby/client)。

### Python SDK

- 推荐：运行 `pip install docker`。

- 如果无法使用 `pip`：
  1.  [直接下载包](https://pypi.python.org/pypi/docker/)。
  2.  解压并切换到解压后的目录。
  3.  运行 `python setup.py install`。

有关更多信息，请参阅 [Docker Engine Python SDK 参考](https://docker-py.readthedocs.io/)。

> [!NOTE]
> Docker Desktop for Linux 用户
>
> Docker Desktop for Linux 使用每个用户的套接字，而不是系统范围的 `/var/run/docker.sock`。要在 Docker Desktop for Linux 中使用 Docker SDK，请设置 `DOCKER_HOST` 环境变量：
>
> ```bash
> export DOCKER_HOST=unix://$HOME/.docker/desktop/docker.sock
> ```
>
> 有关更多详细信息，请参阅 [Linux 常见问题](/desktop/troubleshoot-and-support/faqs/linuxfaqs#how-do-i-use-docker-sdks-with-docker-desktop-for-linux)。

## 查看 API 参考

您可以[查看最新版本的 API 参考](https://docs.docker.com/reference/api/engine/latest/)或[选择特定版本](/reference/api/engine/#api-version-matrix)。

## 版本化的 API 和 SDK

您应该使用的 Docker Engine API 版本取决于您的 Docker 守护进程和 Docker 客户端的版本。有关详细信息，请参阅 API 文档中的[版本化的 API 和 SDK](/reference/api/engine/#versioned-api-and-sdk) 部分。

## SDK 和 API 快速入门

使用以下指南选择要在代码中使用的 SDK 或 API 版本：

- 如果您正在开始一个新项目，请使用[最新版本](https://docs.docker.com/reference/api/engine/latest/)，但使用 API 版本协商或指定您正在使用的版本。这有助于防止意外情况。
- 如果您需要新功能，请更新代码以使用至少支持该功能的最低版本，并尽可能使用最新版本。
- 否则，继续使用代码已经在使用的版本。

例如，`docker run` 命令可以直接使用 Docker API 实现，或使用 Python 或 Go SDK。

<Tabs :tabs="[{label:'Go',value:'Go'},{label:'Python',value:'Python'},{label:'HTTP',value:'HTTP'}]">

<TabItem value="Go">

```go
package main

import (
	"context"
	"io"
	"os"

	"github.com/moby/moby/api/pkg/stdcopy"
	"github.com/moby/moby/api/types/container"
	"github.com/moby/moby/client"
)

func main() {
	ctx := context.Background()
	apiClient, err := client.New(client.FromEnv)
	if err != nil {
		panic(err)
	}
	defer apiClient.Close()

	reader, err := apiClient.ImagePull(ctx, "docker.io/library/alpine", client.ImagePullOptions{})
	if err != nil {
		panic(err)
	}
	io.Copy(os.Stdout, reader)

	resp, err := apiClient.ContainerCreate(ctx, client.ContainerCreateOptions{
		Image: "alpine",
		Config: &container.Config{
			Cmd: []string{"echo", "hello world"},
		},
	})
	if err != nil {
		panic(err)
	}

	if _, err := apiClient.ContainerStart(ctx, resp.ID, client.ContainerStartOptions{}); err != nil {
		panic(err)
	}

	wait := apiClient.ContainerWait(ctx, resp.ID, client.ContainerWaitOptions{})
	select {
	case err := <-wait.Error:
		if err != nil {
			panic(err)
		}
	case <-wait.Result:
	}

	out, err := apiClient.ContainerLogs(ctx, resp.ID, client.ContainerLogsOptions{ShowStdout: true})
	if err != nil {
		panic(err)
	}

	stdcopy.StdCopy(os.Stdout, os.Stderr, out)
}
```

</TabItem>

<TabItem value="Python">

```python
import docker
client = docker.from_env()
print(client.containers.run("alpine", ["echo", "hello", "world"]))
```

</TabItem>

<TabItem value="HTTP">

```console
$ curl --unix-socket /var/run/docker.sock -H "Content-Type: application/json" \
  -d '{"Image": "alpine", "Cmd": ["echo", "hello world"]}' \
  -X POST http://localhost/v1.57/containers/create
{"Id":"1c6594faf5","Warnings":null}

$ curl --unix-socket /var/run/docker.sock -X POST http://localhost/v1.57/containers/1c6594faf5/start

$ curl --unix-socket /var/run/docker.sock -X POST http://localhost/v1.57/containers/1c6594faf5/wait
{"StatusCode":0}

$ curl --unix-socket /var/run/docker.sock "http://localhost/v1.57/containers/1c6594faf5/logs?stdout=1"
hello world
```

使用 cURL 通过 Unix 套接字连接时，主机名并不重要。前面的示例使用 `localhost`，但任何主机名都可以。

> [!IMPORTANT]
>
> 前面的示例假设您使用的是 cURL 7.50.0 或更高版本。旧版本的 cURL 在使用套接字连接时使用[非标准 URL 表示法](https://github.com/moby/moby/issues/17960)。
>
> 如果您使用的是旧版本的 cURL，请改用 `http:/<API version>/`，例如：`http:/v1.57/containers/1c6594faf5/start`。

</TabItem>

</Tabs>

有关更多示例，请查看 [SDK 示例](/reference/api/engine/sdk/examples)。

## 非官方库

还有许多社区支持的库可用于其他语言。它们没有经过 Docker 测试，因此如果遇到任何问题，请向库维护人员提交。

| 语言       | 库                                                                           |
| :--------- | :--------------------------------------------------------------------------- |
| C          | [libdocker](https://github.com/danielsuo/libdocker)                          |
| C#         | [Docker.DotNet](https://github.com/testcontainers/Docker.DotNet)             |
| C++        | [lasote/docker_client](https://github.com/lasote/docker_client)              |
| Clojure    | [clj-docker-client](https://github.com/into-docker/clj-docker-client)        |
| Clojure    | [contajners](https://github.com/lispyclouds/contajners)                      |
| Dart       | [bwu_docker](https://github.com/bwu-dart/bwu_docker)                         |
| Erlang     | [erldocker](https://github.com/proger/erldocker)                             |
| Gradle     | [gradle-docker-plugin](https://github.com/gesellix/gradle-docker-plugin)     |
| Groovy     | [docker-client](https://github.com/gesellix/docker-client)                   |
| Haskell    | [docker-hs](https://github.com/denibertovic/docker-hs)                       |
| Java       | [docker-client](https://github.com/spotify/docker-client)                    |
| Java       | [docker-java](https://github.com/docker-java/docker-java)                    |
| Java       | [docker-java-api](https://github.com/amihaiemil/docker-java-api)             |
| Java       | [jocker](https://github.com/ndeloof/jocker)                                  |
| NodeJS     | [dockerode](https://github.com/apocas/dockerode)                             |
| NodeJS     | [harbor-master](https://github.com/arhea/harbor-master)                      |
| NodeJS     | [the-moby-effect](https://github.com/leonitousconforti/the-moby-effect)      |
| Perl       | [Eixo::Docker](https://github.com/alambike/eixo-docker)                      |
| PHP        | [Docker-PHP](https://github.com/docker-php/docker-php)                       |
| Ruby       | [docker-api](https://github.com/swipely/docker-api)                          |
| Rust       | [bollard](https://github.com/fussybeaver/bollard)                            |
| Rust       | [docker-rust](https://github.com/abh1nav/docker-rust)                        |
| Rust       | [shiplift](https://github.com/softprops/shiplift)                            |
| Scala      | [tugboat](https://github.com/softprops/tugboat)                              |
| Scala      | [reactive-docker](https://github.com/almoehi/reactive-docker)                |
| Swift      | [docker-client-swift](https://github.com/valeriomazzeo/docker-client-swift)  |
