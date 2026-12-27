---
description: 不用安装，直接在 Chrome 或 Edge 里使用免费的 OpenDevelop IDE。介绍哪些功能可用、哪些不可用，文件保存在哪里，以及怎样避免丢失文件。
---

# 网页版 OpenDevelop

网页版就是在网页里运行的 IDE：[ide.opendevelop.net](https://ide.opendevelop.net/)。什么都不用安装，连 .NET 也不用。服务器只负责发送文件，编辑器、编译器和你的程序都在你电脑上的浏览器里运行。

::: warning 这是预览版
它是比 OpenDevelop 6.0.0 RC11 更新的开发版，不如桌面版稳定。请把重要的项目放在[电脑的文件夹](#where-your-files-are)里。日常工作请[安装 OpenDevelop](installation.md)。
:::

## 完全开源，没有隐藏的后台 {#open-source}

- **任何人都可以获取代码。** OpenDevelop 以 MIT 许可证开源，网页版也一样：这里是[它的源代码](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)，这里是[做好的网站](https://github.com/lextudio/opendevelop-web)。你可以阅读、生成和修改它，也可以[放到自己的服务器上](web-server.md)。网站仓库的提交历史写明了每次更新是用 OpenDevelop 的哪个提交生成的。
- **在一个网页里完成开发。** 创建、编辑、设计、生成、运行和调试程序，都在这里进行。每种项目能做什么，见[下面的表格](#project-types)。
- **一切都在浏览器的沙盒里运行。** IDE、编译器和你的程序都是 WebAssembly，运行在 Chrome 或 Edge 里。服务器只发送文件，不做别的事：不需要账号，网页背后也没有接收你代码的服务。

这些你都可以自己检查：打开浏览器的开发者工具，查看**网络**选项卡。除了网站本身，IDE 只在搜索或还原包时联系 nuget.org 和你添加的包源。你运行的程序可以自己联系其他服务器。参见[隐私页面](../privacy.md#opendevelop-in-the-browser)。

## 需要准备什么 {#what-you-need}

- 电脑上较新的 Chrome 或 Edge，并启用图形加速。Firefox、Safari 和手机都不能用。
- 第一次访问需要较好的网络：窗口出现之前大约要下载 90 MB；第一次打开项目时，还要为 .NET SDK、生成过程和 C# 服务再下载大约 130 MB。这两个数字是根据网站的文件计算的。浏览器会保存这些文件，以后启动会更快。

如果浏览器缺少什么，网页会在开始大量下载之前告诉你。

## 试试示例 {#try-a-sample}

1. 选择**文件 > 打开 > 项目/解决方案**。窗口一开始就在 `samples` 文件夹里。
2. 打开 `Menu`，选择 `Menu.csproj`。OpenDevelop 会问你是否信任这个文件夹，请选择**信任此文件夹**。
3. 按 Ctrl+F5。程序生成后会在**终端**面板里运行，并询问你的名字。
4. 要调试它，请在 `Program.cs` 中设置断点，然后按 F5。参见[调试](debugging.md)。

其他示例是 `FSharp`、`VisualBasic` 和 `Mouse`。

## 能使用哪些项目 {#project-types}

**文件 > 新建 > 解决方案**里提供前四种项目，还有在这里不能使用的 **Node Project**。新建的控制台程序和类库面向 .NET 11；新建的 WPF 程序面向 .NET 10，除非你选择了别的 **Framework**。两种都能运行。

| 项目 | 编辑 | 生成 | 设计 | 运行 | 调试 |
|---|---|---|---|---|---|
| **Console App**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 可以，在**终端**面板里 | 可以 |
| **Class Library**（C#、Visual Basic 或 F#） | 可以 | 可以 | | 由使用它的程序运行 | 通过使用它的控制台程序调试 |
| **OpenAvalon WPF Application**（C# 或 Visual Basic） | 可以 | 可以 | 可以 | 可以，在[单独的标签页](#run-a-wpf-program)里 | [可以](#debug-a-wpf-program) |
| **OpenAvalon WPF Application**（F#） | 可以 | 可以 | 没有试过 | 可以，在[单独的标签页](#run-a-wpf-program)里 | [可以](#debug-a-wpf-program) |
| OpenAvalon Windows 窗体项目 | 可以，以文本形式 | 可以 | 不可以 | 不可以 | 不可以 |
| 测试项目（xUnit、NUnit、MSTest） | 可以 | 可以 | | 不可以 | 不可以 |
| ASP.NET Core 和 Node.js | 以文本形式 | 不可以 | | 不可以 | 不可以 |

后三种项目可以打开已有的，但要运行它们，请用[桌面版](installation.md)。

## 创建第一个项目 {#make-a-project}

这里的步骤与[桌面版的步骤](first-project.md)不同。

1. 选择**文件 > 新建 > 解决方案**，选中 **Console App**，然后选择 **Next**。如果列表很短，说明它只显示你用过的模板，请选择 **All project types**。
2. 输入名称 `HelloWorld`。位置可以保留 `/home/OpenDevelop Projects`，它在浏览器里；也可以填 `/folders` 下面你电脑上的文件夹，参见[下一节](#open-a-folder-of-your-computer)。
3. 保持**创建解决方案的目录**选中，然后选择**创建**。直接放在 `/home` 或 `/folders` 里的项目不能生成。
4. 第一次创建项目时，网页会下载 .NET SDK，并显示 **Loading the .NET SDK…**。请等到项目出现在**项目**面板里。
5. 按 Ctrl+F5。程序生成后会在**终端**面板里运行，因为这里没有控制台窗口。
6. 按 F5 调试。这个调试器是专为浏览器制作的，功能[比桌面版少](#what-does-not-work)。

Chrome 和 Edge 会保留一些快捷键，例如 Ctrl+N、Ctrl+T 和 Ctrl+W。这些命令请用菜单执行。

## 运行 WPF 程序 {#run-a-wpf-program}

按 Ctrl+F5，或选择**调试 > 运行（不调试）**。程序会在浏览器的新标签页里打开。

- 如果没有打开标签页，说明浏览器拦截了它。这时 IDE 的网页里会出现一个 **Show** 加程序名称的链接，点击它即可。
- 程序的所有窗口都在这一个标签页里。关闭最后一个窗口或关闭标签页，程序就会结束。
- 程序这样结束时，它修改过的文件会回到 IDE。如果从 IDE 里停止程序，这些修改会丢失。
- 后台的标签页会暂停，所以查看 IDE 时，没有在调试的程序会停在原处。
- 窗口由网页自带的 OpenAvalon 绘制，而不是项目中指定的版本。

### 调试 WPF 程序 {#debug-a-wpf-program}

按 F5。程序会在单独的浏览器窗口里打开，方便你把它放在 IDE 旁边。断点、局部变量和单步执行的用法与控制台程序相同。程序停下时，它的窗口不接受输入。按 Shift+F5 会结束程序并关闭它的窗口。

**调试 > 中断**只有在程序的窗口里发生了什么时才会让 WPF 程序停下，例如你点击了一个按钮。

在 F# 项目里，XAML 的错误只出现在生成的输出里，**错误列表**面板只会说生成失败。

## 打开电脑上的文件夹 {#open-a-folder-of-your-computer}

1. 选择**文件 > 打开 > 项目/解决方案**，然后选择 **Open a folder of this computer...**。也可以把文件夹拖到网页上。
2. 浏览器会询问是否允许网页查看和修改这些文件，请选择允许。
3. 文件夹会出现在 `/folders` 里，名称不变。从那里打开你的项目。

你保存的内容会写入磁盘，其他程序在那里做的修改也会进入网页。如果两边都改了同一个文件，OpenDevelop 会询问保留哪一个。如果你删除了十个以上的文件，它会先询问，再从磁盘上删除。

- `bin`、`obj`、`.git` 和 `node_modules` 不同步。
- 一个文件夹最多可以有 20,000 个文件，总大小不超过 1 GB。超过 100 MB 的文件会被略过。
- 下次访问时，浏览器可能会再次请求许可。

## 文件保存在哪里 {#where-your-files-are}

| 文件 | 位置 | 什么时候会丢失 |
|---|---|---|
| 你打开的电脑文件夹 | 在你的磁盘上 | 与其他程序的文件一样 |
| 其他所有内容：新建的项目、包、设置 | 在这台电脑的这个浏览器里，只属于这个地址 | 删除浏览器中 `ide.opendevelop.net` 的数据，或关闭无痕窗口时 |

服务器上不保存任何内容，所以丢失的文件谁也找不回来，在其他浏览器或电脑上也看不到它们。要把项目从浏览器移到磁盘，请先打开电脑上的一个文件夹，再在**终端**面板里复制项目，例如 `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`。

请只用一个标签页。在第二个标签页里，网页会提示 OpenDevelop 已在另一个标签页中打开，那里的修改不会保存。

## 可以使用的功能 {#what-works}

- 编辑 C# 和 Visual Basic，有补全和错误提示。F# 只有语法着色。
- 生成、运行和调试 C#、Visual Basic 和 F# 控制台程序，可以使用条件断点、单步执行、调用堆栈、变量和异常。
- 设计 WPF 窗口，适用于使用 [OpenAvalon](../ui-framework/use-openavalon.md) 的项目；用 C#、Visual Basic 和 F# 编写的程序都可以[运行和调试](#run-a-wpf-program)。没有用 F# 项目试过设计器。
- 从 nuget.org 还原 NuGet 包。其他包源只有允许网页读取（CORS）时才能用。
- 用[反编译器](assemblies.md)查看程序集。
- 使用**终端**面板里的一小组命令，包括 `dotnet build` 和 `dotnet run`。输入 `help` 可以查看其他命令。使用 `dotnet build` 时，请给出项目的完整路径，例如 `dotnet build /home/Projects/Hello/Hello.csproj`；否则命令会失败，并显示 `DllNotFoundException: libc`。

## 与桌面版相比缺少什么 {#what-does-not-work}

- **你的程序：** 不能运行 Windows 窗体和 ASP.NET Core 程序；程序不能启动其他程序，也不能打开网络套接字。没有 `dotnet publish`，发布程序请用桌面版。不能运行没有项目的 C# 文件。
- **设计器：** 没有 Windows 窗体设计器，窗体会以文本形式打开。
- **调试器：** 没有热重载，不能附加到程序，没有内存转储，不能设置下一条语句，监视表达式中不能使用 lambda，也不能进入没有符号的代码，例如 .NET 本身。
- **测试：** “单元测试”面板不能运行测试。
- **工具：** 没有 Git、聊天、C# 和 F# Interactive、Android 和 iOS 工具，以及其他语言的语言服务器。不能安装插件。
- **SDK：** 网页自带一个 .NET 11 SDK，不能选择其他 SDK。

## 判断操作系统的项目文件 {#msbuild}

项目文件里可以有针对操作系统的条件，也可以有启动其他程序的步骤。在网页版里，MSBuild 看到的是：

| 表达式 | 值 |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`，换成 `'Linux'` 或 `'OSX'` 也一样 | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

目录分隔符是 `/`。在这里请不要依赖 `$(NETCoreSdkRuntimeIdentifier)`：它的值与浏览器无关，而且可能会变。

因此，`'$(OS)' != 'Windows_NT'` 这样的条件会成立，但网页里没有 shell，也没有系统命令。`Exec` 任务，或者其他要启动 Git、npm 等程序的任务，会失败并报错 MSB6003，提示无法运行 `sh`。如果设置了 `ContinueOnError="true"`，它只是一条警告，生成会继续。

如果只想在网页版里跳过这样的步骤，可以判断是否在浏览器里：

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

在桌面版里，这个步骤照常运行。上面的值、这个条件和这个错误，我于 2026 年 12 月 26 日在公开的网站上用 .NET SDK 11.0.101 核实过；这个条件我也在 macOS 上试过，步骤会运行。

## 只运行你信任的代码 {#only-run-code-that-you-trust}

程序只能得到当前打开的解决方案的文件。但它和 IDE 使用同一个地址，其中如果有直接使用浏览器功能的代码，就能读取和修改浏览器为这个地址保存的所有内容，包括你在那里的其他项目和设置。所以运行别人的项目之前，请先看看它的代码，和在桌面版里一样。参见[为什么 OpenDevelop 会询问是否信任文件夹](workspace-trust.md)。

## 如果它停止运行 {#if-it-stops}

- 如果 OpenDevelop 因错误而停止，网页会自动重新启动。如果三分钟内发生两次，它会提供 **Start again** 和 **Start with nothing open** 两个按钮。
- 等待输入的控制台程序可能自己结束，代码为 134。我启动四次，遇到了两次。再启动一次即可。
- 已保存的文件会保留。没有保存的文字也会恢复，关闭标签页后再打开也一样。无法恢复的文字会放在 `/home/unsaved-` 开头、后面带时间的文件夹里。
- 网站有新版本时，网页会告诉你。选择 **Load it now** 会保留你的文件。

## 使用自己的服务器 {#use-your-own-server}

你可以[把网页版放到自己的服务器上](web-server.md)，例如由自己决定何时更换版本。

## 许可证和隐私 {#licenses-and-privacy}

请看网页所含全部内容的[许可证（英文）](https://ide.opendevelop.net/licenses/)，以及[隐私页面](../privacy.md#opendevelop-in-the-browser)。

## 试过什么 {#what-was-tried}

2026 年 12 月 23 日，我在 macOS 上用 Chrome 试过一个开发版：示例，三种语言的生成、运行和断点，电脑上的文件夹，反编译器，更新包，重新加载后已保存的文件，以及第二个标签页。2026 年 12 月 26 日，我在 macOS 上用另一个程序里内嵌的浏览器（基于 Chromium）试过公开的网站：C# 示例的断点和单步，新建控制台项目，**终端**面板里的命令，以及新建 C# 的 WPF 项目。我在 XAML 里修改了它的窗口，在设计器里看到了变化，运行了程序，并在按钮的点击事件处理程序里设置断点调试。重新加载后，文件都还在。这个浏览器不能打开电脑上的文件夹，也没有自动打开程序的标签页，所以这两项我没有在公开的网站上试过。

开发者也用 Ardia（另一个基于 Chromium 的浏览器）在公开的网站上运行并调试过 C# 的 WPF 程序。F# 的 WPF 程序，他们是在网站发布之前，用做好的网站运行和调试的。他们没有调试过 Visual Basic 的 WPF 程序。本页的其他内容来自网页版的源代码及其开发者，他们的自动测试也包括 WPF 设计器和运行 WPF 程序。没有试过 Edge、Windows 和 Linux。
