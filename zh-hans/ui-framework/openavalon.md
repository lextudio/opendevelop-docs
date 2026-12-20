# OpenAvalon

[OpenAvalon](https://github.com/lextudio/openavalon) 是 LeXtudio 维护的 LibreWPF、LibreWinForms 和 ProGPU 发行版。它在 Wiesław Šoltés 打下的基础上继续开发：由 ProGPU 驱动的微软 WPF 上层。这一选择使得把 WPF 编程模型带到各个平台成为可能，也是 LibreWPF 和 OpenAvalon 两者的核心。OpenDevelop 用 OpenAvalon 构建，并把它视为 OpenDevelop 的一部分。

## 用 OpenAvalon 还是 nuget.org 上的包？ {#openavalon-or-the-packages-on-nugetorg}

nuget.org 上的包来自主项目。它们最后一次发布是 2026 年 10 月的 `0.1.0-preview.69`。此后 LibreWPF 和 LibreWinForms 一直比较沉寂：

- [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) 和 [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) 默认分支上的最后改动是 2026 年 10 月中旬；
- 提交给三个上游项目的若干近期拉取请求至今未经评审，仍处于打开状态；
- 一个 11 月 27 日提出的[关于路线图的问题](https://github.com/wieslawsoltes/LibreWPF/discussions/316)（英文）尚无回复。

nuget.org 上下一次发布的时间未知。

OpenAvalon 在此基础上做了重大改动，涉及 XAML 编译、裁剪、NativeAOT、移动端宿主和辅助功能，见下文。它还改进了日常的桌面使用体验：

- Linux 上的原生 Wayland 窗口，在 Wayland 会话中不需要 X11；
- 在 X11 和 Wayland 上可以撕下并移动的停靠窗口；
- 在 macOS、X11 和 Wayland 上从窗口向外拖放；
- 跨平台的 WPF Fluent 主题，包括桌面、iOS 和 Android 示例；
- 文本框中的输入法组字，包括中文输入法输入；
- 把 WPF 富文本和 FlowDocument 编辑接到可移植的渲染和输入路径上；
- Wayland 上的触控。

富文本支持仍在演进：复杂文档布局和平台覆盖范围有限。我们也把修复回馈给 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF/pull/313)、[LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms/pull/202) 和 [ProGPU](https://github.com/wieslawsoltes/ProGPU/pull/539)。此前的一些贡献已被合并，而这几个示例仍处于打开且未评审的状态。它们被接受后就会进入上游项目。

Fluent 方面的工作也促成了对微软 WPF 的贡献，包括[触控滚动](https://github.com/dotnet/wpf/pull/12211)和 [ComboBox 触控布局](https://github.com/dotnet/wpf/pull/12212)的拉取请求。这些拉取请求仍处于打开状态。

因此目前如果你需要这些修复，OpenAvalon 是更好的选择。nuget.org 上的包上手更简单，因为不需要 GitHub 令牌；[第一个 LibreWPF 程序](first-program.md)用的就是它们。

OpenAvalon 没有发布到 nuget.org。那里的包名属于主项目，我们不想与它们竞争。目前也没有改用其他名称发布的计划，因此它仍留在 GitHub Packages 上。如果我们发现 LibreWPF 和 LibreWinForms 长期不再更新，会考虑把 OpenAvalon 作为独立的包公开发布。

我们测试自己的工作（例如 OpenDevelop，以及我们发给 AvalonDock 等库的改动）时只使用 OpenAvalon。我们不用 nuget.org 上更旧的包做测试。

## 文字如何绘制 {#how-text-is-drawn}

LibreWPF 决定每个字形放在哪里。使用托管渲染器时，应用程序可以要求操作系统在这些位置绘制小号、未旋转的灰度字形。OpenDevelop 在 macOS（Core Text）和 Linux（FreeType，X11 和 Wayland 均适用）上默认启用此功能。其他 LibreWPF 应用程序可以通过 AppContext 开关 `ProGPU.Wpf.UseNativeGlyphRasterization` 选择启用。Windows 像 WPF 一样使用 ClearType。

在 Linux 上，渲染器使用系统库 `libfreetype.so.6`。它根据以物理像素计的文字大小调整笔画粗细和边缘覆盖度。因此同一字体在 100% 和 200% 显示缩放下看起来可能不同。系统提供程序处理不了的字形（包括彩色字形）由 ProGPU 绘制。在 OpenDevelop 中比较两种渲染器，见[字体、颜色和主题](../manual/appearance.md#editor-font)。

## 主项目中没有的功能 {#features-that-are-not-in-the-main-projects}

这些改动把架构扩展到新的部署目标和应用使用方式。它们属于预览阶段的工作，仍可能变化或出问题。

| 功能 | 作用 | 状态 |
|---|---|---|
| XAML 源生成器 | 在生成时把 XAML 转换为 C#。如果 XAML 指明了数据类型，错误的绑定路径会成为生成错误。 | 按需启用。默认仍用常规 XAML 编译器。 |
| 裁剪和 NativeAOT | XSG 减少运行时反射，为裁剪和原生应用铺路。NativeAOT 发布不带即时编译器的原生可执行文件。 | macOS Apple 芯片上的原型对支持的子集可用；Windows 和 Linux 在计划中。并非所有 WPF 功能或应用程序都已就绪。 |
| F# | 对 F# 项目使用 XAML 源生成器。 | 预览。XAML 中的 C# 表达式不可用。 |
| Android 和 iOS | 在移动端运行同一份经 XSG 编译的 LibreWPF 视图，支持布局、文字和触控。 | 示例宿主可在 Android 模拟器和 iOS 模拟器上运行；还不是打包好的移动端窗口。 |
| 辅助功能 | 把 WPF 自动化对等体接到原生辅助功能 API，包括 macOS AppKit 以及移动端的 VoiceOver 和 TalkBack API。 | macOS 桥接经过外部客户端审查；移动端桥接有契约检查。真实的屏幕阅读器和设备尚未经过验证，且未覆盖 Linux。 |

详情见 OpenAvalon 存储库：

- [README](https://github.com/lextudio/openavalon#readme)（英文）：每项功能目前能做什么；
- [示例](https://github.com/lextudio/openavalon/tree/main/samples)（英文）：`XsgMixed`、`XsgNativeAot` 和 `XsgApp`；
- [辅助功能、NativeAOT 和打印的边界](https://github.com/lextudio/openavalon/blob/main/LibreWPF/docs/nativeaot-accessibility-printing.md)（英文）：平台覆盖范围和证据；
- [将 WPF 程序移植到 NativeAOT](https://github.com/lextudio/openavalon/blob/main/doc/nativeaot-wpf-app-porting.md)（英文）：来自一个真实程序的笔记。

## 获取包 {#get-the-packages}

这些包在 GitHub Packages 上，不在 nuget.org 上，因此项目需要先有一个包源和一个 GitHub 令牌。[使用 OpenAvalon 包](use-openavalon.md)给出了步骤，还说明了如何启用 XAML 源生成器。

## 报告问题 {#report-a-problem}

请在 [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 issue，即使问题与 IDE 无关。OpenAvalon 存储库不接收 issue。请写明包版本、操作系统及其架构，并附上能复现问题的小程序。
