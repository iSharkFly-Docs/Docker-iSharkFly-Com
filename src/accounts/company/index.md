---
title: Company accounts
description: Why a Docker company groups organizations, and what company owners administer.
---

# Company accounts

> **Subscription:** Business  
> **For:** Administrators

A company is where you configure sign-in and administration for multiple
Docker organizations.

> [!TIP]
>
> Organization owners with a Docker Business subscription can
> [create a company](/accounts/company/new-company) in
> [Docker Home](https://app.docker.com/).

## Company structure

A company sits above its organizations, giving company owners full
administrative access across every organization in the company.

The following diagram shows that hierarchy:

```mermaid [Company structure]
flowchart TB
  co(("Company owners")) -.->|"manage"| C
  subgraph C["Company"]
    direction TB
    subgraph O1["Organization A"]
      direction TB
      m1(("Members"))
      r1[("Repositories")]
    end
    subgraph O2["Organization B"]
      direction TB
      m2(("Members"))
      r2[("Repositories")]
    end
    O1 ~~~ O2
  end
  style C fill:#3b82f622,stroke:#3b82f6
```

## What a company lets you do

When you create a company, you can:

- Administer every organization in the company from one place.
- Configure single sign-on (SSO) and System for Cross-domain Identity
  Management (SCIM) once for every organization in the company.
- Verify your domains once at the company level instead of in each
  organization. When you turn on auto-provisioning for a domain, you
  choose which organization new users join.
- View members and invitations from every organization in one list, and
  export that list as a CSV.

You can assign up to 10 company owners. Company owners occupy a purchased
seat only when they are also members of an organization. A company owner
who is not an organization member does not occupy a seat.

## Next steps

Set up the company, then manage members and access from the pages below.

- [Set up a company](/accounts/company/new-company): Create a company, invite members, add organizations, and manage owners.
- [Manage your company](/accounts/company/manage): Change roles, remove users, and export a member list.
- [Configure SSO and SCIM](/security/authentication/single-sign-on/): Set up single sign-on and SCIM provisioning for your company.
- [Domain management](/security/provisioning/domain-management): Add and verify your company's domains.
- [FAQs](/faqs/accounts): Explore frequently asked questions about companies.
