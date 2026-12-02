---
title: Quick install Docker Engine
description: Install Docker Engine on Linux with the convenience script and run
  a test container.
---

# Quick install Docker Engine

Docker Engine runs containers on Linux without a desktop application. For a
Mac or Windows computer, use [Docker Desktop](/get-docker/desktop).

## Install

Use Docker's convenience script on a development or test machine running a
[supported Linux distribution](/engine/install/):

```console
$ curl -fsSL https://get.docker.com | sudo sh
```

The script installs Docker Engine and its dependencies. For production systems,
use the package repository instructions for your distribution instead.

## Check the installation

Run a test container:

```console
$ sudo docker run hello-world
```

The container prints a confirmation message when the installation works.

## Full installation instructions

- [**Install Docker Engine**](/engine/install/): Choose a Linux distribution for system requirements, package installation, version selection, and upgrades.

For details about the script, see
[Install using the convenience script](/engine/install/ubuntu#install-using-the-convenience-script).
