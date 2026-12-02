---
title: Docker Engine
description: Find a comprehensive overview of Docker Engine, including how to
  install, storage details, networking, and more
---

# Docker Engine

Docker Engine is an open source containerization technology for building and
containerizing your applications. Docker Engine acts as a client-server
application with:

- A server with a long-running daemon process
  [`dockerd`](/reference/cli/dockerd).
- APIs which specify interfaces that programs can use to talk to and instruct
  the Docker daemon.
- A command line interface (CLI) client
  [`docker`](/reference/cli/docker/).

The CLI uses [Docker APIs](/reference/api/engine/) to control or interact with the Docker
daemon through scripting or direct CLI commands. Many other Docker applications
use the underlying API and CLI. The daemon creates and manages Docker objects,
such as images, containers, networks, and volumes.

## Explore the docs

- [Install Docker Engine](/engine/install/): Learn how to install the open source Docker Engine for your distribution.
- [Storage](https://docs.docker.com/storage): Use persistent data with Docker containers.
- [Networking](https://docs.docker.com/network): Manage network connections between containers.
- [Container logs](https://docs.docker.com/config/containers/logging/): Learn how to view and read container logs.
- [Prune](https://docs.docker.com/config/pruning): Tidy up unused resources.
- [Configure the daemon](https://docs.docker.com/config/daemon): Delve into the configuration options of the Docker daemon.
- [Rootless mode](/engine/security/rootless/): Run Docker without root privileges.
- [Deprecated features](/engine/deprecated): Find out what features of Docker Engine you should stop using.
- [Release notes](https://docs.docker.com/engine/release-notes): Read the release notes for the latest version.
- [CLI reference](/reference/cli/docker/): Find commands and options for managing images, containers, networks, and volumes.
- [Daemon reference](/reference/cli/dockerd): Find startup options and configuration settings for `dockerd`.

## Licensing

Commercial use of Docker Engine obtained via Docker Desktop
within larger enterprises (exceeding 250 employees OR with annual revenue surpassing
$10 million USD), requires a [paid subscription](https://www.docker.com/pricing?ref=Docs&refAction=DocsEngine).
Apache License, Version 2.0. See [LICENSE](https://github.com/moby/moby/blob/master/LICENSE) for the full license.
