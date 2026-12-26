---
untranslated: true
title: Migrate a kit from v2 to v3
description: Use Docker's kit authoring skills to migrate a v2 sandbox kit to v3
  and test it in a separate sandbox.
---

# Migrate a kit from v2 to v3

> **Availability:** Early Access

If your kit's `spec.yaml` contains `schemaVersion: "2"`, it uses the v2 format.
Docker's `sbx/kit-skills` mixin gives your agent the
`migrate-kit-to-v3` skill to convert the kit's source files.

## Migrate the kit

From the directory that contains `spec.yaml`, run the following command to
start Claude Code with the migration skill. The `.` mounts that directory as
the agent's workspace.

```console
$ sbx run sbx/claude --kit sbx/kit-skills . -- "Migrate the v2 kit to v3"
```

To use Codex, replace `sbx/claude` with `sbx/codex`. If you already have a
sandbox for this workspace, add `--name kit-migration` before `.` to create
a separate sandbox with the skills installed.

Review the agent's changes against the original `spec.yaml`. Check that the
[v3 descriptor and Dockerfile](/sandboxes/kits/author/#how-the-files-work-together)
preserve the tools, startup commands, network access, and credentials your
kit needs.

## Test the migrated kit

Create a separate sandbox to [run the migrated kit](/sandboxes-cli/use-kits#run-a-kit).
Existing sandboxes keep their original kit configuration. If you use a
workload with mixins, migrate or replace every v2 component before testing.
All kits in the sandbox must use v3.

If you use an [environment file](/sandboxes-cli/configuration/environment-files#add-mixins-to-a-built-in-agent),
update its kit references and keep `schemaVersion: "1"`. The environment
file and the kits have separate version numbers.
