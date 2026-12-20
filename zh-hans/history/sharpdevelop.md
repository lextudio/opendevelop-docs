# SharpDevelop，2000 至 2019 年

## 针对 .NET 预览版的编辑器 {#an-editor-for-a-preview-of-net}

2000 年 9 月 11 日，Mike Krüger 在试用 .NET Framework 1.0 第一个公开预览版时启动了 SharpDevelop（也写作 #develop）。当时还没有可供大家使用的 IDE，于是 Mike 写了一个能运行编译器的编辑器。最早的版本就已经有语法高亮、代码模板、项目资源管理器和可配置的工具菜单（[Christoph Wille, "Happy Anniversary"][anniversary]，[更新日志][changes]）。

更多人加入进来，项目与奥地利莱奥本的 AlphaSierraPapa 公司一起运作。团队在 Christian Holm、Mike Krüger 和 Bernhard Spuida 合著的 *Dissecting a C# Application: Inside SharpDevelop*（2003）一书中描述了这个程序是如何构建的。

2003 年末，Pedro Abelleira 开始把编辑器和补全引擎迁移到 Gtk#，以便能在 Linux 上运行。这成了 MonoDevelop，之后由 Todd Berman 维护（[Miguel de Icaza, 2008][monodevelop]）。MonoDevelop 后来成为 Xamarin Studio 和 Visual Studio for Mac 的基础（[Wikipedia][mdwiki]）。

## 版本发布 {#releases}

git 历史始于 2005 年 1 月，当时代码在 Subversion 中。

| 版本 | 日期 | 主要变化 |
|---|---|---|
| 2.0 | 2006 年 7 月 | 代码覆盖率、Boo 支持、ASP.NET 模板 |
| 2.1 | 2007 年 3 月 | 面向多个框架、FxCop、WiX、资源工具包 |
| 2.2 | 2007 年 6 月 | 更好的模板、SharpDevelop Reports 2.2 |
| 3.0 | 2009 年 2 月 | C# 3.0 代码补全、F# 和 IronPython、重写的调试器、并行生成 |
| 3.1 | 2009 年 9 月 | 探查器；面向 IronPython 的 Windows Forms 设计器 |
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

- WPF 文本编辑器 **AvalonEdit** 于 2008 年 11 月加入 SharpDevelop。
- .NET 反编译器 **ILSpy** 由团队于 2011 年 2 月启动，就在宣布 .NET Reflector 不再免费后不久（[Jeroen Wiert Pluimers, 2011][reflector]）。其反编译引擎于 2011 年 4 月并入 SharpDevelop。
- **NRefactory** 在 SharpDevelop 和 MonoDevelop 中用于分析 C# 代码。

## 许可证 {#the-license}

SharpDevelop 最初采用 GPL。它于 2005 年 12 月 18 日改为 LGPL（[4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)），并于 2014 年 1 月 25 日改为 MIT 许可证（[6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)）。OpenDevelop 同样采用 MIT 许可证。

## 开发终止 {#the-end-of-development}

2016 年 4 月的 5.1 是最后一个版本。2017 年 9 月，Daniel Grunwald [确认][end]该项目不再开发。支持 C# 7 和 .NET Core 至少需要两个人年的工作量，对一个业余项目来说太大了。源代码于 2019 年 10 月打上标签 `v5.1-archival`，[存储库][repo]现已归档。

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

还有许多人做过贡献；[存储库][repo]里有完整记录。

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
