---
title: 访问管理
description: 了解如何管理 Docker Hub 上仓库的访问权限。
---

# 访问管理

本主题介绍了用于管理仓库访问权限的可用功能。这包括可见性、协作者、角色、团队和组织访问令牌。

## 仓库可见性

最基本的仓库访问权限通过可见性来控制。仓库的可见性可以是公开或私有。

对于公开可见性，仓库会出现在 Docker Hub 搜索结果中，并且可以被所有人拉取。要管理对公开个人仓库的推送访问权限，可以使用协作者。要管理对公开组织仓库的推送访问权限，可以使用角色、团队或组织访问令牌。

对于私有可见性，仓库不会出现在 Docker Hub 搜索结果中，只有被授予权限的人才能访问。要管理对私有个人仓库的推送和拉取访问权限,可以使用协作者。要管理对私有组织仓库的推送和拉取访问权限,可以使用角色、团队或组织访问令牌。

### 更改仓库可见性

在 Docker Hub 中创建仓库时，可以设置仓库的可见性。此外，还可以在个人仓库设置中设置创建仓库时的默认可见性。以下描述了如何在仓库创建后更改可见性。

要更改仓库可见性:

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub** > **Repositories**。
3. 选择一个仓库。

   仓库的 **General** 页面出现。

4. 选择 **Settings** 选项卡。
5. 在 **Visibility settings** 下，选择以下选项之一:

   - **Make public**: 仓库会出现在 Docker Hub 搜索结果中，并且可以被所有人拉取。
   - **Make private**: 仓库不会出现在 Docker Hub 搜索结果中，只有您和协作者才能访问。此外，如果仓库位于组织的命名空间中，则具有适用角色或权限的人可以访问该仓库。

6. 输入仓库的名称以验证更改。
7. 选择 **Make public** 或 **Make private**。

## 协作者

协作者是您想要授予个人仓库的 `push` 和 `pull` 访问权限的人。协作者无法执行任何管理任务，例如删除仓库或将其可见性从私有更改为公开。此外，协作者也不能添加其他协作者。

只有个人仓库可以使用协作者。您可以向公开仓库添加无限数量的协作者，Docker Pro 账户可以向私有仓库添加最多 1 个协作者。

组织仓库不能使用协作者，但可以使用成员角色、团队或组织访问令牌来管理访问权限。

### 管理协作者

