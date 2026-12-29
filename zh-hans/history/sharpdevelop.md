# SharpDevelop，2000 至 2019 年

## 针对 .NET 预览版的编辑器 {#an-editor-for-a-preview-of-net}

Mike Krüger 于 2000 年 9 月 11 日启动了 SharpDevelop（也写作 #develop），当时他正在试用 .NET Framework 1.0 的第一个公开预览版。当时还没有可供大家使用的 IDE，于是 Mike 写了一个能运行编译器的编辑器。最早的版本就已经有语法高亮、代码模板、项目资源管理器和可配置的工具菜单（[Christoph Wille, "Happy Anniversary"][anniversary]，[更新日志][changes]）。

Mike 后来写道，这个项目让他的大学学业推迟了好几年。项目启动大约半年后，Christoph Wille 提出赞助，并成为团队的负责人（[Mike Krüger，2008 年][kruger]）。第一版 C# 语法解析器由 Andrea Krüger 贡献（Lex Li，《.NET 传奇》，Lulu.com，ISBN 978-1-387-06142-6，第十六章）。

更多人加入进来，项目与奥地利莱奥本的 AlphaSierraPapa 公司一起运作。团队在 Christian Holm、Mike Krüger 和 Bernhard Spuida 合著的 *Dissecting a C# Application: Inside SharpDevelop*（2003）一书中描述了这个程序是如何构建的。

Visual Studio .NET 于 2002 年 2 月发布。它的完整版本价格不菲，学术版本又不是人人都能买，所以免费的 IDE 有它的位置。SharpDevelop 集成了当时的 NAnt、NUnit 和 NCover 等开源工具，在 Visual Studio 发布之后，仍因便于测试驱动开发而受欢迎（《.NET 传奇》第一部，第十六章）。

2005 年，在 1.1 到 2.0 的工作大体完成后，Mike 离开了项目。Daniel Grunwald 大约在那时加入开发（[Mike Krüger，2008 年][kruger]），后来成为技术负责人。

## MonoDevelop：另一条线 {#monodevelop-a-separate-line}

2003 年末，Pedro Abelleira 开始把编辑器和补全引擎迁移到 Gtk#，以便能在 Linux 上运行。这成了 MonoDevelop，之后由 Todd Berman 维护（[Miguel de Icaza，2008 年][monodevelop]）。Mike Krüger 于 2007 年 4 月加入 MonoDevelop（[Mike Krüger，2008 年][kruger]）。两个 IDE 自分支后各自发展。

从 2008 年起，MonoDevelop 也是 Unity 附带的 IDE。Xamarin 后来推出 Xamarin Studio，它把 MonoDevelop 的核心与 Xamarin 自己不开源的插件组合在一起，支持 Windows 和 OS X，但不支持 Linux（《.NET 传奇》第一部，第十六章）。微软收购 Xamarin 之后，Xamarin Studio 改名为 Visual Studio for Mac（[Wikipedia][mdwiki]）。在 Unity 2018.1 中，Mac 安装程序附带的是 Visual Studio for Mac，而不再是 MonoDevelop（[Jb Evain，2018 年][evain]）。Visual Studio for Mac 于 2024 年 8 月 31 日停止支持（见同一页面顶部的说明）。

