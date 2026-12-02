---
title: Docker 扩展的 UI 样式概览
description: Docker 扩展设计
---

# Docker 扩展的 UI 样式概览

我们的设计系统是一套不断演进的规范集，旨在确保 Docker 产品之间的视觉一致性，并满足 [AA 级无障碍标准](https://www.w3.org/WAI/WCAG2AA-Conformance)。我们已向扩展作者开放了部分内容，记录了基本样式（颜色、排版）和组件。请参阅：[Docker 扩展样式指南](https://www.figma.com/file/U7pLWfEf6IQKUHLhdateBI/Docker-Design-Guidelines?node-id=1%3A28771)。

我们要求扩展在一定程度上与更广泛的 Docker Desktop UI 匹配，并保留在未来使这一要求更加严格的权利。

要开始构建你的 UI，请按照以下步骤操作。

## 第一步：选择你的框架

### 推荐：React+MUI，使用我们的主题

Docker Desktop 的 UI 是使用 React 和 [MUI](https://mui.com/)（特别是使用 Material UI）编写的。这是构建扩展唯一官方支持的框架，也是 `init` 命令自动为你配置的框架。使用它为作者带来显著的好处：

- 你可以使用我们的 [Material UI 主题](https://www.npmjs.com/package/@docker/docker-mui-theme) 自动复制 Docker Desktop 的外观和感觉。
- 未来，我们将发布专门针对这种组合的实用工具和组件（例如自定义 MUI 组件，或用于与 Docker 交互的 React hooks）。

阅读我们的 [MUI 最佳实践](/extensions/extensions-sdk/design/mui-best-practices) 指南，了解与 Docker Desktop 一起使用 MUI 的面向未来的方法。

### 不推荐：其他框架

你可能更喜欢使用另一个框架，也许是因为你或你的团队更熟悉它，或者因为你有想要重用的现有资源。这是可能的，但强烈不建议。这意味着：

- 你需要手动复制 Docker Desktop 的外观和感觉。这需要大量的工作，如果你没有足够接近我们的主题，用户会发现你的扩展很刺耳，我们可能会在审查过程中要求你进行更改。
- 你将有更高的维护负担。每当 Docker Desktop 的主题发生变化（可能在任何版本中发生）时，你都需要手动更改你的扩展以匹配它。
- 如果你的扩展是开源的，故意避免通用约定将使社区更难为其做出贡献。

## 第二步：遵循以下建议

### 遵循我们的 MUI 最佳实践（如果适用）

请参阅我们的 [MUI 最佳实践](/extensions/extensions-sdk/design/mui-best-practices) 文章。

### 仅使用我们调色板中的颜色

除了少数例外情况（例如显示你的徽标），你应该只使用我们调色板中的颜色。这些可以在我们的 [样式指南文档](https://www.figma.com/file/U7pLWfEf6IQKUHLhdateBI/Docker-Design-Guidelines?node-id=1%3A28771) 中找到，并且很快也将在我们的 MUI 主题和 CSS 变量中提供。

### 在浅色/深色模式下使用对应颜色

我们的颜色已经过选择，以便调色板每个变体中的对应颜色应具有相同的基本特征。在浅色模式下使用 `red-300` 的任何地方，你也应该在深色模式下使用 `red-300`。

## 下一步？

- 查看我们的 [MUI 最佳实践](/extensions/extensions-sdk/design/mui-best-practices)。
- 了解如何 [发布你的扩展](/extensions/extensions-sdk/extensions/)。
