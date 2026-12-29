---
title: OpenAvalon 应用案例
description: 用 OpenAvalon 构建的真实应用，包括一个 IDE 和一个工作流设计器。OpenAvalon 是 WPF 和 Windows Forms 的开源发行版。
---

# OpenAvalon 应用案例

这些应用都使用 OpenAvalon。它们原本都是只能在 Windows 上运行的 WPF 程序，而且都开源，你可以阅读代码，看看它们是怎么做的。

| 应用 | 用途 | 原来 | 使用 OpenAvalon 之后 |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | C# 和 .NET 的 IDE | SharpDevelop，只支持 Windows | Windows、macOS 和 Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | 工作流设计器 | .NET Framework 4.5.2，只支持 Windows | .NET 10，支持 Linux、macOS 和 Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/zh-hans/) 是延续 SharpDevelop 的 IDE，由 LeXtudio 开发。SharpDevelop 只能在 Windows 上运行。有了 OpenAvalon，同样的 WPF 界面可以在 Windows、macOS 和 Linux 上运行，包括停靠窗口、代码编辑器、设计器、调试器、终端和许多工具窗口。

![OpenDevelop 和它的 WPF 设计器](../manual/images/designer.png)

它也是对 OpenAvalon 规模最大的测试：[它自己的测试会启动真正的 IDE 并驱动它](../ui-framework/openavalon.md#used-every-day-by-a-large-program)。

[功能](../features/README.md) · [源代码](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

Andrei Oros 的 [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) 演示如何把 Windows Workflow Foundation 的设计器放进你自己的应用。2014 年的原版需要 .NET Framework 和 Windows。2026 年 12 月，作者把它移植到了 .NET 10 和 OpenAvalon，工作流运行时改用 [CoreWF](https://github.com/UiPath/CoreWF)。

![Rehosted Workflow Designer 停在流程图的断点上](/openavalon/showcase/rehosted-workflow-designer.png)

*图片：Andrei Oros，来自该项目的仓库，[MIT 许可证](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt)。*

- **功能比原来更多：** 新版本可以调试工作流，支持断点、单步执行和调用堆栈。原版不能调试。
- **开源带来的便利：** 微软自己的工作流设计器一直没有移植。这个设计器以 [OpenDevelop 插件](https://github.com/lextudio/opendevelop-addins)中的设计器为基础。
- **运行平台：** Linux、macOS 和 Windows，依据作者在项目说明中的介绍。

[源代码](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [与 Windows 版本的区别（英文）](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## 展示你的应用 {#show-your-application}

你也在用 OpenAvalon，或者正在把程序迁移过来吗？欢迎提交 PR，为本页提供更多案例，还没有完成的迁移也可以。

请在[文档仓库](https://github.com/lextudio/opendevelop-docs)中编辑[本页的英文版](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md)，写明：

- 这是什么应用，并附上链接
- 它原来在什么系统上运行，以及你在哪些系统上试过 OpenAvalon 版本
- 已知还有哪些地方不能正常工作

你也可以在 `public/openavalon/showcase/` 中加入一张允许我们展示的图片。只写英文就够了，中文由我们翻译。

如果不想提交 PR，也可以[提交一个 issue](https://github.com/lextudio/openavalon/issues)，提供同样的信息。

想迁移自己的 WPF 程序，请从[迁移 WPF 或 Windows Forms 程序](../ui-framework/migrating.md)开始。
