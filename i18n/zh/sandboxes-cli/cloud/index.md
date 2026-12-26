---
untranslated: true
title: Cloud sandboxes
description: Use the sbx CLI to run agents in isolated microVMs on
  Docker-managed infrastructure. Manage cloud sandbox lifetimes, storage, and
  compute sizes.
---

# Cloud sandboxes

A cloud sandbox runs on Docker-managed infrastructure, so the agent can keep
working even when your computer is offline. Use the same CLI you use locally
and add `--cloud` to commands that support it. For example, list your cloud
sandboxes:

```console
$ sbx --cloud ls
```

Cloud and local sandboxes have separate state and different capabilities. A
cloud sandbox can't mount a host workspace or use host hardware, and its
secrets, network policy, ports, and lifecycle are managed in the cloud. See
[Local and cloud differences](/sandboxes/local-and-cloud) before adapting a local
workflow.

## Prerequisites

To use cloud sandboxes, you need:

- The [`sbx` CLI](/sandboxes-cli/install), version 0.45.0 or later
- An individual Docker account with an active
  [cloud sandbox subscription](/sandboxes-web/signup#activate-cloud-access)

This walkthrough uses a [pay-as-you-go compute size](/subscription-billing/plans/docker-sandboxes#sandbox-compute).

### Sign in from the CLI

Sign in with the same Docker account you used to subscribe:

```console
$ sbx login
```

For CI and other environments without a browser, sign in with a Docker
Personal Access Token (PAT) for the subscribed account:

```console
$ echo "$DOCKER_PAT" | sbx login --username <your-docker-id> --password-stdin
```

For PAT setup instructions, see [CI and headless use](/sandboxes-cli/workflows/automation).

Check cloud connectivity and account access:

```console
$ sbx --cloud diagnose
```

If the check reports that your account doesn't have access, follow
[Check account access](/sandboxes-web/signup#check-account-access).

## Get started

The pay-as-you-go sandbox in this walkthrough has a one-hour time limit.
To choose a different lifetime or timeout action, see
[Manage cloud sandbox lifetimes](/sandboxes-cli/cloud/lifetimes).

Create a Claude Code sandbox without attaching. Both examples allow GitHub
access so you can clone the public project in the next step.

- To use your Docker inference credits, create the sandbox with the inference kit:

  ```console
  $ sbx --cloud create --name cloud-project --allow-network github.com:443 --kit docker/inference claude
  ```

- With your own Anthropic API key, save the key in the cloud secret store:

  ```console
  $ sbx --cloud secret set anthropic
  $ sbx --cloud create --name cloud-project --allow-network github.com:443 claude
  ```

Cloud sandboxes don't accept a local workspace path. Clone the public
[Welcome to Docker repository](https://github.com/docker/welcome-to-docker)
inside the sandbox:

```console
$ sbx --cloud exec cloud-project git clone \
    https://github.com/docker/welcome-to-docker.git /home/agent/workspace/project
```

Attach to the agent:

```console
$ sbx --cloud attach cloud-project
```

Ask Claude to inspect `/home/agent/workspace/project` and write a description
of the application to `/home/agent/workspace/review.md`. When the file is ready,
press `Ctrl+\` to detach and leave the agent running.

Copy the result to your machine:

```console
$ sbx --cloud cp cloud-project:/home/agent/workspace/review.md ./review.md
```

Read the result, then remove the sandbox when you're finished:

```console
$ sbx --cloud rm cloud-project
```

Removal deletes files stored only in the sandbox. For your own projects, see
[Transfer files](/sandboxes-cli/cloud/usage#transfer-files) and
[Authenticate cloud agents](/sandboxes-cli/configuration/credentials/#store-a-secret) before cloning private repositories.

For step-by-step sharing, remote development, and local handoff workflows, see
[Docker Sandboxes guides](/sandboxes-web/guides/).

## Learn more

- [Sign up for Docker Sandboxes](/sandboxes-web/signup) covers plans and account access
- [Local and cloud differences](/sandboxes/local-and-cloud) compares the two execution
  environments
- [Use cloud sandboxes](/sandboxes-cli/cloud/usage) covers creation, files, ports, and lifecycle
- [Authenticate cloud agents](/sandboxes-cli/configuration/credentials/#store-a-secret) covers cloud-specific secrets,
  API keys, and OAuth
- [Manage cloud network policy](/sandboxes-cli/cloud/network-policy) covers account-level and
  sandbox-level network access
- [Move a sandbox](/sandboxes-cli/cloud/move) explains filesystem transfers between local and
  cloud environments
- [`sbx` CLI reference](/reference/cli/sbx/) lists commands and options
