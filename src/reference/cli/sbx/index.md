---
title: sbx
description: Manage AI coding agent sandboxes.
---

# sbx

**Description:** Manage AI coding agent sandboxes.

**Usage:** `sbx COMMAND`

## Description

Docker Sandboxes creates isolated sandbox environments for AI agents, powered by Docker.

Run without a command to launch interactive mode, or pass a command for CLI usage.

## Commands

| Command | Description |
|---------|-------------|
| [`sbx attach`](/reference/cli/sbx/attach) | Attach to a cloud sandbox, starting it first if it is stopped |
| [`sbx completion`](/reference/cli/sbx/completion/) | Generate the autocompletion script for the specified shell |
| [`sbx cp`](/reference/cli/sbx/cp) | Copy files or directories between a sandbox and the host |
| [`sbx create`](/reference/cli/sbx/create) | Create a sandbox for an agent |
| [`sbx daemon`](/reference/cli/sbx/daemon/) | Manage sandboxd daemon |
| [`sbx df`](/reference/cli/sbx/df) | Show runtime disk usage |
| [`sbx diagnose`](/reference/cli/sbx/diagnose) | Diagnose common issues with your sbx installation |
| [`sbx env`](/reference/cli/sbx/env/) | **experimental** Manage sandboxes declaratively from an sbxenv.yaml file |
| [`sbx exec`](/reference/cli/sbx/exec) | Execute a command inside a sandbox |
| [`sbx inspect`](/reference/cli/sbx/inspect) | Show details for a sandbox |
| [`sbx kit`](/reference/cli/sbx/kit/) | **experimental** Manage kit artifacts |
| [`sbx login`](/reference/cli/sbx/login) | Sign in to Docker |
| [`sbx logout`](/reference/cli/sbx/logout) | Stop running local sandboxes and sign out of Docker |
| [`sbx ls`](/reference/cli/sbx/ls) | List sandboxes |
| [`sbx mcp`](/reference/cli/sbx/mcp/) | Manage MCP servers |
| [`sbx move`](/reference/cli/sbx/move) | Move a sandbox between local and cloud |
| [`sbx policy`](/reference/cli/sbx/policy/) | Manage sandbox policies |
| [`sbx port`](/reference/cli/sbx/port/) | Manage sandbox port publishing |
| [`sbx prune`](/reference/cli/sbx/prune) | Remove all stopped sandboxes |
| [`sbx reset`](/reference/cli/sbx/reset) | Reset all sandboxes and clean up state |
| [`sbx rm`](/reference/cli/sbx/rm) | Remove one or more sandboxes |
| [`sbx run`](/reference/cli/sbx/run) | Run an agent in a sandbox |
| [`sbx schedule`](/reference/cli/sbx/schedule/) | Manage scheduled cloud sandbox runs (cloud-only) |
| [`sbx secret`](/reference/cli/sbx/secret/) | Manage stored secrets |
| [`sbx settings`](/reference/cli/sbx/settings/) | Manage Docker Sandboxes settings |
| [`sbx setup`](/reference/cli/sbx/setup/) | **experimental** Detect host configuration and prepare Docker Sandboxes |
| [`sbx skills`](/reference/cli/sbx/skills/) | **experimental** Manage skills available in sandboxes |
| [`sbx stop`](/reference/cli/sbx/stop) | Stop one or more sandboxes without removing them |
| [`sbx template`](/reference/cli/sbx/template/) | Manage sandbox templates |
| [`sbx ttl`](/reference/cli/sbx/ttl) | Show or extend a cloud sandbox's TTL |
| [`sbx tui`](/reference/cli/sbx/tui) | Open the interactive TUI dashboard |
| [`sbx version`](/reference/cli/sbx/version) | Show Docker Sandboxes version information |
| [`sbx volume`](/reference/cli/sbx/volume/) | Manage persistent volumes (cloud-only) |

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |
| `--version` |  | Show version information |
