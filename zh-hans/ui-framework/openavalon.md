# OpenAvalon

[OpenAvalon](/zh-hans/openavalon/) 是由 LeXtudio 开发的开源 .NET UI 框架。它将熟悉的 WPF 应用模型带到桌面、移动端和浏览器。OpenDevelop 使用 OpenAvalon，其他应用也可以独立使用它。开发包是预览版本，兼容性取决于应用和平台。

OpenAvalon 建立在 Wiesław Šoltés 的三个实验项目的代码之上，我们很感谢。此后 LeXtudio 独立开发了它。它是一个有自己的包的独立框架，包名为 `OpenAvalon.*`，使用它的程序不引用那些项目。

## 文字如何绘制 {#how-text-is-drawn}

布局和字形位置来自 OpenAvalon 自己的图形引擎，所以文字在每个系统上的排版相同。字形的像素可以使用操作系统自己的光栅化器：

| 系统 | 字形光栅化器 |
|---|---|
| macOS | Core Text，带字体平滑 |
| Linux | FreeType，用于库存在的 64 位系统 |
| Windows | Windows 自己的文字引擎（DirectWrite），与微软的 WPF 相同。OpenAvalon 自己的渲染器在那里是可选模式，绘制灰度文字，没有 ClearType |

macOS 和 Linux 上的原生字形光栅化由程序决定：在程序用 `ProGPU.Wpf.UseNativeGlyphRasterization` 设置打开之前，它是关闭的。OpenDevelop 在 macOS 上把它作为一个选项提供。没有它，或者库缺失时，OpenAvalon 使用自己的光栅化器。我没有为本页在每个系统上比较这三者。字体和输入法的可用性因平台而异。OpenDevelop 的文字设置见[字体、颜色和主题](/zh-hans/manual/appearance#editor-font)。

## 在一个程序里同时用 WPF 和 Windows Forms {#wpf-and-windows-forms-in-one-program}

一个程序可以同时使用两个框架，仓库里有这样的示例（`WpfWinFormsHello`）。它们共用下面栈的一部分，但还不是全部：

| 层 | 状态 |
|---|---|
| 文字和渲染 | 共享：两个框架都通过 `OpenAvalon.Rendering` 和 `OpenAvalon.Text`（字体、整形、字形光栅化、富文本）绘制 |
| 输入法和文件对话框 | 共享：同一份代码同时服务 WPF 和 Windows Forms |
| WebView2 | 共享：WPF 和 Windows Forms 控件建立在同一个 WebView2 核心上 |
| macOS 上的辅助功能 | 共享：一个通向原生辅助功能 API 的桥接同时服务两者 |
| 运行时程序集 | 共享：`System.Private.Windows.Core` 和 Accessibility 只有一份 |
| 剪贴板，以及与其他程序之间的拖放 | 从 12.0.0-preview.225 起共享。在 Windows 上，WPF 保留自己的剪贴板代码 |
| 窗口和弹出窗口、显示器、消息框、颜色和字体对话框 | 尚未共享：每个框架各有自己的 |
| `WindowsFormsHost`（WPF 中的 Windows Forms） | 在 macOS 和 Linux 上可用（arm64、Wayland 和 X11）。在 Windows 上，被承载的窗体显示在 WPF 窗口中；其中的输入、焦点和调整大小没有检查 |

这些内容来自仓库的支持矩阵，我没有为本页运行示例。“富文本是共享的”是文字栈的设计，我没有单独检查。

## 被大型程序每天使用 {#used-every-day-by-a-large-program}

OpenDevelop 是一个大型 WPF 程序：一个带停靠、代码编辑器、设计器、终端、调试器和许多工具窗口的 IDE。它在 Windows、macOS 和 Linux 上运行在 OpenAvalon 之上，它自己的测试会启动真正的 IDE 并驱动它：这些测试在持续集成中运行于 Windows 和 Linux，在 macOS 上运行于开发者自己的 Mac。所以布局、输入、文字、弹出窗口或窗口方面的问题会先在 OpenDevelop 中暴露，并在 OpenAvalon 中修复。这比框架自带的示例用得更多。但它不能代替你在每个目标平台上测试自己的程序。

## OpenAvalon 提供什么 {#what-openavalon-provides}

除了在桌面上运行 WPF 和 Windows Forms 程序之外，OpenAvalon 还提供：

| 功能 | 它给你什么 | 状态 |
|---|---|---|
| XAML 源生成器 | 把 XAML 编译成代码，在提供数据类型时使用类型化的绑定路径 | 已在 Windows、macOS、Linux、iOS 和 Android 上运行 |
| C#、Visual Basic 和 F# 同等对待 | SDK 为三者都提供启动代码。XAML 源生成器用同一个生成器（写出 Visual Basic）支持 Visual Basic，用 MSBuild 工具支持 F#。F# 路线没有 C# 表达式，也没有热重载 | F# 示例，以及使用生成器和使用编译后 XAML（BAML）的 Visual Basic 示例，都在 macOS、Windows 和 Linux（x64 和 ARM64）上打开了窗口。能否正确绘制只在 macOS 上检查过 |
| NativeAOT | 编译后的 XAML，对受支持的应用路径做原生发布 | 在 Apple 芯片的 macOS 上有原型；在 iOS 上，一个应用经过提前编译，在模拟器和一台 iPad 上运行过；其他平台只是计划。并非所有 WPF 功能都能用于裁剪或 AOT |
| 移动端 | 运行共享应用的 iOS 和 Android 入口 | 在 iOS 模拟器和 Android 模拟器上运行过，所以手机上是预览。Android 真机上的帧节奏和签名后的商店版本没有试过 |
| 浏览器 | 浏览器入口：同一个 WPF 视图，在 WebAssembly 里的 WebGPU 画布上，基于 .NET 11，发布用 Mono AOT。输入、剪贴板、触摸、鼠标光标和输入法（通过 TextCore）从页面转发 | 预览。入口没有辅助功能、Web 视图、打印、文件对话框或 Windows Forms。在 macOS 的 Chromium 和 Safari 以及 iPhone 的 Safari 中试过（使用 Mono AOT 和 Brotli，首帧约 12 秒）。需要 `wasm-tools` 工作负载，以及支持 WebGPU 和 WebAssembly exnref 的浏览器（Chrome 137 或更新）。没有试过：Firefox、真实的 Android 手机，以及带 GPU 的 Linux 桌面。浏览器没有系统字体，所以面向中文、日文或韩文的应用要自带字体 |
| Web 内容 | `WebBrowser` 控件，使用系统的 Web 视图 | 在 macOS、iOS 和 Android 上可用；Linux 上不可用。它没有 `Document`，它的页面位于窗口中 WPF 所绘制的其他一切之上 |
| WebView2 | 微软命名空间中的 WebView2 API，名为 `OpenAvalon.Web.WebView2.*`（Core、WPF、Windows Forms），建立在系统的 Web 视图之上。它是微软 API 的子集（核心的 127 个类型中的 37 个），所以只有使用该子集的代码才能原样编译。WPF 和 Windows Forms 的 `WebBrowser` 都运行在它上面 | 从 preview.199 起：macOS、iOS 模拟器、Android 模拟器和 Windows（x64 和 ARM64），支持 cookie、宿主对象、权限、下载和新窗口。在 Windows 上，WPF 示例通过了 42 项检查中的 40 项；没通过的两项都与下载有关，下载功能已包含，但没有完全检查。Windows Forms 控件没有在 Windows 上试过。Linux 和浏览器没有后端 |
| 剪贴板和拖放 | WPF 和 Windows Forms 程序可以与其他程序交换文本、HTML、RTF、图片、文件和自定义格式 | 从 12.0.0-preview.225 起，用于 Windows、macOS 和 Linux。在手机和浏览器中，不能与其他程序相互拖放。限制见 [OpenAvalon 的说明](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md)（英文）。在 Windows 上用一个 WPF 程序和一个 Windows Forms 程序试过：粘贴截图工具中的图片，以及从文件资源管理器拖入文件。没有试过其他格式、从程序中向外拖，以及 macOS 和 Linux |
| WPF 的打印 | macOS 和 Linux 上用 CUPS，iOS 和 Android 上用系统的打印界面 | 在这些系统上运行过。Windows Forms 只能在 Windows 上打印 |
| 辅助功能 | 从 WPF 自动化对等体到原生辅助功能 API 的平台桥接 | 在 Windows、macOS、iOS 和 Android 上是部分支持，Linux 和浏览器中没有。还没有屏幕阅读器验证过它。请用你要支持的辅助技术测试 |
| `WindowsFormsHost` | 在 WPF 中承载 Windows Forms | 在 macOS 和 Linux（arm64）上可用。在 Windows 上，被承载的窗体会显示；其中的输入、焦点和调整大小没有检查 |

具体示例及其测试过的配置，请参阅 [OpenAvalon 仓库](https://github.com/lextudio/openavalon/tree/main/samples)（英文）。

## 获取包 {#get-the-packages}

[使用 OpenAvalon 包](use-openavalon.md)介绍包源、SDK 版本和 XAML 源生成器。

## 报告问题 {#report-a-problem}

请在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue，并注明包版本、操作系统、架构和可复现问题的小程序。
