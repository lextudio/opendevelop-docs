# OpenAvalon

[OpenAvalon](/zh-hans/openavalon/) 是 WPF 和 Windows Forms 的开源发行版，由 LeXtudio 维护。它将熟悉的应用模型带到桌面、移动端和浏览器。OpenDevelop 使用 OpenAvalon，其他应用不依赖 OpenDevelop 也能使用它。开发包是预览版本，兼容性取决于应用和平台。

OpenAvalon 整合了 Wiesław Šoltés 的三个开源项目 LibreWPF、LibreWinForms 和 ProGPU 的代码，并加入我们自己的设计和补丁。我们感谢这些项目，会吸收它们的新成果，也把自己的改动提交回去。包名为 `OpenAvalon.*`，彼此配套，所以你的程序只需要引用它们。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[让 WPF 或 Windows Forms 程序在各个系统上运行](../manual/walkthroughs/move-to-openavalon.md)。
<!-- /walkthroughs -->

## 文字如何绘制 {#how-text-is-drawn}

布局和字形位置来自 OpenAvalon 自己的图形引擎，所以在每种方式下，换行的位置都相同，不同的只是字形的像素。这些像素可以来自系统的光栅化器，看起来与系统中其他程序的文字一样；也可以来自 OpenAvalon 自己的光栅化器（ProGPU），在每个系统上看起来都相同。

在 Windows 上，这里说的是由 OpenAvalon 自己的渲染器绘制的窗口，这是一种可选模式。普通的 WPF 窗口在那里使用 WPF 自己的渲染器。

| 系统 | 方式 | 适合 | 限制 | 如何使用 |
|---|---|---|---|---|
| Windows | **ClearType**，由 DirectWrite 提供：红、绿、蓝分别计算覆盖 | 在普通液晶屏上以 100% 显示时文字最清晰，也是 WPF 程序通常的样子 | 需要不透明的窗口。放大后能看到彩色边缘，截图中也一样 | Windows 中打开了 ClearType 时默认使用；`UseClearType` = `true` |
| Windows | **灰度**，由 DirectWrite 提供：每个像素只有一个覆盖值 | 没有彩色边缘。在透明窗口和缓存的图层中也正确。与 WinUI 的样子相同 | 以 100% 显示时比 ClearType 稍软 | Windows 中关闭了 ClearType 时默认使用；`UseClearType` = `false` |
| macOS | **Core Text**，带字体平滑：每个像素只有一个覆盖值 | 接近原生 Mac 程序，笔画稍粗。没有彩色边缘。支持可变字体 | 与同一程序在其他系统上的样子不同 | `UseNativeGlyphRasterization` = `true` |
| Linux，64 位 | **FreeType**，不使用字体微调，笔画略微加粗 | 接近其他 Linux 程序 | 需要 `libfreetype.so.6`。可变字体由 OpenAvalon 绘制 | `UseNativeGlyphRasterization` = `true` |
| 全部 | **OpenAvalon 自己的方式** | 在每个系统上样子相同 | 与系统中的其他程序不同 | macOS 和 Linux 上的默认方式；在 Windows 上设置 `UseNativeGlyphRasterization` = `false`。在 iPad、Android 和浏览器中，目前只有这一种方式 |

如何选择：

- 普通的桌面程序，**在 Windows 上什么都不用设置**。窗口透明，或者要为程序制作图片时，在那里**选择灰度**。
- 如果希望程序在 macOS 和 Linux 上与其他程序的样子一致，请**打开系统的光栅化器**。OpenDevelop 在这两个系统上都是这样做的；在 macOS 上，可以用选项中的**用 macOS 的方式绘制文字**关闭它。
- 如果程序在各处的样子必须相同，请**选择 OpenAvalon 自己的方式**。

### 设置绘制方式 {#set-the-text-mode}

在项目文件中：

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

或者在代码中，使用类 `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`：

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` 也可以用这两种方法设置。窗口下一次绘制时，更改就会显示出来。

### 什么时候会改用其他方式 {#when-another-mode-takes-over}

- 在 ClearType 无法使用的地方，文字以灰度绘制。`UseClearType` 在 Windows 以外不起作用；在那里要求 ClearType 的文字由 OpenAvalon 自己绘制。
- 系统的光栅化器不处理的字形由 OpenAvalon 绘制：在 Windows 上是旋转的文字；在 macOS 和 Linux 上是彩色字形，以及小于 6 或大于 48 个物理像素的字号。
- 元素上的 `TextOptions.TextRenderingMode` 优先于这些设置。
- 环境变量 `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` 会在每个系统上关闭系统的光栅化器，可以用来比较。

在 Windows 上，开发者用 Inter 字体、12 到 24 像素，把各种方式与 DirectWrite 做了比较。按 0 到 255 计算，ClearType 最多相差 4，灰度最多相差 2，OpenAvalon 自己的方式平均相差 13 到 36。

本节介绍的是 OpenAvalon 12.0.0-preview.227。我在 macOS 上生成过使用这两个设置的程序，但没有在每个系统上比较各种方式。字体和输入法的可用性因平台而异。OpenDevelop 的文字设置见[字体、颜色和主题](/zh-hans/manual/appearance#editor-font)。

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
