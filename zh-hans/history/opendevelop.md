# OpenDevelop，2026 年至今

## 重新启动 {#the-restart}

LeXtudio 于 2026 年 7 月 3 日分叉了 SharpDevelop。同一天 Lex Li 的第一个提交把首批项目迁移到 .NET 11，并开始移除 Windows Forms。该分叉保留了完整的 git 历史，因此 SharpDevelop 团队的工作在其中依然可见。

版本号也延续下来：OpenDevelop 的第一个版本是 5.2，接在 SharpDevelop 5.1 之后。

## 走向跨平台 {#becoming-cross-platform}

SharpDevelop 是一个 Windows 程序，因为 WPF 只能在 Windows 上运行。OpenDevelop 借助 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) 和 [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) 在 macOS 和 Linux 上运行，它们把 WPF 和 Windows Forms 带到了这些系统；见 [UI 框架](../ui-framework/README.md)。

其他部分被如今 .NET 世界使用的工具所取代：

- 用 Roslyn 取代 NRefactory，来理解 C# 和 Visual Basic；
- 用 Microsoft.Testing.Platform 取代旧的测试运行器；
- 用通过 Debug Adapter Protocol 接入的 SharpDbg 取代旧调试器；
- 设计器在各自的进程中运行，某个设计器出故障不会让 IDE 停止。

有些部分来自 MonoDevelop，那个项目当初正是从 SharpDevelop 起步的。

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
