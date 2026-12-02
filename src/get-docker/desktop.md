---
title: Quick install Docker Desktop
description: Install Docker Desktop on your computer, start it, and run a test container.
---

# Quick install Docker Desktop

Docker Desktop includes Docker Engine, the Docker CLI, Buildx, and Compose.
For a Linux server without a desktop environment, use
[Docker Engine](/get-docker/engine) instead.

## Download and install

<Tabs :tabs="[{label:'Mac',value:'Mac'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]">

<TabItem value="Mac">

1. Download Docker Desktop for [Apple silicon](https://desktop.docker.com/mac/main/arm64/Docker.dmg)
   or [Intel](https://desktop.docker.com/mac/main/amd64/Docker.dmg).
2. Open `Docker.dmg` and drag Docker to **Applications**.
3. Open **Docker** from **Applications** and accept the subscription agreement
   to start Docker Desktop.

See [Mac installation instructions](/desktop/setup/install/mac-install)
for system requirements, permissions, and installation options.

</TabItem>

<TabItem value="Windows">

1. Check the [Windows system requirements](/desktop/setup/install/windows-install#system-requirements).
2. Download the [installer for x86_64](https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe).
   For Arm devices, use the download in the
   [Windows installation instructions](/desktop/setup/install/windows-install).
3. Open the installer and follow the prompts. Restart Windows if prompted.
4. Open **Docker Desktop** from the **Start** menu and accept the subscription
   agreement.

The full instructions cover WSL 2 setup, supported Windows versions, and
installation options.

</TabItem>

<TabItem value="Linux">

Docker Desktop on Linux requires a desktop environment and KVM virtualization.
Choose your distribution for requirements and package installation steps:

- [Ubuntu](/desktop/setup/install/linux/ubuntu)
- [Debian](/desktop/setup/install/linux/debian)
- [Fedora](/desktop/setup/install/linux/fedora)

After installation, open **Docker Desktop** from your application menu.
See [Docker Desktop on Linux](/desktop/setup/install/linux/) for
supported platforms and virtualization setup.

</TabItem>

</Tabs>

> [!NOTE]
>
> Commercial use of Docker Desktop in larger enterprises (more than 250 employees
> or more than $10 million USD in annual revenue) requires a paid subscription.
> See [Docker Desktop licensing](/subscription-billing/desktop-license).

## Check the installation

With Docker Desktop running, open a terminal and run:

```console
$ docker version
$ docker run hello-world
```

The first command shows client and server versions. The second downloads a test
image and runs a container that prints a confirmation message.
