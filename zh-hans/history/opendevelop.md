# OpenDevelop，2026 年至今

## 重新启动 {#the-restart}

LeXtudio 于 2026 年 7 月 3 日分叉了 SharpDevelop。同一天 Lex Li 的第一个提交把首批项目迁移到 .NET 11，并开始移除 Windows Forms。该分叉保留了完整的 git 历史，因此 SharpDevelop 团队的工作在其中依然可见。

版本号也延续下来：OpenDevelop 的第一个版本是 5.2，接在 SharpDevelop 5.1 之后。

OpenDevelop 延续的是 SharpDevelop，而不是 MonoDevelop。MonoDevelop 这条线在 dotdevelop 中另行延续；见 [MonoDevelop：另一条线](sharpdevelop.md#monodevelop-a-separate-line)。

艰难时期早于 2026 年的重新出发。微软于 2020 年停止更新公开的 MonoDevelop 仓库，社区以 dotdevelop 继续维护；微软随后于 2023 年宣布 Visual Studio for Mac 退役，并在 2024 年结束支持（[微软公告](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)，英文）。这是不同时间发生的事件，却共同让依赖这一工具家族的开发者面临越来越窄的道路。Lex Li 曾参与 dotdevelop，之后把目光重新转回 SharpDevelop 的代码库。dotdevelop 的 [GTK 现代化][gtk3]没有完成，Mono 依赖也给 MSBuild 等组件的升级带来困难。调试器是另一道门槛：微软将 vsdbg 的许可限定在指定产品内，他因此在 2019 年把三星开源的 netcoredbg 接入 MonoDevelop（[作者记录](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3)；[许可说明](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)，英文）。

## UnoDevelop 与 Project Roma {#unodevelop-and-project-roma}

LeXtudio 此前有两个实验用 [Uno Platform](https://platform.uno) 代替 WPF。它们开始时，还没有可用于 macOS 和 Linux 的开源 WPF：

- [Project Roma][roma] 是一个基于 ILSpy 和 Uno Platform 的程序集浏览器和反编译器，面向 Windows 和 macOS。它于 2026 年 8 月 13 日归档，并标明已被 OpenDevelop 取代。它的图标如今是 [OpenDecompile](../tools/opendecompile.md) 的图标。
- [UnoDevelop][unodevelop] 是 SharpDevelop 到 Uno Platform 的移植，始于 2026 年 7 月。它还使用了 MonoDevelop（T4 和 NuGet 扩展）与 XAML Studio 中采用 MIT 许可证的代码。它于 2026 年 8 月 30 日归档。

Wiesław Šoltés 于 2026 年 7 月 4 日宣布了 LibreWPF（[公告][librewpf-announce]）。有了它，SharpDevelop 的 WPF 界面可以保留下来，于是 OpenDevelop 把 SharpDevelop 迁移到 LibreWPF 上，两个项目并行了几周。UnoDevelop 的[同步记录][unosync]定下规则：“Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop”（先把与界面无关的服务和契约移入 OpenDevelop，再链接回 UnoDevelop）。用 Microsoft.Testing.Platform 发现和运行单元测试的服务就是这样进入 OpenDevelop 的，其他与界面无关的服务也以同样方式共享。UnoDevelop 结束后，这些成果留在了 OpenDevelop 中。

## 走向跨平台 {#becoming-cross-platform}

SharpDevelop 是一个 Windows 程序，因为 WPF 只能在 Windows 上运行。OpenDevelop 借助 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) 和 [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) 在 macOS 和 Linux 上运行，它们把 WPF 和 Windows Forms 带到了这些系统；见 [UI 框架](../ui-framework/README.md)。

LibreWPF 和 LibreWinForms 是 Wiesław Šoltés 的项目。LibreWPF 保留了 WPF 的托管部分，例如布局、控件、绑定和 XAML，并把只能在 Windows 上运行的渲染换成用 WebGPU 绘制的 [ProGPU][progpu]（[LibreWPF README][librewpf-arch]）。最早的版本有许多 IDE 一用就会碰到的问题。2026 年 7 月，Lex Li 报告了 macOS 上子菜单打不开（[#1][lw1]）、图标不显示（[#12][lw12]）、停靠窗口（[#26][lw26]）和窗口焦点（[#43][lw43]）等问题。LeXtudio 在自己的分支中修复了这类问题，并把修复提交给上游；例如，Wiesław Šoltés 于 2026 年 8 月 12 日合并了 ProGPU 的线条缩放修复（[#86][pg86]），于 2026 年 10 月 11 日合并了 LibreWPF 在 macOS 上的中文、日文和韩文字体回退（[#262][lw262]）。2026 年 8 月，Lex Li 在 LeXtudio 创建了 [OpenAvalon][openavalon]，它协调 LibreWPF、LibreWinForms 和 ProGPU 的源码，并发布版本配套的 OpenAvalon 包供 OpenDevelop 使用。OpenAvalon 分支中的改动不属于上游 LibreWPF。

其他部分被如今 .NET 世界使用的工具所取代：

- 用 Roslyn 取代 NRefactory，来理解 C# 和 Visual Basic；
- 用 Microsoft.Testing.Platform 取代旧的测试运行器；
- 用通过 Debug Adapter Protocol 接入的 SharpDbg 取代旧调试器；
- 设计器在各自的进程中运行，某个设计器出故障不会让 IDE 停止。

在微软开源 Roslyn 之后，MonoDevelop 也从 NRefactory 迁移到了 Roslyn（Lex Li，《.NET 传奇》，Lulu.com，ISBN 978-1-387-06142-6，第十六章）。

[SharpDbg][sharpdbg] 是 Matt Parker 开发的开源 .NET 调试器，完全用 C# 编写，支持 Windows、macOS 和 Linux。它始于 2025 年 12 月，原本是为他自己的 IDE SharpIDE 准备的，能用 `DebuggerDisplay` 和 `DebuggerTypeProxy` 显示变量。OpenDevelop 使用的是加入了自己改动的 LeXtudio [分支](https://github.com/lextudio/sharpdbg)。LeXtudio 的第一个改动用于启动被调试的程序，于 2026 年 1 月 25 日合并进 SharpDbg（[#6][sd6]）；之后的几项改动由 Matt Parker 自己在 main 分支上实现（[一个例子][sd65]）。

SharpIDE 和原版 SharpDbg 仍是独立项目。据 Lex Li 观察，SharpIDE 的推进较慢，而 LeXtudio 的 SharpDbg 分支继续为 OpenDevelop 增加移动调试与托管／原生混合调试等功能。不同维护者有自己的工作重点；[上游仓库](https://github.com/MattParkerDev/sharpdbg)和[分支](https://github.com/lextudio/sharpdbg)各自保留了开发记录。

反编译器使用 ILSpy 的引擎，这是 ILSpy 团队的成果，而这个团队最初就是 SharpDevelop 团队的一部分。

有些部分来自 MonoDevelop，那个项目当初正是从 SharpDevelop 起步的。README 把 MonoDevelop 和 Visual Studio for Mac 列为 OpenDevelop 所基于的项目（[README][readme]），[第三方声明][notices]列出了每个包及其许可证。Xamarin 当年也把 Visual Studio 编辑器 API 带进了 Visual Studio for Mac（《.NET 传奇》第一部，第十六章）；OpenDevelop 使用的这套 API 由微软以 MIT 许可证发布的源代码生成，一篇[技术说明][editor-gap]列出了仍缺少的部分。停靠窗口使用 Adolfo Marinucci 创建的 [AvalonDock][avalondock]，采用的是一个另行维护的分支。

## 更广阔的开放平台 {#a-broader-open-platform}

保留原有 WPF 工作台只是开始。OpenAvalon 还发布 `OpenAvalon.Sdk` 与版本配套的预览包，也加入了可选的 XAML 源代码生成器。项目示例包括 macOS ARM64 上的 Native AOT 应用，并同时记录了 AOT 子集尚未覆盖的功能（[OpenAvalon README][openavalon]，英文）。

OpenDevelop 复用了 MonoDevelop 的 T4 等组件，也采用微软的开源项目：Roslyn、Visual Studio 编辑器 API，以及通过 CPS 垫片接入的 [.NET 项目系统](https://github.com/lextudio/cps-shims)。IDE 使用调试适配器协议连接调试器。可选的 [HTML 语言服务器](../manual/html-intellisense.md)来自 VS Code 语言服务器家族，需要另行安装。这些是拥有各自作者、版本和许可证的不同项目，并不意味着整个 Visual Studio 都已开源。它们和 SharpDevelop 工作台组合起来，给项目提供了比移植旧 IDE 广阔得多的基础（[第三方声明][notices]；[编辑器 API 技术说明][editor-gap]，英文）。

工作也走出了传统桌面。截至 2026 年 12 月，[Chromium 浏览器预览](../features/mobile-and-web.md)已经出现，运行在 iPad 和 Android 平板上的 IDE 版本仍在开发。这与使用桌面 IDE 为 iOS、Android **开发和调试应用**是两件事（[移动开发](../features/mobile.md)）。开发中还推进了 C# 和 XAML 热重载，以及[托管与原生代码混合调试](../manual/debugging.md#native-code)；后者在文档中限于 Windows x64，使用该模式时会关闭热重载；开发者测试时使用的是由同一源码构建的调试器，尚未使用 RC12 随附的调试器。热重载支持依赖目标和配置，浏览器预览不支持它。平板和浏览器各自的发布状态与测试范围见链接页面。

Lex Li 也直接主导 OpenAvalon 的演进，维护 LibreWPF 分支，并协调其与 OpenDevelop 的发布；因此 IDE 和界面底座可以一起调整。对他而言，这也是对开放性的选择：开发者应当能够检查、修改并维护工具所依赖的各层基础设施。他认为，这让 OpenDevelop 生态比依赖 Avalonia 的商业生态更自由、灵活。Avalonia 框架本身采用 MIT 许可证，其生态中也有商业工具，各产品的许可各不相同。OpenDevelop 的回答，是把开放的 IDE、调试器和界面基础组合起来，同时承担长期维护的责任。

SharpDbg 与 OpenDevelop 的组合，也在填补 .NET 生态长期存在的空白。此前并非没有开源组件：三星的 [netcoredbg](https://github.com/Samsung/netcoredbg) 提供了 .NET 调试器，MonoDevelop 和 dotdevelop 等项目也一直尝试延续 IDE 的路线。但要建设并维护一套现代跨平台 .NET IDE，同时拥有可检查、修改的调试器和界面基础，仍然十分困难；微软调试器的使用还受到特定产品许可限制（[许可说明](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)，英文）。SharpDbg 和 OpenDevelop 建立在这些前人的工作之上，共同填补这一缺口：前者提供可独立演进的调试器，后者把它与编辑器、项目系统和设计器整合进 IDE。

netcoredbg 的推进速度也逐渐成为问题。依 Lex Li 的观察，它的发展已经放缓；2026 年末查阅默认分支时，netcoredbg 最新列出的提交日期是 6 月 19 日，而 SharpDbg 是 12 月 15 日（[netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/)；[SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)）。这些日期只说明当时可见的公开提交，并不能解释进度差异，也不意味着任一项目已经结束。LeXtudio 的 SharpDbg 分支则继续独立推进，以支持 OpenDevelop。

这种开放性回应的是一个实际需求。团队依赖一套 IDE 时，需要的不只是能够运行它：当平台变化或缺陷阻碍工作，开发者还需要有办法理解问题，让工具继续可用。借助 OpenDevelop 和它的开放基础，开发者可以在适用许可证下检查代码、提出修复或维护自己的修改。工作仍需要人投入和测试，上游维护者也不必接受每一项贡献；但能够动手解决问题，本身就是工具价值的一部分。

Visual Studio、Rider 和 C# Dev Kit 各有产品条款；C# Dev Kit 与开放源码的 VS Code 及微软 C# 扩展也不是同一个产品（[C# Dev Kit 常见问题](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)，英文）。OpenDevelop 的存在，是因为一套能够开放维护、以开放调试器和界面框架为基础的 .NET IDE，仍然是桌面、移动和浏览器开发中的实际需求。

## 版本发布 {#releases}

| 版本 | 日期 | 主要变化 |
|---|---|---|
| 5.2 | 2026 年 8 月 13 日 | macOS 和 Linux、Roslyn、新测试平台、ILSpy 集成 |
| 5.3 | 2026 年 8 月 21 日 | HTML、CSS、JavaScript 和 TypeScript；设计器在各自进程中运行；Visual Studio 编辑器 API |
| 5.4 | 2026 年 8 月 28 日 | 插件 SDK；MewUI 和 GTK 4 设计器 |
| 5.5 | 2026 年 9 月 2 日 | 实验性的 Windows 版本 |
| 5.6 | 2026 年 10 月 17 日 | 设计器改进，更好的 WPF XAML 解析器 |
| 5.7 | 2026 年 10 月 30 日 | 集成终端；x64 和 ARM64 的 Linux 包 |
| 5.8 | 2026 年 11 月 12 日 | 启动配置文件、Android 和 iOS 应用调试、设备管理器、新的 NuGet 窗口 |
| 5.9 | 2026 年 11 月 15 日 | 在 .NET 11 上运行；后续更新加入了 Razor、`.editorconfig` 和 OpenMono 字体 |
| 6.0 | 2026 年 12 月（候选版本） | 新的[扩展 API](../extensibility/README.md)；从 SharpDevelop 继承的插件 API 被弃用 |

[发布页面](https://github.com/lextudio/OpenDevelop/releases)有每个版本的说明。

2026 年 12 月 25 日的 6.0.0 RC10 改变了 OpenDevelop 使用 ILSpy 的方式：程序集在**项目**面板中以只读项目的形式打开，并且可以在反编译出的代码中设置断点（[发行说明][rc10]）。发行说明也列出了它的局限。它需要 .NET 11 运行时，.NET 10 项目还需要在选项中选择 .NET 10 SDK。在 Linux 上“there can be many issues”（可能有许多问题）。从反编译的 .NET Standard 程序集保存出的项目，可能需要手动修改才能生成。在 RC10 中，**项目**面板把反编译出的文件直接列在程序集下面；命名空间、类型和成员是 RC11 才加入的（[阅读没有源代码的程序集](../manual/assemblies.md)）。README 写道，OpenDevelop“is not yet a complete replacement for Visual Studio or Rider”（还不能完全取代 Visual Studio 或 Rider）（[README][readme]）。

## 参与者与工具 {#people-and-tools}

OpenDevelop 由 Lex Li 在 LeXtudio 发起，但它运行所依靠的大部分是别人的成果：SharpDevelop 团队，MonoDevelop 和 Visual Studio for Mac 的开发者，ILSpy 团队，开发 LibreWPF、LibreWinForms 和 ProGPU 的 Wiesław Šoltés，开发 SharpDbg 的 Matt Parker，以及 Roslyn 团队。每个项目都保留自己的许可证和维护者。

这项工作使用了 AI 编程工具。Anthropic 通过 Claude for Open Source 计划支持 OpenDevelop 的开发（[README][readme]），有些提交把 Claude 列为共同作者，例如一项让 AvalonDock 旋转显示的自动隐藏标签能响应点击的 ProGPU 修复（[提交][pg-claude]）。这样的署名说明有工具参与，却不能说明每一行代码是谁写的。这些工具让人更快读懂陌生的代码、尝试改动；方向由人决定，结果也由人审查和测试。

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
