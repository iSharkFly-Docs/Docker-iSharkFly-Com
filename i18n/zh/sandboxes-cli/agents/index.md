---
untranslated: true
title: Supported agents
description: AI coding agents supported by Docker Sandboxes.
---

# Supported agents

Choose a [model source](/sandboxes/models) for your
coding agent, then follow its guide for setup and usage. Docker Sandboxes
supports the following workloads in local sandboxes:

- [Antigravity](/sandboxes-cli/agents/antigravity)
- [Claude Code](/sandboxes-cli/agents/claude-code)
- [Codex](/sandboxes-cli/agents/codex)
- [Copilot](/sandboxes-cli/agents/copilot)
- [Cursor](/sandboxes-cli/agents/cursor)
- [Devin](/sandboxes-cli/agents/devin)
- [Docker Agent](/sandboxes-cli/agents/docker-agent)
- [Droid](/sandboxes-cli/agents/droid)
- [Kiro](/sandboxes-cli/agents/kiro)
- [OpenCode](/sandboxes-cli/agents/opencode)
- [Shell](/sandboxes-cli/agents/shell) — agent-less sandbox for manual setup or testing

## What's included

The built-in sandboxes use Debian 13 Docker Hardened Images and run as a
non-root `agent` user with sudo access.
They include:

- Git and GitHub CLI (`gh`)
- Docker Engine, Docker CLI, Compose, and Buildx
- Common command-line tools, including curl, jq, ripgrep, make, and SSH

Language runtimes and package managers vary by workload. Some workloads also
include Python, pip, and uv. For full package lists and image configuration,
see each image's definition in the public
[DHI catalog](https://github.com/docker-hardened-images/catalog/tree/main/image).

Add the tools your project needs with
[mixins](/sandboxes-cli/use-kits#add-mixins) or install them inside the sandbox.

To pre-install tools or customize an agent's environment, see
[Customize](/sandboxes/kits/).
