---
title: 'WPF 和 Windows Forms 属性编辑器，支持 Windows、macOS 和 Linux'
description: 在免费的 OpenDevelop 里设置字体、颜色、渐变、大小和边距，不必手写数值，WPF 窗口和 Windows Forms 窗体都能用。
---

# WPF 和 Windows Forms 属性编辑器

在设计视图里选中元素后，OpenDevelop 的**属性**面板会列出可以修改的内容。字体、颜色和布局在这里有了专门的编辑器，WPF 窗口和 Windows Forms 窗体用的是同样的界面。

## 可以做什么 {#what-you-can-do}

- **字体：** [在一处](../manual/designers.md#font-area)选择字体、字号和样式。
- **颜色：** [在属性下方](../manual/designers.md#brush-area)选取颜色或输入数值，设计视图会立即更新。
- **渐变：** 为 WPF 元素设置包含多个颜色的画笔，并在渐变条里移动它们。
- **大小和位置：** [在一行里](../manual/designers.md#layout-area)输入两个数字。WPF 没有位置这一行，但有对齐按钮。
- **边距：** `Margin` 和 `Padding` 的每条边各有一个框，也可以在一个框里输入 `8,4`，一次设置四条边。
- **事件：** 在事件旁边输入处理程序的名称，设计器就会[写好方法](../manual/designers.md#event-names)。

每次更改都可以用一次**撤消**取消。

## 代码会怎样变化 {#what-becomes-of-your-code}

属性面板没有自己的专用格式。在 WPF 窗口里，更改会写成 XAML 中的特性或元素；在窗体里，更改会写成 `InitializeComponent` 中的一行代码，例如使用有名称的颜色：

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## 注意 {#good-to-know}

- Windows Forms 的颜色只是单一颜色，所以这个编辑器不为它提供渐变和图像。
- 使用微软 WPF 或 Windows Forms 的项目，只有在 Windows 上才能显示设计视图。在 macOS 和 Linux 上，项目需要使用 [OpenAvalon](../ui-framework/migrating.md)。
- 我用 6.0.0 的测试版，在搭载 Apple 芯片的 macOS 上试过这些编辑器。手册写明了[试过什么、没有试过什么](../manual/designers.md#brush-area)。

另见 [WPF 设计器](wpf-designer.md)和 [Windows Forms 设计器](windows-forms-designer.md)。

下一步：[安装 OpenDevelop](../manual/installation.md)。
