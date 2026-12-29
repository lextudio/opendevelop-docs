---
title: 'WPF 可视化设计器，支持 Windows、macOS 和 Linux'
description: 免费开源的 WPF 可视化设计器，在 macOS 和 Linux 上也能运行。拖放控件，设置属性和事件，直接修改 XAML。
---

# WPF 设计器，支持 Windows、macOS 和 Linux

OpenDevelop 自带 WPF 窗口的可视化设计器。设计图和 XAML 并排显示，在设计器里的修改会直接写进 XAML 文件。

![设计器里的 WPF 窗口，旁边是工具箱](../manual/images/designer-tools.png)

## 可以做什么 {#what-you-can-do}

- 从**工具箱**把控件拖到窗口上。
- 输入 XAML 时，设计图会[随着输入更新](../manual/designers.md#live-design)。
- 在设计图或**大纲**里选中元素，在**属性**面板里修改。
- 添加事件处理程序：设计器会在 XAML 里写入属性，并在代码里生成空方法。支持 C# 和 Visual Basic，也支持 F#。
- 用 XAML 热重载在运行中的程序里查看修改效果。

具体步骤见手册的[可视化设计器](../manual/designers.md)。

## 支持哪些项目 {#which-projects-work-where}

| 项目使用 | Windows | macOS 和 Linux |
|---|---|---|
| 微软 WPF | 由微软 WPF 绘制 | 不能显示，因为微软 WPF 只能在 Windows 上运行 |
| [OpenAvalon](../ui-framework/README.md) | 支持 | 支持 |

OpenAvalon 是开源框架，能在这三个系统上运行 WPF 程序。很多程序只需修改项目文件的第一行，XAML 和 C# 文件保持不变。[迁移 WPF 程序](../ui-framework/migrating.md)用示例演示了做法，并列出需要额外处理的部分。

![改用 OpenAvalon 后，在 macOS 上显示的同一个窗口](../ui-framework/images/wpf-after.png)

## 常见问题 {#questions}

### 设计器免费吗？ {#is-the-designer-free}

免费。OpenDevelop 使用 MIT 许可证，商业开发也可以用。

### 能在 Mac 上设计 WPF 窗口吗？ {#can-i-design-a-wpf-window-on-a-mac}

可以，前提是项目使用 OpenAvalon。从零开始的做法见[第一个 OpenAvalon 程序](../ui-framework/first-program.md)。

下一步：[安装 OpenDevelop](../manual/installation.md)。
