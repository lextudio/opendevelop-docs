# C# 和 F# 交互窗口

交互窗口会立即运行你输入的代码，不需要项目。适合试一个表达式，或者试文件里的几行代码。OpenDevelop 有 **C# Interactive** 和 **F# Interactive**，都在[**终端**](terminal.md)面板中。

从 6.0.0 起，OpenDevelop 自带这两种窗口。更早的版本没有 C# Interactive；它们的 F# Interactive 需要 .NET Framework 的 `fsi.exe`，所以在 macOS 和 Linux 上不能用。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[即时试用 C#](walkthroughs/csharp-interactive.md)、[学习 F#](walkthroughs/learn-fsharp.md)。
<!-- /walkthroughs -->

## 打开交互窗口 {#open}

选择**视图 > C# Interactive** 或**视图 > F# Interactive**。它使用在**工具 > 选项 > .NET SDK** 中选定的 .NET SDK，参见 [.NET SDK](dotnet-sdks.md)。工作文件夹是已打开的解决方案所在的文件夹，或已打开的文件夹。

交互窗口会运行代码，所以文件夹处于受限模式时不会启动。参见[工作区信任](workspace-trust.md)。

## 输入代码 {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- 在 C# 中，省略最后的分号就会显示表达式的值。以分号结尾的行什么也不显示。
- 定义过的内容，后面输入的代码可以继续使用。
- 没有写完的代码会在下一行继续，行首显示一个点。写完整后就会运行。
- C# Interactive 已经引入新建控制台项目所用的命名空间，所以 `List<int>` 或 `File` 不需要 `using`。
- 在 F# 中，用 `;;` 结束输入。

## 从编辑器发送代码 {#send-code}

在 C# 或 F# 文件中选中代码，按 **Alt+Enter**，或者在编辑器的右键菜单或**编辑**菜单中选择**发送到 C# 交互窗口**或**发送到 F# 交互窗口**。在 Mac 上，Alt 就是 Option 键。

没有选中内容时，OpenDevelop 发送光标所在的行，并把光标移到下一行，因此可以反复按键，逐行运行一个文件。交互窗口没有打开时会自动打开，键盘焦点留在编辑器中。对于 F#，OpenDevelop 会自动加上 `;;`。

C# Interactive 不了解你的项目：它没有引用项目自己的类型，也没有引用项目的包。

## C# Interactive 的命令 {#commands}

| 命令或按键 | 作用 |
|---|---|
| `#help` | 列出命令，并显示工作文件夹和 .NET 版本 |
| `#reset` | 清除所有内容，重新开始 |
| `#clear` | 清空屏幕 |
| `#r "path.dll"` | 添加引用 |
| `#load "file.csx"` | 在交互窗口中运行一个文件 |
| `#exit` | 结束 |
| Tab | 补全名称 |
| Alt+Up、Alt+Down | 上一条和下一条输入 |
| Ctrl+C | 停止正在运行的代码 |

按 Ctrl+C 后，如果代码在两秒内没有停止，C# Interactive 会重新启动，变量也会丢失。死循环就会这样。

F# Interactive 就是 SDK 中的 `dotnet fsi`。`#help;;` 列出它的命令，`#quit;;` 结束它。再次发送代码会启动一个新的。

需要在断点处停下时，请改为调试文件：参见 [C# 基于文件的应用](projects.md#file-based-apps)。

## 我试过的内容 {#what-i-tried}

在搭载 Apple 芯片的 macOS 和 .NET SDK 11 上，用 6.0.0 的测试版试过：两个交互窗口、在两种语言中用 Alt+Enter 逐行发送、一个 C# 错误和一个异常、`#help`、在死循环中按 Ctrl+C，以及在 `#quit;;` 之后再次启动 F# Interactive。没有试过 `#r`、`#load`、`#reset`、名称补全，也没有在 Windows 和 Linux 上试过。
