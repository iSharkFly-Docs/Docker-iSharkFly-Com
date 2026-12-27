---
untranslated: true
title: Move a sandbox between local and cloud
description: See which files and tools move with your sandbox, what stays in the
  source environment, and how to continue work at the destination.
---

# Move a sandbox between local and cloud

You can take a sandbox you've set up on your computer to the cloud, or bring a
cloud sandbox back to your machine. A move captures a snapshot of the sandbox
filesystem and uses that snapshot to create another sandbox at the destination.
The original sandbox stays in place. Changes to either copy after the move
don't carry over to the other.

## What happens to the original sandbox?

Moving to the cloud stops the local sandbox. You can [reopen it by name](/sandboxes-cli/usage#start-stop-and-remove)
when you want to work locally again. After moving in the other direction,
check `sbx --cloud ls`. If the cloud sandbox is still running,
[stop it](/sandboxes-cli/cloud/usage#stop-or-remove-a-sandbox)
to avoid further pay-as-you-go compute charges.

## Which files move with you?

Tools you've installed and files you've saved on the sandbox filesystem travel
together. For example, if you cloned a repository inside the sandbox, the
snapshot includes the checkout and your uncommitted changes.

If you [mounted a directory from your computer](/sandboxes/workspaces#share-a-directory-from-your-computer), the
agent can edit the project, but the files stay on your computer when you
move the sandbox. The snapshot also excludes checkouts in local clone-mode
volumes and files on attached cloud volumes. To take those files with you,
push your changes to a Git remote or copy the files you need. See
[Keep your files](/sandboxes/lifecycle#keep-your-files) for options by storage type.

## Continue at the destination

Running processes and their memory don't transfer. Start a fresh agent
session at the destination to continue working with the files in the
snapshot. If the agent needs context to continue, save a note about the
remaining work on the sandbox filesystem before the move.

The destination uses its own [network policies](/sandboxes/network-access) and
[secret store](/sandboxes/credentials/storage#what-happens-when-you-move-a-sandbox). Set up any managed credentials your
agent needs there. If a tool wrote credentials to a file inside the sandbox,
remove that file before the move. The snapshot includes it like any other
file.

Use the [CLI move guide](/sandboxes-cli/cloud/move) for commands in
both directions, platform requirements, and details about the source sandbox
after the move. For a worked example, [continue local work in the cloud](/sandboxes-web/guides/local-handoff)
and retrieve the result from a cloud sandbox.
