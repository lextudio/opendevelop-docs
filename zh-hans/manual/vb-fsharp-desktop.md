# 用 Visual Basic 和 F# 开发 WPF 与 Windows 窗体

WPF 和 Windows 窗体程序也可以用 Visual Basic 或 F# 编写。使用 [OpenAvalon](../ui-framework/openavalon.md) 时，程序可以在 Windows、macOS 和 Linux 上运行。本页说明每种语言有哪些功能可用。F# 的其他内容见 [F# 项目](fsharp.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[第一个 WPF 程序](walkthroughs/first-wpf-program.md)、[第一个 Windows Forms 程序](walkthroughs/first-windows-forms-program.md)、[学习 Visual Basic](walkthroughs/learn-visual-basic.md)。
<!-- /walkthroughs -->

## 模板 {#templates}

| 模板 | 短名称 | 语言 |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#、F#、Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#、F#、Visual Basic |
| .NET SDK 的 WPF 应用程序和 WPF 库，用于微软 WPF | `wpf`、`wpflib`、`wpfcustomcontrollib`、`wpfusercontrollib` | C#、Visual Basic |
| .NET SDK 的 Windows 窗体应用和库，用于微软 Windows 窗体 | `winforms`、`winformslib`、`winformscontrollib` | C#、Visual Basic |

选择**文件 > 新建 > 解决方案**，在搜索框中输入 `openavalon`，就能找到前两个。.NET SDK 自带的模板都没有 F# 版。

用 .NET SDK 模板创建的 Visual Basic 项目只需改一处，即项目文件的第一行：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

更多说明见[迁移程序](../ui-framework/migrating.md)。

## 设计器 {#the-designer}

| | WPF | Windows 窗体 |
|---|---|---|
| Visual Basic | 可用，包括事件 | 可用，包括事件 |
| F# | 可用，包括事件 | 不可用，请用代码编写窗体 |

在 Visual Basic 窗口中，新按钮被写入 XAML；事件步骤在那里写入 `Click="okButton_Click"`，并在 `MainWindow.xaml.vb` 中写入这个方法：

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

在 Visual Basic 窗体中，设计器把按钮、它的文字和事件写入 `Form1.Designer.vb`，把空方法写入 `Form1.vb`。操作步骤见[可视化设计器](designers.md#edit-a-window-or-a-form)。

## F# 窗口中的事件 {#events-in-an-f-window}

F# 没有分部类。生成过程根据 `MainWindow.xaml` 创建整个 `MainWindow` 类，所以事件方法要写在继承它的类里：

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

启动程序时要用这个类，而不是 `MainWindow`。每个带 `x:Name` 的元素都是窗口的字段，所以也可以在代码中附加事件：`window.okButton.Click.Add(fun _ -> ...)`。

设计器的事件步骤会在继承窗口的类中添加方法，并在 XAML 中写入 `Click="okButton_Click"`。一次**撤消**会同时取消这两处修改。新方法暂时什么都不做：

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

**OpenAvalon WPF Application** 模板带有这样的类，即 `MainWindow.fs` 中的 `MainWindowCode`，`Program.fs` 用它启动程序。以前创建的项目没有这样的类，这时设计器不会改动 XAML，并会提示要添加哪一行。写好这个类，改用它启动程序，然后重新选择事件。

也可以在事件列表中[自己输入方法的名称](designers.md#event-names)，设计器会用同样的方式添加这个名称的方法。

没有这个方法时，程序仍能生成，但启动时会停止，并提示 “Method 'MainWindow.okButton_Click' not found”。从 OpenAvalon 12.0.0-preview.225 起，生成时会出现警告 `LWXSG1004`，指出 XAML 中的行、方法的名称和需要它的类。我在用新模板创建的项目中看到了这个警告，添加方法后它就消失了。在 macOS 上的 6.0.0 测试版中，设计器也能把方法添加到 `MainWindowCode`，程序可以生成并启动。

## 用 OpenAvalon 生成 {#building-with-librewpf-and-librewinforms}

在搭载 Apple 芯片的 macOS 上，使用 .NET 11 和 `OpenAvalon.Sdk` 12.0.0-preview.242，这些项目都能生成。使用 12.0.0-preview.220 时，我还启动过它们，并持续运行了十二秒：

| 项目 | 语言 |
|---|---|
| `openavalon.wpf` | Visual Basic、F# |
| `openavalon.winforms` | Visual Basic、F# |
| 改过第一行的 `wpf` | Visual Basic |
| 改过第一行的 `winforms` | Visual Basic |

设计器和 F# 窗口的事件是用 6.0.0 的测试版，通过 IDE 的自动化功能试的。没有试过 Windows 和 Linux，也没有试过只能在 Windows 上运行的微软 WPF 或微软 Windows 窗体项目。
