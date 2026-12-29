---
title: 'OpenDevelop 功能：免费的 C# 和 .NET IDE'
description: 免费开源的 OpenDevelop 在 Windows、macOS 和 Ubuntu 上能为 C# 和 .NET 开发者做什么，以及哪些功能需要另装插件。
---

# 功能

OpenDevelop 是免费开源的 C# 和 .NET 集成开发环境，[官方支持](../manual/installation.md#supported-systems) Windows、macOS 和 Ubuntu，对其他 Linux 发行版只是尽力而为。这里介绍的是 6.0 版。

| 功能 | 用途 |
|---|---|
| [WPF 设计器](wpf-designer.md) | 可视化设计 WPF 窗口，旁边就是 XAML |
| [Windows Forms 设计器](windows-forms-designer.md) | 可视化设计窗体，旁边就是代码 |
| [属性编辑器](properties-pad.md) | 设置字体、颜色和边距，不必手写数值 |
| [调试](debugging.md) | 了解程序的运行情况，可以同时调试多个 |
| [反编译器](decompiler.md) | 把 DLL 作为项目打开，没有源代码也能调试 |
| [不用项目的 C# 文件](csharp-scripts.md) | 运行和调试单个文件，或者试几行代码 |
| [Android 和 iOS 应用](mobile.md) | 生成应用，并在模拟器里调试 |
| [网页版、Android 平板版和 iPad 版](mobile-and-web.md) | 在网页里试用 IDE 的预览版；Android 平板版和 iPad 版即将推出 |
| [从 SharpDevelop 迁移](sharpdevelop.md) | 哪些保留了，哪些变了 |

## 其他自带功能 {#also-in-the-box}

- **编辑：** 代码补全、导航、快速修复和重构。C# 和 Visual Basic 使用 Roslyn。见[编辑器](../manual/editor.md)。
- **项目：** SDK 样式的项目、`.slnx` 解决方案和 [NuGet 包](../manual/packages.md)管理。
- **Web：** [ASP.NET Core 和 Blazor 项目](../manual/web-projects.md)。
- **测试：** 查找、运行和调试[单元测试](../manual/unit-testing.md)。
- **工具：** [Git](../manual/git.md)、[终端](../manual/terminal.md)，以及[反编译器](../manual/assemblies.md)。
- **界面语言：** 菜单和窗口提供[简体中文、繁体中文等 20 种译文](../manual/installation.md#language-of-the-ide)。

## 需要另装的插件 {#as-separate-add-ins}

性能分析、代码覆盖率、类图和 HTTP 客户端等功能是[附加插件](../manual/extra-addins.md)。它们不如自带功能稳定，该页说明了各自的可用情况。

## 使用前请了解 {#what-it-is-not}

OpenDevelop 仍在积极开发，还不能在所有项目上取代 Visual Studio 或 Rider。详细说明见[用户手册](../manual/README.md)。

下一步：[安装 OpenDevelop](../manual/installation.md)。
