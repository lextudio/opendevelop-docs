---
description: 在 OpenDevelop 中使用 F#：补全、文件顺序、引用 C# 项目、F# Interactive、脚本、测试和调试，以及哪些功能不可用。
---

# F# 项目

OpenDevelop 可以打开、编辑、生成、运行和调试 F# 项目。F# 支持是自带的，只需要 .NET SDK。本页说明哪些功能可用，哪些不可用。

| 部分 | 支持情况 |
|---|---|
| 项目和[模板](#create-a-project) | 支持 |
| [文件的顺序](#file-order) | 支持，在**项目**面板中显示和调整 |
| [补全、错误、导航、重命名](#edit-code) | 支持 |
| [引用 C# 项目](#use-a-csharp-project) | 支持。C# 代码的改动要生成之后编辑器才知道 |
| [格式化](#format-code) | 需要另行安装 Fantomas |
| [F# Interactive](#interactive) | 支持 |
| [脚本（`.fsx`）](#scripts) | 部分支持：可以像其他 F# 文件一样编辑，也可以发送到 F# Interactive；按 F5 不能运行 |
| [单元测试](#test) | 支持，需使用 Microsoft.Testing.Platform |
| [调试](#debug) | 支持。表达式要用 C# 写，但有[三个运算符沿用 F#](#expressions) |
| [WPF 窗口](vb-fsharp-desktop.md#events-in-an-f-window) | 支持，包括设计器 |
| Windows 窗体设计器 | 不支持，请用代码编写窗体 |
| 其他包提供的[分析器](#analyzers) | 编辑器中不支持 |
| [类型提供程序](#type-providers) | 没有用真实的包试过 |
| F# 代码的热重载 | 不支持 |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[学习 F#](walkthroughs/learn-fsharp.md)。
<!-- /walkthroughs -->

## 创建项目 {#create-a-project}

选择**文件 > 新建 > 解决方案**，把语言框设为 F#。列表来自 .NET SDK。SDK 11 有这些 F# 模板：**控制台应用**（Console App）、**类库**（Class Library）、**辅助角色服务**（Worker Service）、**ASP.NET Core 空**（ASP.NET Core Empty）、**ASP.NET Core Web API**、**ASP.NET Core Web 应用(模型-视图-控制器)**（ASP.NET Core Web App (Model-View-Controller)），以及 xUnit、NUnit 和 MSTest 的测试项目。OpenAvalon 另外提供 [WPF 和 Windows 窗体应用](vb-fsharp-desktop.md#templates)。

F# 编译器的设置在项目选项的**生成**页上，参见[生成](building.md#project-options)。

## 文件的顺序 {#file-order}

F# 按项目文件中的顺序编译各个文件。一个文件只能使用排在它上面的文件中的内容。

- **项目**面板按这个顺序列出文件。
- 要调整顺序，右键单击文件，选择**上移**或**下移**。文件会越过相邻的文件；如果相邻的是文件夹，就越过整个文件夹。文件夹中的文件不会移出文件夹。
- 要创建文件，请右键单击项目，选择**添加 > 新建项**，然后选择 **F# Source File (.fs)** 或 **F# Script (.fsx)**。
- 新文件排在同一文件夹其他文件的上面。如果它要用到其中某个文件，请把它下移。

如果提示另一个文件中的名称“未定义”，请先检查顺序。调整之后编辑器会直接按新顺序工作，不需要重新启动。

## 编辑代码 {#edit-code}

| 可用的功能 | 说明 |
|---|---|
| 补全和参数提示 | 也包括 C# 项目和包中的类型。列表自动打开后，在输入字母之前，按空格键和 Enter 不会选用其中的条目，按 Tab 会 |
| 输入时显示错误和警告 | |
| 悬停提示 | 显示名称的类型、文档和所在程序集 |
| 转到定义、类型或实现 | 也能进入 FSharp.Core |
| 查找引用、高亮、重命名 | 涵盖 F# 项目的所有文件 |
| 查找函数的调用者 | |
| 行内的类型，例如名称后面的 `: float` | [内联提示](editor.md#hints-while-you-read) |
| 折叠；`#if` 排除的代码显示为淡色 | |
| 未使用的 `open` 行和未使用的名称显示为灰色 | |
| 灯泡 | 为未知的名称补上 `open` 行，例如为 `StringBuilder` 加上 `open System.Text`，或者换成相近的名称；补上 `match` 缺少的分支、记录缺少的字段和接口的成员；删除多余的括号 |
| Enter | 如果一行以 `=`、`->`、`then`、`do` 或左括号结尾，下一行会多缩进一级 |

**查找基符号**和**查找派生符号**不起作用。

编辑器通过语言服务器 FsAutoComplete 理解 F#，OpenDevelop 已自带。文件夹处于[受限模式](workspace-trust.md)时，它不会启动。

## 使用 C# 项目 {#use-a-csharp-project}

F# 项目可以引用 C# 项目。在 F# 文件中，补全、悬停提示、参数提示和错误检查都认识 C# 类型。对这些类型或成员使用**转到定义**，会打开解决方案中的 C# 文件；Visual Basic 项目也一样。**逐语句**同样会从 F# 进入 C# 文件。

**改了 C# 代码要先生成。**编辑器读取的是 C# 项目生成的程序集。生成之前，新的 C# 方法在 F# 文件中会提示“未定义”。

## 格式化代码 {#format-code}

**编辑 > 格式 > 重新格式化**（Ctrl+Shift+I）需要 F# 的格式化工具 [Fantomas](https://fsprojects.github.io/fantomas/)（英文）。没有安装时，代码不会有任何变化，并会出现提示，询问是否安装。也可以自己为一个解决方案安装，在它的文件夹中运行：

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

如果想在所有解决方案中使用，请改用 `dotnet tool install --global fantomas`。我试过第一种方法，没有试第二种，也没有试提示中的按钮。

## F# Interactive {#interactive}

**视图 > F# Interactive** 会在**终端**面板中打开 `dotnet fsi`。在 F# 文件中选中代码，按 Alt+Enter 就会在那里运行。详细说明见 [C# 和 F# 交互窗口](interactive.md)。

F# Interactive 不了解你的项目。请先加载需要的内容：

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## 脚本 {#scripts}

`.fsx` 文件有补全、悬停提示和错误标记，不在项目中也可以；按 Alt+Enter 可以把其中的行发送到 F# Interactive。按 F5 不会启动它，**错误列表**面板会提示不支持单个文件。要运行整个脚本，请使用**终端**面板：

```bash
dotnet fsi script.fsx
```

脚本中不能停在断点处。需要断点时，请把代码放进控制台项目。C# 在这方面的功能更多，参见 [C# 基于文件的应用](projects.md#file-based-apps)。

## 测试 {#test}

如果测试项目使用 [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform)，**单元测试**面板对 F# 和 C# 的支持是一样的。创建新项目时，选择 **xUnit 测试项目**（xUnit Test Project），并在选项中把 xUnit 版本设为 **v3**。测试可以是模块中的函数，也可以是类的成员。像下面这样的名称，面板会照原样显示：

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

模块不要和项目同名。使用 xUnit v3 时，如果项目 `Tests` 中有模块 `Tests`，生成会失败并报错 FS0247。

## 调试 {#debug}

[调试](debugging.md)的用法和 C# 相同：断点、函数断点、日志消息、单步执行、调用堆栈、修改变量和异常。局部变量按 F# 的写法显示 F# 的值，例如：

| 值 | 显示为 |
|---|---|
| 记录 | `{ Name = "Ada" Age = 36 }`，下面列出各个字段 |
| 联合的一个分支 | `Circle 1.0` |
| option | `Some(Circle 1.0)` |
| 列表 | `Length = 2` |

跳出函数之后，还能看到它的返回值。

### 表达式要用 C# 写 {#expressions}

**监视**、**快速监视**、**控制台**和断点条件都按 C# 理解表达式，而不是 F#。程序在 F# 代码中暂停时，有三个运算符沿用 F# 的含义：

| 运算符 | 含义 |
|---|---|
| `n = 2` | 比较，与 F# 相同。也可以写 `n == 2` |
| `n <> 2` | 不等于。也可以写 `n != 2` |
| `n <- 2` | 把 `n` 的值改为 2 |

其他内容都用 C# 写：

| F# 的写法 | 请写成 |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` 或 <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### 其他限制 {#debug-limits}

- 在 `async` 块中，只能看到后面的代码还会用到的值。在 `task` 块中，请展开**局部变量**中的 `this`，或者在**监视**中输入名称。
- C# 在程序暂停时会在行尾显示变量的值，F# 没有这个功能。
- **逐语句**进入函数之前，有时要比 C# 多按一次。

## 分析器 {#analyzers}

编辑器会标记多余的括号和被 `#if` 排除的代码。它不会加载包中的 F# 分析器（例如用 FSharp.Analyzers SDK 编写的分析器），也没有选项可以打开它自己的更多检查。你仍然可以在**终端**面板或生成过程中运行 `fsharp-analyzers` 工具；我没有试过。

## 类型提供程序 {#type-providers}

项目引用的类型提供程序，编译器和语言服务器都会加载。我没有试过 FSharp.Data 这样的真实类型提供程序，所以无法说明补全效果如何。在你编辑代码时，类型提供程序就会运行包中的代码，因此只在你[信任](workspace-trust.md)这个项目时才打开它。

## 试过哪些内容 {#what-was-tried}

环境是搭载 Apple 芯片的 macOS 和 .NET SDK 11，使用 6.0.0 的测试版自带的语言服务器和调试器，但没有通过 IDE 的窗口操作。样例是一个有三个文件的控制台应用和一个 C# 库。本页关于编辑、C# 项目、格式化、调试和表达式的内容都这样试过，另外还运行了一个 xUnit v3 测试项目。文件的顺序、测试的名称、从 F# 转到 C# 和 Visual Basic 文件、补全列表中用于选用条目的按键，以及在 .NET 10 和 11 上把代码发送到 F# Interactive，由 OpenDevelop 自己的测试覆盖。

在 Ubuntu 上，在 IDE 的窗口中用键盘和鼠标试过：项目和脚本中的补全、悬停提示、行内提示和错误标记，用灯泡补上 `open` 行，在 F# 中以及到 C# 文件的**转到定义**，查找引用，重命名，移动文件，关于 Fantomas 的提示，把一行发送到 F# Interactive，断点，局部变量，**监视**中的比较，单步进入 C#，以及运行 xUnit v3 测试。灯泡的其他条目、用**添加 > 新建项**创建的文件、灰色显示、按 Enter 后多缩进一级和 `<-` 比 macOS 上的那次试用更新，没有在窗口中试过；其中后两项由测试覆盖。