1. 登录到 [Docker Hub](https://hub.docker.com)。

2. 选择 **My Hub** > **Repositories**。

   您的仓库列表出现。

3. 选择一个仓库。

   仓库的 **General** 页面出现。

4. 选择 **Collaborators** 选项卡。

5. 根据 Docker 用户名添加或删除协作者。

您可以从仓库的 **Settings** 页面选择协作者并管理他们对私有仓库的访问权限。

## 组织角色

组织可以为个人使用角色，为他们在组织中赋予不同的权限。有关更多详细信息，请参阅[角色和权限](/security/roles-and-permissions/)。

## 组织团队

组织可以使用团队。团队可以被分配精细的仓库访问权限。

### 配置团队仓库权限

在配置仓库权限之前，必须先创建团队。有关更多详细信息，请参阅[创建和管理团队](/accounts/organization/manage/manage-a-team)。

要配置团队仓库权限:

1. 登录到 [Docker Hub](https://hub.docker.com)。

2. 选择 **My Hub** > **Repositories**。

   您的仓库列表出现。

3. 选择一个仓库。

   仓库的 **General** 页面出现。

4. 选择 **Permissions** 选项卡。

5. 添加、修改或删除团队的仓库权限。

   - 添加: 指定 **Team**，选择 **Permission**，然后选择 **Add**。
   - 修改: 在团队旁边指定新的权限。
   - 删除: 选择团队旁边的 **Remove permission** 图标。

## 组织访问令牌 (OATs)

组织可以使用 OAT。OAT 允许您为令牌分配精细的仓库访问权限。有关更多详细信息，请参阅[组织访问令牌](/security/access-tokens/organization-access-tokens)。

## 门控分发

> **可用性:** 早期访问

门控分发允许发布者安全地与外部客户或合作伙伴共享私有容器镜像，而无需给予他们完整的组织访问权限或对您的团队、协作者或其他仓库的可见性。内容保留在私有仓库中，外部用户可以从中拉取，而无需添加到您的内部组织中。

此功能非常适合希望控制谁可以拉取特定镜像的商业软件发布者，同时在内部用户和外部消费者之间保持清晰的分离。

如果您对门控分发感兴趣，请联系 <a
href="https://www.docker.com/pricing/contact-sales/"
id="dkr_docs_cs_hub_gated_distribution" class="link" rel="noopener">Docker 销售团队</a>了解更多信息。

### 分发者成员

当您邀请用户加入具有门控分发权限的组织时，您需要为他们分配一个角色来确定其访问级别。对于门控分发，外部用户被邀请为您创建的特定团队中的**分发者成员**。此角色仅授予对分配给该团队的仓库的只读访问权限，对您组织中的其他内容没有任何权限。有关其他角色的访问权限详细信息，请参阅[角色和权限](/security/roles-and-permissions/)。

分发者成员无法看到其团队或组织中的其他成员，也无法看到除其团队已被授予访问权限之外的任何仓库。这种隔离使该角色适合向外部用户、合作伙伴或客户分发门控镜像，而不会暴露内部协作者、团队或仓库。

由于分发者成员会消耗为该角色分配的许可证，请考虑为门控分发配置单独的组织，而不是将分发者成员添加到您的主组织。这可以防止普通成员无意中消耗为外部分发预留的许可证。

### 通过 API 邀请分发者成员

分发者成员只能使用 Docker Hub API 进行邀请。此角色不支持基于 UI 的邀请。

要邀请分发者成员:

1. 使用[身份验证 API](https://docs.docker.com/reference/api/hub/latest/operations/AuthCreateAccessToken/)为您的 Docker Hub 账户生成一个 bearer 令牌。此令牌授权您用于发送邀请的 API 请求。将 `myusername` 和 `dckr_pat_...` 替换为您的 Docker ID 和[个人访问令牌](/security/access-tokens/):

   ```console
   $ TOKEN=$(curl -s -X POST "https://hub.docker.com/v2/auth/token" \
       -H "Content-Type: application/json" \
       -d '{"identifier": "myusername", "secret": "dckr_pat_..."}' \
       | jq -r .access_token)
   ```

2. 创建一个团队来组织分发者成员，并为他们分配一组共享的仓库权限。

   <Tabs :tabs="[{label:'Hub',value:'Hub'},{label:'API',value:'API'}]">

   <TabItem value="Hub">

   1. 登录到 [Docker Home](https://app.docker.com) 并选择您的组织。
   2. 选择 **Teams**。
   3. 选择 **Create team**。
   4. 提供团队的信息，然后选择 **Create**。

   有关更多详细信息，请参阅[创建和管理团队](/accounts/organization/manage/manage-a-team)。

   </TabItem>

   <TabItem value="API">

   使用[团队 API](https://docs.docker.com/reference/api/hub/latest/operations/postV2OrgsByOrgNameGroups/):

   ```console
   $ curl -s -X POST "https://hub.docker.com/v2/orgs/example-org/groups" \
       -H "Authorization: Bearer $TOKEN" \
       -H "Content-Type: application/json" \
       -d '{"name": "customer-team", "description": "External distributor members"}'
   ```

   响应包括新团队的 `id`。将其保存以供下一步使用，例如 `GROUP_ID=12345`。

   </TabItem>

   </Tabs>

3. 授予团队对您希望分发者成员访问的仓库的只读访问权限。

   <Tabs :tabs="[{label:'Hub',value:'Hub'},{label:'API',value:'API'}]">

   <TabItem value="Hub">

   1. 登录到 [Docker Hub](https://hub.docker.com)。
   2. 选择 **My Hub** > **Repositories**。
   3. 选择仓库。
   4. 选择 **Permissions** 选项卡。
   5. 指定 **Team**，选择 **Read-only** 作为 **Permission**，然后选择 **Add**。

   </TabItem>

   <TabItem value="API">

   使用[仓库团队 API](https://docs.docker.com/reference/api/hub/latest/operations/CreateRepositoryGroup/)，将上一步中的团队 `id` 作为 `group_id` 传递:

   ```console
   $ curl -s -X POST "https://hub.docker.com/v2/repositories/example-org/example-repo/groups" \
       -H "Authorization: Bearer $TOKEN" \
       -H "Content-Type: application/json" \
       -d "{\"group_id\": $GROUP_ID, \"permission\": \"read\"}"
   ```

   </TabItem>

   </Tabs>

4. 使用[批量创建邀请端点](https://docs.docker.com/reference/api/hub/latest/operations/postV2InvitesBulk/)发送电子邮件邀请。在请求正文中，将 `role` 设置为 `distributor_member`，指定 `team`，并列出受邀者的电子邮件地址:

   ```console
   $ curl -s -X POST "https://hub.docker.com/v2/invites/bulk" \
       -H "Authorization: Bearer $TOKEN" \
       -H "Content-Type: application/json" \
       -d '{
             "org": "example-org",
             "team": "customer-team",
             "role": "distributor_member",
             "invitees": ["user@example.com"]
           }'
   ```

   这会向指定的用户发送电子邮件邀请，并自动将他们分配到团队。

5. 受邀用户会收到来自 Docker Hub 的电子邮件邀请。当他们选择电子邮件中的链接时，他们会使用 Docker ID 登录（如果需要，可以创建一个）以接受邀请。接受后，他们将作为分发者成员添加到组织中，仅对分配给其团队的仓库具有只读访问权限。
