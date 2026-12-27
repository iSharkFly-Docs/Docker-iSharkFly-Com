---
untranslated: true
title: Connect T3 Code to a sandbox
description: Run T3 Code against a Docker Sandbox over SSH.
---

# Connect T3 Code to a sandbox

> **Availability:** GA  
> **Requires:** Docker Sandboxes 0.37.0 or later

These connection instructions use a local sandbox. For cloud SSH setup, see
[Connect with SSH](/sandboxes-cli/cloud/usage#connect-with-ssh).

T3 Code's SSH integration lets the desktop app drive coding agents inside a
sandbox. T3 Code has no dedicated Docker Sandboxes integration — it treats the
sandbox as an ordinary SSH host, connects to it, and starts a T3 server inside
that tunnels back to the app.

## Prerequisites

- [Model access](/sandboxes-cli/integrations/#set-up-model-access) for any coding agent you plan to run in the sandbox.
- SSH access set up. See [Editor and app integrations](/sandboxes-cli/integrations/#enable-ssh-access).
- T3 Code installed.

## Prepare the sandbox

Add the [`t3code` mixin](https://github.com/docker/sbx-kits-contrib/tree/v3/t3code)
when you create the sandbox to prepare it for T3 Code:

```console
$ sbx run claude --kit docker.io/sbx/t3code:latest --name demo
```

## Connect

Confirm that you can connect to the sandbox from a terminal:

```console
$ ssh demo.sbx
```

In T3 Code, add an SSH environment and enter the sandbox hostname, such as
`demo.sbx`, as the host. The `t3code` mixin provides the server inside the
sandbox.

Then add a new project, select the SSH environment from the list, and
[choose the mounted workspace](/sandboxes-cli/integrations/#select-the-workspace-folder) as the
project directory inside the sandbox.

## Troubleshoot `turn/setPermissionMode failed`

If your organization manages Claude Code with a policy file, a local T3 Code
thread can fail to start with `turn/setPermissionMode failed`. T3 Code's
default runtime mode is Full access, which maps to the Claude Agent SDK's
`bypassPermissions` mode. A managed policy that disables that mode rejects
the request.

On macOS, check whether this applies to you:

```console
$ cat "/Library/Application Support/ClaudeCode/managed-settings.json"
```

If `permissions.disableBypassPermissionsMode` is set to `disable`, switch T3
Code to a different runtime mode, such as Supervised, Auto-accept edits, or
Auto, then start a new thread. The permission mode is captured once when a
thread starts, so switching modes in an already-failing thread doesn't
recover it.

This restriction applies to the host running Claude Code, not to a sandbox.
A thread connected to a sandbox isn't subject to the host's managed policy,
so Full access works normally there.

## Related

- [Editor and app integrations](/sandboxes-cli/integrations/) — how SSH access works and how to
  set it up
