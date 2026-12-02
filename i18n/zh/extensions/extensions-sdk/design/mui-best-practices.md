---
title: MUI 最佳实践
description: 使用 MUI 以最大化与 Docker Desktop 的兼容性的指南
---

# MUI 最佳实践

本文假设你遵循我们推荐的做法，使用我们的 [Material UI 主题](https://www.npmjs.com/package/@docker/docker-mui-theme)。
遵循以下步骤可以最大化与 Docker Desktop 的兼容性，并最小化你作为扩展作者需要做的工作。它们应该被视为
[UI 样式概览](/extensions/extensions-sdk/design/) 中非 MUI 特定指南的补充。

## 假设主题可以随时更改

请抵制使用精确的颜色、偏移量和字体大小来微调 UI 以使其尽可能美观的诱惑。你今天所做的任何专业化都将相对于当前的 MUI 主题，并且当主题更改时可能看起来更糟。主题的任何部分都可能在没有警告的情况下更改，包括（但不限于）：

-  字体或字体大小
-  边框厚度或样式
-  颜色：
   -  我们的调色板成员（例如 `red-100`）可能会改变它们的 RGB 值
   -  语义颜色（例如 `error`、`primary`、`textPrimary` 等）可能会更改为使用我们调色板的不同成员
   -  背景颜色（例如页面或对话框的背景颜色）可能会改变
-  间距：
   -  基本间距单位的大小（通过 `theme.spacing` 公开）。例如，我们可能允许用户自定义 UI 的密度
   -  段落或网格项目之间的默认间距

构建 UI 以使其对未来的主题更改具有健壮性的最佳方法是：

-  尽可能少地覆盖默认样式。
-  使用语义排版。例如，使用具有适当 `variant` 的 `Typography` 或 `Link`，而不是直接使用排版 HTML 元素（`<a>`、`<p>`、`<h1>` 等）。
-  使用预设尺寸。例如，在按钮上使用 `size="small"`，或在图标上使用 `fontSize="small"`，而不是以像素为单位指定尺寸。
-  优先使用语义颜色。例如，使用 `error` 或 `primary` 而不是显式颜色代码。
-  尽可能少地编写 CSS。改为编写语义标记。例如，如果你想分隔文本段落，请在你的 `Typography` 实例上使用 `paragraph` 属性。如果你想分隔其他内容，请使用具有默认间距的 `Stack` 或 `Grid`。
-  使用你在 Docker Desktop UI 中看到的视觉习语，因为这些是我们将针对任何主题更改进行测试的主要习语。

## 当你自定义时，集中化

有时你需要我们设计系统中不存在的 UI 片段。如果是这样，我们建议你首先与我们联系。我们可能在内部设计系统中已经有了某些东西，或者我们可能能够扩展我们的设计系统以适应你的用例。

如果在联系我们后你仍然决定自己构建它，请尝试以可重用的方式定义新的 UI。如果你在一个地方定义你的自定义 UI，如果我们的核心主题发生变化，将来更改它会更容易。你可以使用：

-  现有组件的新 `variant` - 请参阅 [MUI 文档](https://mui.com/material-ui/customization/theme-components/#creating-new-component-variants)
-  MUI mixin（在主题内定义的可重用样式规则的自由形式捆绑包）
-  新的 [可重用组件](https://mui.com/material-ui/customization/how-to-customize/#2-reusable-component)

上述某些选项要求你扩展我们的 MUI 主题。请参阅 MUI 关于 [主题组合](https://mui.com/material-ui/customization/theming/#nesting-the-theme) 的文档。

## 下一步？

- 查看我们的 [UI 样式指南](/extensions/extensions-sdk/design/)。
- 了解如何 [发布你的扩展](/extensions/extensions-sdk/extensions/)。
