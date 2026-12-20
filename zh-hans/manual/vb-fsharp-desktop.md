# 用 Visual Basic 和 F# 开发 WPF 与 Windows 窗体

本页说明用 Visual Basic 或 F# 编写的 WPF 或 Windows 窗体项目中哪些功能可用。测试在 macOS 上用 .NET SDK 11 进行。设计器在 OpenDevelop 5.9.8 中试过，下文的生成结果用 `dotnet build` 命令和两个版本的 LibreWPF 与 LibreWinForms 得到。使用微软 WPF 或微软 Windows 窗体的项目只能在 Windows 上运行，没有试过。

## 模板 {#templates}

.NET SDK 为桌面程序提供这些模板：

| 模板 | 短名称 | 语言 |
|---|---|---|
| WPF Application、WPF Class Library、WPF Custom Control Library、WPF User Control Library | `wpf`、`wpflib`、`wpfcustomcontrollib`、`wpfusercontrollib` | C#、Visual Basic |
| Windows Forms App、Class Library、Control Library | `winforms`、`winformslib`、`winformscontrollib` | C#、Visual Basic |

两者都没有 F# 模板。`dotnet new wpf -lang "F#"` 没有创建出项目。

## 设计器 {#the-designer}

WPF 设计器支持 Visual Basic 项目。用 `dotnet new wpf -lang VB` 创建的、带有一个 `TextBlock` 和一个 `Button` 的窗口由 LibreWPF 设计宿主绘制出来，即使还没有第一次生成。[可视化设计器](designers.md#edit-a-window-or-a-form)中的步骤同样适用：

- 从**工具箱**面板拖来的按钮被添加到 XAML 中。
- 修改后的 `Content` 被写入 XAML。
- 事件步骤在 XAML 中添加了 `Click="Button_Click"`，并在 `MainWindow.xaml.vb` 中添加了这个方法：

```vb
Private Sub Button_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Windows 窗体设计器没有用 Visual Basic 窗体试过。

## 用 LibreWPF 和 LibreWinForms 生成 {#building-with-librewpf-and-librewinforms}

Visual Basic 或 F# 项目能否生成，取决于 Libre SDK 的版本。

**较旧的版本**是 0.1.0-preview.69，后面不带编号。它只向项目中添加 C# 文件，例如 `ProGPU.Wpf.Sdk.PortableBootstrap.cs`，Visual Basic 和 F# 编译器读不了这些文件。一个 Visual Basic 项目报告了 102 个错误，例如 BC30626 和 BC30037，一个 F# 项目以 FS0226 停止。

**较新的版本**是 0.1.0-preview.69.143.1。这是撰写本页时 OpenDevelop 源代码固定使用的版本。它用项目的语言编写启动代码。它在 macOS 上用 .NET SDK 11、`LibreWPF.Sdk` 和目标框架 `net10.0-windows` 试过：

| 项目 | 结果 |
|---|---|
| 带 XAML 的 Visual Basic WPF | 生成成功，程序持续运行了十二秒。 |
| 用代码创建窗口的 F# WPF | 生成成功，程序持续运行了十二秒。 |
| Visual Basic Windows 窗体 | 生成成功，程序持续运行了十二秒。 |
| F# Windows 窗体 | 生成成功。启动时以 “No LibreWinForms platform backend is registered” 停止，直到 main 中先调用 `ProGpu.Wpf.Sdk.PortableBootstrap.ensure ()`。加上这个调用后，它持续运行了十二秒。 |

表中的 Windows 窗体项目把 `LibreWPF.Sdk` 和 `<UseWindowsForms>true</UseWindowsForms>` 一起使用。我没有查看任何窗口，因为这次测试中无法截屏，所以表格只表明程序生成成功且没有停止。

F# 无法在程序加载时运行代码，所以在 143.1 和 149.1 版本中，使用 `LibreWPF.Sdk` 的 F# Windows 窗体程序必须以这个调用开头：

```fsharp
[<EntryPoint; STAThread>]
let main _ =
    ProGpu.Wpf.Sdk.PortableBootstrap.ensure ()
    // 在这里创建窗口
```

用代码创建窗口的 F# WPF 程序在 143.1 中不需要这个调用就能运行。对于 Windows 窗体，0.1.0-preview.69.151.1 版本（见下文）去掉了这个需要。

**单独使用 `LibreWinForms.Sdk`。** 在 0.1.0-preview.69.143.1 中，使用 `LibreWinForms.Sdk`（而不是 `LibreWPF.Sdk`）的 Visual Basic 项目生成失败，在 `LibreWinForms.ApplicationBootstrap.g.cs` 中出现同样的 BC30626 和 BC30037 错误。下一个版本 0.1.0-preview.69.149.1 修复了这个问题。它在 macOS 上用 .NET SDK 11 和目标框架 `net10.0`、`LibreWinForms.Sdk` 及 `<UseWindowsForms>true</UseWindowsForms>` 试过：

| 项目 | 结果 |
|---|---|
| Visual Basic Windows 窗体（`Sub Main`） | 生成成功，程序持续运行了十二秒。 |
| F# Windows 窗体 | 生成成功，程序持续运行了十二秒，main 中没有调用 `ensure ()`。 |

**151.1 版本不再需要这个调用。** 在 0.1.0-preview.69.151.1（ProGPU 0.1.0-preview.70.151.1）中，使用带 `UseWindowsForms` 的 `LibreWPF.Sdk` 的 F# Windows 窗体程序不调用 `ensure ()` 也能启动并持续运行十二秒，用代码创建窗口的 F# WPF 程序也是如此。OpenDevelop 开发者称，同时使用 WPF 和 Windows 窗体的程序以及 XAML 源代码生成器的场景也能工作；这两项我没有试过。他们说，仍然调用 `ensure ()` 也不会有害处。

149.1 和 151.1 版本发布在 lextudio 的 GitHub Packages 上。OpenDevelop 源代码仍固定使用较旧的版本，所以 IDE 本身还没有使用它们。

没有试过：带 XAML 的 F#、Windows、Linux，以及 Windows 上的微软 WPF 或微软 Windows 窗体。读者如何获取 143.1、149.1 和 151.1 版本也没有核实。
