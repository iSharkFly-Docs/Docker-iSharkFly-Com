---
untranslated: true
title: Codex
description: |-
  Use OpenAI Codex in Docker Sandboxes with API key authentication and YOLO
  mode configuration.
---

# Codex

This page describes local sandboxes. For cloud behavior and limitations, see
[Compare local and cloud sandboxes](/sandboxes/local-and-cloud).

Official documentation: [Codex CLI](https://developers.openai.com/codex/cli)

## Quick start

Create a sandbox and run Codex for a project directory:

```console
$ sbx run codex ~/my-project
```

`sbx run` defaults the workspace to the current directory:

```console
$ cd ~/my-project
$ sbx run codex
```

To create a [mountless sandbox](/sandboxes-cli/usage#choose-a-workspace), use
`sbx create` without a workspace path, then attach by name.

## Preserve conversations after sandbox removal

To keep Codex conversations when you remove and recreate a local sandbox,
add its session mixin when creating the sandbox. See
[Preserve Claude Code and Codex conversations](/sandboxes-cli/use-kits#preserve-claude-code-and-codex-conversations)
for commands and steps to resume a conversation.

## Authentication

To use your Docker inference credits, [launch with the inference kit](/sandboxes-cli/start#use-docker-inference).

For the default OpenAI models, `sbx run codex` prompts you to authenticate on
your host if you haven't stored an OpenAI credential. Authentication happens
before launching the sandbox, so credentials are never exposed inside it.

To set up authentication ahead of time, choose one of the following methods.

**OAuth**: Start the OAuth flow on your host with:

```console
$ sbx secret set openai --oauth
```

This opens a browser window for authentication and stores the resulting tokens
in your OS keychain. The OAuth flow runs on the host, not inside the sandbox,
so browser-based authentication works without any extra setup.

**API key**: Store your OpenAI API key using
[stored secrets](/sandboxes-cli/configuration/credentials/#store-a-secret):

```console
$ sbx secret set openai
```

See [Credentials](/sandboxes-cli/configuration/credentials/) for more details.

## Model selection

To use Codex with a local model or another inference provider, see
[Use local and hosted models](/sandboxes-cli/configuration/models).

## Configuration

Sandboxes don't pick up user-level configuration from your host, such as
`~/.codex`. Only project-level configuration in the working directory is
available inside the sandbox. See
[Why doesn't the sandbox use my user-level agent configuration?](/sandboxes-cli/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)
for workarounds.

### Default startup command

Without extra args, the sandbox runs:

```text
codex --dangerously-bypass-approvals-and-sandbox
```

To keep bypass mode when passing a prompt, lead with the flag:

```console
$ sbx run --name <sandbox-name> -- --dangerously-bypass-approvals-and-sandbox "fix the build"
```

For argument forwarding rules, see
[Pass arguments to an agent](/sandboxes-cli/usage#pass-arguments-to-an-agent).

## Base image

Template: `docker/sandbox-templates:codex`

See [Customize](/sandboxes/kits/) to pre-install tools or customize this
environment.
