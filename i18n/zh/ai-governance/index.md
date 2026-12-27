---
untranslated: true
title: AI governance
description: Control network, filesystem, and MCP access for local sandboxes.
  Manage organization-wide policies and review audit logs.
---

# AI governance

Use AI governance to set access rules for local sandboxes across your
organization. Administrators can control which services agents can reach,
which host directories sandboxes can mount, and which MCP servers agents can use.
Developers can also set network rules for sandboxes on their own machines.

For how a kit, a developer's rules, and account policy affect a connection
in either environment, see [Outbound network access](/sandboxes/network-access).

## Explore the docs

- [Local policy](/ai-governance/local/): Control which network destinations sandboxes on your machine can reach.
- [Organization governance](/ai-governance/organization/): Manage sandbox policies, audit logs, and licenses for your organization.
- [Troubleshooting](/ai-governance/troubleshooting): Diagnose governance and policy issues.
- [CLI reference](/reference/cli/sbx/policy/): Find `sbx policy` commands and options for managing local sandbox network rules.

## Where the rules come from

### Local policy and kits

Start with a [local network preset](/ai-governance/local/#start-from-a-preset)
and inspect the rules supplied by your kits. If your organization enforces a
network policy, [inspect the active rules](/ai-governance/local/inspect) to see which
ones apply to your sandbox.

### Organization governance

If your organization has an
[AI Governance plan](/subscription-billing/plans/ai-governance),
administrators set rules centrally with
[organization governance](/ai-governance/organization/). Assign policies to licensed members and review access decisions in
[organization audit logs](/ai-governance/organization/audit/).

## Get started

If you're a developer, start with
[Try out local policy](/ai-governance/local/try-it-out), an example that allows and blocks
destinations for one sandbox.

If you're an administrator, start with
[Get started with organization governance](/ai-governance/organization/get-started) to set
up policies, audit logs, licenses, sign-in enforcement, and Docker Sandboxes
for your organization.
