---
untranslated: true
title: Configure Docker Sandboxes
description: Configure Docker Sandboxes settings, credentials, models, project
  environments, GPU passthrough, registry mirrors, and upstream proxies.
---

# Configure Docker Sandboxes

Configure credentials and how Docker Sandboxes run for a project, host, or
network environment. These settings control sandbox creation, authentication,
and connectivity. To change the tools and agent configuration inside a
sandbox, see [Customize](/sandboxes/kits/).

- [Settings](/sandboxes-cli/configuration/settings) lists host-level settings, environment variable
  equivalents, and commands to inspect and change values.
- [Credentials](/sandboxes-cli/configuration/credentials/) configures API keys, authentication
  credentials, and registry access for sandboxed agents.
- [Models](/sandboxes-cli/configuration/models) selects local models, hosted providers, or custom
  inference endpoints for sandboxed agents.
- [Environment files](/sandboxes-cli/configuration/environment-files) declare reusable project
  configuration in `sbxenv.yaml` for local or cloud sandboxes.
- [GPU passthrough](/sandboxes-cli/configuration/gpu-passthrough) configures a Linux host and sandbox for
  NVIDIA GPU workloads.
- [Registry mirror](/sandboxes-cli/configuration/registry-mirror) routes Docker Hub template, kit, and
  in-sandbox Docker image pulls through an organization's registry mirror.
- [Upstream proxy](/sandboxes-cli/configuration/upstream-proxy) routes sandbox and daemon traffic through
  an operating system or corporate proxy.
