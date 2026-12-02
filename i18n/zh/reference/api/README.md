# Docker API 参考文档翻译说明

## 翻译完成状态

### 已完成翻译的文件 (13个)

#### 核心 API 文档
- ✅ `/index.md` - API 根文档

#### AI 治理 API (2个)
- ✅ `/ai-governance/latest/index.md`
- ✅ `/ai-governance-audit-logs/latest/index.md`

#### DVP (发布者分析) API (3个)
- ✅ `/dvp/changelog.md`
- ✅ `/dvp/deprecated.md`
- ✅ `/dvp/latest/index.md`

#### Hub API (3个)
- ✅ `/hub/changelog.md`
- ✅ `/hub/deprecated.md`
- ✅ `/hub/latest/index.md`

#### Registry API (2个)
- ✅ `/registry/auth.md`
- ✅ `/registry/latest/index.md`

#### Sandboxes API (1个)
- ✅ `/sandboxes/latest/index.md`

#### Engine API (1个)
- ✅ `/engine/index.md` - Engine API 主文档

### 未翻译的文件 (48个)

以下文件未翻译，原因说明：

#### Engine API 版本文件 (18个)
这些文件是机器生成的 OpenAPI 规范，包含大量技术性 JSON/YAML 格式的 API 定义：

- `/engine/version/v1.40.md` 至 `/engine/version/v1.57.md` (18个版本文件)
- `/engine/version-history.md` - API 版本变更历史
- `/engine/sdk/index.md` - SDK 使用指南
- `/engine/sdk/examples.md` - SDK 示例代码

**建议**: 这些文件主要供开发者直接查阅英文原始规范，翻译意义不大。用户可参考已翻译的 `/engine/index.md` 了解如何使用 Engine API。

#### Extensions SDK 文件 (28个)
这些文件是 Docker Desktop Extensions SDK 的 TypeScript API 参考，由工具自动生成：

- `/extensions-sdk/*.md` (28个接口定义文件)
  - BackendV0.md, DesktopUI.md, Dialog.md 等

**建议**: 这些是程序接口定义文档，主要包含类型签名、接口方法等编程参考内容，保留英文原版更有利于开发者使用。

## 使用说明

### 对于普通用户
- 查看已翻译的概览和索引文档，了解各个 API 的用途和基本使用方法
- 对于具体的 API 调用细节，可参考英文原始文档

### 对于开发者
- 核心概念和使用指南已翻译成中文
- 具体的 API 规范和 SDK 参考请直接查看英文原始文档
- OpenAPI 规范文件建议使用工具（如 Swagger UI、Postman）直接导入使用

## 相关资源

- [Docker API 官方文档](https://docs.docker.com/reference/api/)
- [Docker Engine SDK](https://docs.docker.com/reference/api/engine/sdk/)
- [Docker Hub API](https://docs.docker.com/reference/api/hub/latest/)
- [Registry API](https://docs.docker.com/reference/api/registry/latest/)