微软在 GitHub 上的 MonoDevelop 存储库，开发止于 2020 年 1 月 29 日的提交（[Lex Li，2020 年][mdend]）。2021 年只有几个维护性的提交，之后存储库已归档。社区项目 [dotdevelop][dotdevelop] 从这最后一个开发提交继续开发，界面基于 GTK。它 2023 年的路线图计划从 GTK 2 迁移到 GTK 3；截至 2026 年 12 月，这个 issue 仍未关闭（[dotdevelop #109][gtk3]）。

所以如今有两条各自独立的线：dotdevelop 延续 MonoDevelop，[OpenDevelop](opendevelop.md) 延续 SharpDevelop。两者早期的历史相连，但多年来已经各自演进。

## 版本发布 {#releases}

git 历史始于 2005 年 1 月，当时代码在 Subversion 中。

| 版本 | 日期 | 主要变化 |
|---|---|---|
| 2.0 | 2006 年 7 月 | 代码覆盖率、Boo 支持、ASP.NET 模板 |
| 2.1 | 2007 年 3 月 | 面向多个框架、FxCop、WiX、资源工具包 |
| 2.2 | 2007 年 6 月 | 更好的模板、SharpDevelop Reports 2.2 |
| 3.0 | 2009 年 2 月 | C# 3.0 代码补全、F# 和 IronPython、重写的调试器、并行生成 |
| 3.1 | 2009 年 9 月 | 性能探查器；面向 IronPython 的 Windows Forms 设计器 |
| 3.2 | 2010 年 5 月 | IronRuby 支持 |
| 4.0 | 2011 年 1 月 | 基于 WPF 的新工作台和文本编辑器；.NET 4.0 支持；Git 插件 |
| 4.1 | 2011 年 9 月 | NuGet、T4 模板、调试器可视化工具 |
| 4.2 | 2012 年 5 月 | .NET 4.5 支持、ASP.NET MVC 3、代码质量分析 |
| 4.3 | 2013 年 3 月 | 可移植类库、Entity Framework 迁移 |
| 4.4 | 2013 年 12 月 | .NET 4.5.1 支持 |
| 5.0 | 2014 年 10 月 | 基于 NRefactory 5 的新 C# 引擎；仅支持 C# |
| 5.1 | 2016 年 4 月 | TypeScript 支持、WPF 设计器改进 |

[更新日志][changes]列出了每个版本。

git 历史中每年的提交数反映了项目的活跃程度：

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## 衍生成果 {#what-came-out-of-it}

SharpDevelop 的若干部分在它之外被广泛使用：

- WPF 文本编辑器 **AvalonEdit** 由 SharpDevelop 团队编写（[存储库][avalonedit]），于 2008 年 11 月加入 SharpDevelop。
- .NET 反编译器 **ILSpy** 由团队于 2011 年 2 月启动，就在宣布 .NET Reflector 不再免费后不久（[Jeroen Wiert Pluimers, 2011][reflector]）。其反编译引擎于 2011 年 4 月并入 SharpDevelop。Visual Studio 2017 15.6 在没有源代码时转到定义，会用 ILSpy 显示反编译出的源代码（[发行说明][vs156]）。2026 年 8 月 12 日发布的 ILSpy 11.0 用 Avalonia 界面取代了 WPF 界面，也能在 Linux 和 macOS 上运行（[发行说明][ilspy11]）。
- **NRefactory** 在 SharpDevelop 和 MonoDevelop 中用于分析 C# 代码，两个项目的开发者都参与了它的开发（《.NET 传奇》第一部，第十六章）。

工作台里的东西并非都出自这个团队。WPF 工作台使用的停靠组件 **AvalonDock** 由 Adolfo Marinucci 创建，SharpDevelop 按他的许可证保存了一份副本（[许可证][avalondock-license]）。

## 许可证 {#the-license}

SharpDevelop 最初采用 GPL。它于 2005 年 12 月 18 日改为 LGPL（[4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)），并于 2014 年 1 月 25 日改为 MIT 许可证（[6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)）。OpenDevelop 同样采用 MIT 许可证。

## 开发终止 {#the-end-of-development}

2016 年 4 月的 5.1 是最后一个版本。2017 年 9 月，Daniel Grunwald [确认][end]该项目不再开发。支持 C# 7 和 .NET Core 至少需要两个人年的工作量，对一个业余项目来说太大了。源代码于 2019 年 10 月打上标签 `v5.1-archival`，[存储库][repo]于 2020 年 10 月 16 日归档。

MIT 许可证允许任何人修改和发布代码，却不会带来有时间维护它的人。有自己用户和维护者的部分，例如 ILSpy 和 AvalonEdit，继续发展下去；整个 IDE 则停了下来。

## 团队 {#the-team}

最终版本的 README 列出了：

- Mike Krüger，创始人
- Daniel Grunwald，技术负责人
- Matt Ward
- Siegfried Pammer
- David Srbecky，调试器
- Peter Forstmeier，SharpDevelop Reports
- Andreas Weizel
- Christoph Wille，项目管理
- Bernhard Spuida

还有许多人做过贡献；[存储库][repo]里有完整记录。OpenDevelop 在 git 中保留了他们的历史，其许可证也保留了“Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team”这一声明（[OpenDevelop](https://github.com/lextudio/OpenDevelop)）。

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
