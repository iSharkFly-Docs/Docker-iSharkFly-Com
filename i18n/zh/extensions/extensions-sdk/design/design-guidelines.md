---
title: Docker 扩展的设计指南
description: Docker 扩展设计
---

# Docker 扩展的设计指南

在 Docker，我们致力于构建集成到用户现有工作流程中的工具，而不是要求他们采用新的工作流程。我们强烈建议你在创建扩展时遵循这些指南。我们会根据这些要求审查和批准你的 Marketplace 发布。

以下是创建扩展时需要检查的简单清单：
- 是否易于上手？
- 是否易于使用？
- 在需要时是否易于获得帮助？


## 创建与 Docker Desktop 一致的体验

使用 [Docker Material UI 主题](https://www.npmjs.com/package/@docker/docker-mui-theme) 和 [Docker 扩展样式指南](https://www.figma.com/file/U7pLWfEf6IQKUHLhdateBI/Docker-Design-Guidelines?node-id=1%3A28771) 来确保你的扩展感觉像是 Docker Desktop 的一部分，为用户创建无缝体验。

- 确保扩展同时具有浅色和深色主题。按照 Docker 样式指南使用组件和样式可确保你的扩展满足 [AA 级无障碍标准](https://www.w3.org/WAI/WCAG2AA-Conformance)。

- 确保你的扩展图标在浅色和深色模式下都可见。

- 确保导航行为与 Docker Desktop 的其余部分一致。添加标题以设置扩展的上下文。

- 避免嵌入终端窗口。与 CLI 相比，Docker Desktop 的优势在于我们有机会向用户提供丰富的信息。尽可能多地利用这个界面。

## 原生构建功能

- 为了不打断用户的流程，避免用户必须导航到 Docker Desktop 之外（例如 CLI 或网页）才能执行某些功能的场景。相反，构建 Docker Desktop 原生的功能。

## 拆分复杂的用户流程

- 如果流程过于复杂或概念过于抽象，请将流程拆分为多个步骤，每个步骤中只有一个简单的操作。这有助于新手用户使用你的扩展时的上手过程。

- 当有多个操作时，请确保使用主要按钮（填充按钮样式）和次要按钮（轮廓按钮样式）来传达每个操作的重要性。

## 引导新用户

在创建扩展时，确保首次使用扩展和你的产品的用户能够理解其附加价值并轻松采用它。确保在扩展中包含上下文帮助。

- 确保所有必要的信息都添加到扩展 Marketplace 以及扩展详情页面。这应该包括：
  - 扩展的屏幕截图。请注意，屏幕截图的推荐尺寸为 2400x1600 像素。
  - 详细描述，涵盖扩展的目的是什么、谁会觉得它有用以及它是如何工作的。
  - 链接到必要的资源，如文档。
- 如果你的扩展具有特别复杂的功能，请在起始页面添加演示或视频。这有助于快速引导首次用户。

## 下一步？

- 探索我们的 [设计原则](/extensions/extensions-sdk/design/design-principles)。
- 查看我们的 [UI 样式指南](/extensions/extensions-sdk/design/)。
- 了解如何 [发布你的扩展](/extensions/extensions-sdk/extensions/)。
