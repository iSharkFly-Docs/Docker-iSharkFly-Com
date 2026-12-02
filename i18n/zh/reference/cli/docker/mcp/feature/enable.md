---
title: # docker mcp feature enable

**说明**：在 MCP 上启用功能

**用法**：`docker mcp feature enable FEATURE`

## 说明

在 MCP 上启用功能
description: 启用实验性功能
---

# docker mcp feature enable

**描述：** 启用实验性功能

**用法：** `docker mcp feature enable <feature-name>`

## 描述

启用实验性功能。

可用功能：
  oauth-interceptor      启用 GitHub OAuth 流程拦截以实现自动身份验证
  mcp-oauth-dcr          启用动态客户端注册 (DCR) 以实现 OAuth 客户端自动设置
  dynamic-tools          启用内部 MCP 管理工具 (mcp-find, mcp-add, mcp-remove)
	profiles               启用配置文件管理 (docker mcp profile &lt;subcommand>)
  tool-name-prefix       为所有工具名称添加服务器名称前缀以避免冲突