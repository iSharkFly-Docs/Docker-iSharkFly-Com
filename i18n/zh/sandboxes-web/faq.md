---
untranslated: true
title: Docker Sandboxes web console FAQ
description: Find answers about the web console launcher, kit availability,
  network policies, and cloud data retention.
---

# Docker Sandboxes web console FAQ

For plans, account access, and team use, see the
[Docker Sandboxes FAQ](/sandboxes/faq).



You can run private Docker Hub kits using the Docker Sandboxes CLI. Launching
a kit from the console requires both the kit and its base image to be public.
The **Kits** page provides the CLI command to copy.

To access private GitHub repositories from inside a sandbox, use a
[GitHub credential](/sandboxes-web/secrets#github-credential).





The launcher remembers the policies you selected for your last launch in
this browser. When there are no saved selections, it selects your account's
**Always applied** policies. You can change optional selections before
launching. To change a required selection, update the policy on the
[Policies page](/sandboxes-web/policies).

Your kit can also grant network access. See [Outbound network access](/sandboxes/network-access)
for how the rules work together. If a service requires a credential,
[select its secret](/sandboxes-web/secrets) when you launch.





Service logs are kept for 31 days and raw telemetry for 12 months.





The snapshot saved when you pause a cloud sandbox is deleted after seven
days of non-use. Before leaving work you need to keep, [copy your files
out of the sandbox](/sandboxes-web/sandboxes#source-code-and-files).
