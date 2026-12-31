---
title: '不用项目，直接运行和调试单个 C# 文件'
description: 打开一个 .cs 文件，按 F5 就能运行并使用断点，不需要项目。还有 C# 和 F# 交互窗口，支持 Windows、macOS 和 Linux。
---

# 不用项目的 C# 文件

写个小工具或者做个简单测试，不需要解决方案，也不需要项目。在 OpenDevelop 中打开一个 `.cs` 文件，按 F5，程序就会启动，并停在你的断点处。

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

本页介绍 6.0.0 及更高版本。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[单文件 C#](../manual/walkthroughs/single-file-program.md)。
<!-- /walkthroughs -->

## 运行和调试文件 {#run}

先打开文件所在的文件夹，再打开文件。

| 要做的事 | 按键 |
|---|---|
| 调试文件，可以使用断点和查看变量 | F5 |
| 在**终端**面板中运行 | Ctrl+F5（macOS 上为 Alt+F5） |

文件要有顶级语句或静态 `Main` 方法，它所在的文件夹和上级文件夹里不能有 C# 项目。它的运行方式与 `dotnet run` 运行单个文件相同，所以需要 .NET SDK 10 或更高版本。

### 传递参数 {#arguments}

选择**调试 > 基于文件的应用启动设置**。OpenDevelop 会在程序旁边写出一个文件并打开它，例如 `hello.cs` 对应 `hello.run.json`。把参数写进 `commandLineArgs`。F5 和 Ctrl+F5 都会使用它，`dotnet run` 也会。

### 没有打开文件夹 {#no-folder}

没有打开文件夹，或者打开了解决方案时，在编辑器中单击右键，选择**调试基于文件的应用**或**运行基于文件的应用**。

## 试几行代码 {#interactive}

**视图 > C# Interactive** 和**视图 > F# Interactive** 打开一个窗口，输入的代码会立即运行。你也可以留在文件中：按 **Alt+Enter**，光标所在的行就会在窗口中运行。再按一次运行下一行。

```text
> var a = 20;
> a + 1
21
```

命令见 [C# 和 F# 交互窗口](../manual/interactive.md)。

## 该用哪一种 {#choose}

| 你想要 | 使用 |
|---|---|
| 试一个表达式或几行代码 | C# 或 F# 交互窗口 |
| 写一个小程序，并在断点处停下 | 一个 `.cs` 文件和 F5 |
| 使用多个文件、测试或用户界面 | [项目](../manual/first-project.md) |

如果一个文件不够用了，选择**生成 > 将基于文件的应用转换为项目**。OpenDevelop 会在文件旁边的文件夹中写出一个项目，并保留原文件。

## 使用前请了解 {#good-to-know}

- C# Interactive 不了解你的项目和它的包。
- F# 有交互窗口，但单个 F# 文件不能用 F5 启动。
- 我在搭载 Apple 芯片的 macOS 上，通过 IDE 的自动化功能，用断点和一个参数试过上面的程序，也试过两个交互窗口。没有试过 Windows 和 Linux。

详细说明见手册的 [C# 基于文件的应用](../manual/projects.md#file-based-apps)。下一步：[安装 OpenDevelop](../manual/installation.md)。
