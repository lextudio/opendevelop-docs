---
title: 'Windows Forms 可视化设计器，支持 Windows、macOS 和 Linux'
description: 免费开源的 Windows Forms 可视化设计器，在 macOS 和 Linux 上也能运行。把控件拖到窗体上，代码保存在 Designer.cs 文件里。
---

# Windows Forms 设计器，支持 Windows、macOS 和 Linux

OpenDevelop 自带 Windows Forms 可视化设计器。它直接读写窗体的 `.Designer.cs` 文件，没有自己的专用格式。

![设计器里的窗体，选中了新按钮并显示其属性](../manual/images/designer-properties.png)

## 可以做什么

- 从**工具箱**把控件拖到窗体上。
- 在**属性**面板里修改控件，每次修改都会成为 `InitializeComponent` 里的代码。
- 从事件列表添加事件处理程序。
- 从 6.0.0 RC11 起，在一处设置字体、字号和样式。
- 从 RC11 起，从项目的资源中选择图片，不需要先生成，窗体就会显示它。
- 从 RC11 起，在容器和窗体之间移动和粘贴控件。
- 从 RC10 起，设置 `ToolTip` 或 `ErrorProvider` 为控件提供的文本。

具体步骤，以及在哪个系统上试过什么，见手册的[可视化设计器](../manual/designers.md#windows-forms)。

## 在 macOS 和 Linux 上使用

微软的 Windows Forms 只能在 Windows 上运行。在 macOS 和 Linux 上，项目需要使用开源框架 OpenAvalon，它能在这些系统上运行 Windows Forms。很多程序只需修改项目文件里的一行，见[迁移 Windows Forms 程序](../ui-framework/migrating.md#windows-forms)，该页也列出了需要额外处理的部分。

![在 macOS 上显示的示例窗体](../ui-framework/images/winforms-after.png)

## 注意

从 6.0.0 RC12 起，一次修改只会改动与它有关的语句，顺序与 Visual Studio 写出的相同。在 RC11 及更早的版本中，顺序不同，第一次修改窗体时，改动的行数可能比预想的多。在已有窗体上试用前，请先提交代码。

下一步：[安装 OpenDevelop](../manual/installation.md)。
