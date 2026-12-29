# SharpDevelop, 2000 to 2019

## An editor for a preview of .NET {#an-editor-for-a-preview-of-net}

Mike Krüger started SharpDevelop, also written #develop, on 11 September 2000, while trying the first public preview of the
.NET Framework 1.0. There was no IDE for it that people could get, so Mike wrote an editor that could run the compiler. The
first versions already had syntax highlighting, code templates, a project explorer and a configurable tool menu ([Christoph
Wille, "Happy Anniversary"][anniversary], [change log][changes]).

Mike later wrote that the project delayed his university degree by several years. About half a year after the start,
Christoph Wille offered to sponsor it and became the leader of the team ([Mike Krüger, 2008][kruger]). The first C# parser
was contributed by Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volume 1, chapter 16; in Chinese).

More people joined, and the project was run with AlphaSierraPapa, a company in Leoben, Austria. The team described how the
program was built in a book, *Dissecting a C# Application: Inside SharpDevelop*, by Christian Holm, Mike Krüger and Bernhard
Spuida (2003).

Visual Studio .NET came out in February 2002. Its full editions were expensive, and not everyone could buy the academic
edition, so a free IDE had a place. SharpDevelop built on other open-source tools of the time, such as NAnt, NUnit and
NCover, and stayed popular for test-driven development after Visual Studio had shipped (*.NET 传奇*, volume 1, chapter 16).

Mike left the project in 2005, when the work from 1.1 to 2.0 was mostly done. Daniel Grunwald, who joined the development
around that time ([Mike Krüger, 2008][kruger]), later became the technical lead.

## MonoDevelop, a separate line {#monodevelop-a-separate-line}

In late 2003, Pedro Abelleira began to move the editor and the completion engine to Gtk#, so that they could run on Linux.
That became MonoDevelop, which Todd Berman then maintained ([Miguel de Icaza, 2008][monodevelop]). The two IDEs developed separately; Mike Krüger joined
MonoDevelop in April 2007 ([Mike Krüger, 2008][kruger]).

From 2008, MonoDevelop was also the IDE that came with Unity. Xamarin later released Xamarin Studio, which combined the
MonoDevelop core with its own closed-source add-ins and supported Windows and OS X, but not Linux (*.NET 传奇*, volume 1, chapter 16). After
Microsoft bought Xamarin, Xamarin Studio became Visual Studio for Mac ([Wikipedia][mdwiki]). In Unity 2018.1, the Mac
installer included Visual Studio for Mac instead of MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio for Mac was
retired on 31 August 2024 (the note at the top of the same page).

The development in Microsoft's MonoDevelop repository on GitHub ended with the commit of 29 January 2020 ([Lex Li, 2020][mdend]). Only a few
maintenance commits followed in 2021, and the repository is archived. The community project [dotdevelop][dotdevelop] continues MonoDevelop
from that last development commit, with a GTK user interface.
Its 2023 roadmap planned a move from GTK 2 to GTK 3; that issue was still open in December 2026 ([dotdevelop #109][gtk3]).

So there are two separate lines today: dotdevelop continues MonoDevelop, and [OpenDevelop](opendevelop.md) continues
SharpDevelop. Their early history is shared, but each has developed on its own for many years.

## Releases {#releases}

The git history starts in January 2005, when the code was in Subversion.

| Version | Date | Main changes |
|---|---|---|
| 2.0 | July 2006 | Code coverage, Boo support, ASP.NET templates |
| 2.1 | March 2007 | Targeting several frameworks, FxCop, WiX, resource toolkit |
| 2.2 | June 2007 | Better templates, SharpDevelop Reports 2.2 |
| 3.0 | February 2009 | C# 3.0 completion, F# and IronPython, a rewritten debugger, parallel builds |
| 3.1 | September 2009 | A profiler; a Windows Forms designer for IronPython |
| 3.2 | May 2010 | IronRuby support |
| 4.0 | January 2011 | A new workbench and text editor, both in WPF; .NET 4.0 support; a Git add-in |
| 4.1 | September 2011 | NuGet, T4 templates, debugger visualizers |
| 4.2 | May 2012 | .NET 4.5 support, ASP.NET MVC 3, code quality analysis |
| 4.3 | March 2013 | Portable libraries, Entity Framework migrations |
| 4.4 | December 2013 | .NET 4.5.1 support |
| 5.0 | October 2014 | A new C# engine based on NRefactory 5; C# only |
| 5.1 | April 2016 | TypeScript support, WPF designer improvements |

The [change log][changes] lists every release.

Commits in the git history per year show how active the project was:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## What came out of it {#what-came-out-of-it}

Several parts of SharpDevelop are used far beyond it:

- **AvalonEdit**, the WPF text editor written by the SharpDevelop team ([repository][avalonedit]), was added to SharpDevelop
  in November 2008.
- **ILSpy**, the .NET decompiler, was started by the team in February 2011, shortly after the announcement that .NET
  Reflector would no longer be free ([Jeroen Wiert Pluimers, 2011][reflector]). Its decompiler engine went into SharpDevelop
  in April 2011. Visual Studio 2017 15.6 used ILSpy to show decompiled source when you go to a definition without source
  ([release notes][vs156]). ILSpy 11.0, on 12 August 2026, replaced its WPF user interface with one in Avalonia, which also
  runs on Linux and macOS ([release notes][ilspy11]).
- **NRefactory** analyzed C# code in SharpDevelop and in MonoDevelop; developers of both projects worked on it
  (*.NET 传奇*, volume 1, chapter 16).

Not everything in the workbench was made by the team. **AvalonDock**, the docking library of the WPF workbench, was created
by Adolfo Marinucci, and SharpDevelop kept a copy of it under his license ([license][avalondock-license]).

## The license {#the-license}

SharpDevelop was first under the GPL. It changed to the LGPL on 18 December 2005
([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), and to the MIT License on 25 January 2014
([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop is under the MIT License as well.

## The end of development {#the-end-of-development}

Version 5.1, in April 2016, was the last release. In September 2017, Daniel Grunwald [confirmed][end] that the project was no
longer developed. Support for C# 7 and .NET Core would have taken at least two person-years, too much for a hobby project.
The source was tagged `v5.1-archival` in October 2019, and the [repository][repo] was archived on 16 October 2020.

The MIT License lets anyone change and publish the code, but it does not bring people who have time to maintain it. The
parts that had their own users and maintainers, such as ILSpy and AvalonEdit, went on; the IDE as a whole stopped.

## The team {#the-team}

The README of the final version names:

- Mike Krüger, founder
- Daniel Grunwald, technical lead
- Matt Ward
- Siegfried Pammer
- David Srbecky, debugger
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, project management
- Bernhard Spuida

Many more people contributed; the [repository][repo] has the full record. OpenDevelop keeps their history in git, and its
license keeps the notice "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team"
([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
