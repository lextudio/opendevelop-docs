# SharpDevelop, 2000 to 2019

## An editor for a preview of .NET

Mike Krüger started SharpDevelop, also written #develop, on 11 September 2000, while trying the first public preview of the
.NET Framework 1.0. There was no IDE for it that people could get, so Mike wrote an editor that could run the compiler. The
first versions already had syntax highlighting, code templates, a project explorer and a configurable tool menu ([Christoph
Wille, "Happy Anniversary"][anniversary], [change log][changes]).

More people joined, and the project was run with AlphaSierraPapa, a company in Leoben, Austria. The team described how the
program was built in a book, *Dissecting a C# Application: Inside SharpDevelop*, by Christian Holm, Mike Krüger and Bernhard
Spuida (2003).

In late 2003, Pedro Abelleira began to move the editor and the completion engine to Gtk#, so that they could run on Linux.
That became MonoDevelop, which Todd Berman then maintained ([Miguel de Icaza, 2008][monodevelop]). MonoDevelop was later the
base of Xamarin Studio and Visual Studio for Mac ([Wikipedia][mdwiki]).

## Releases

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

## What came out of it

Several parts of SharpDevelop are used far beyond it:

- **AvalonEdit**, the WPF text editor, was added to SharpDevelop in November 2008.
- **ILSpy**, the .NET decompiler, was started by the team in February 2011, shortly after the announcement that .NET
  Reflector would no longer be free ([Jeroen Wiert Pluimers, 2011][reflector]). Its decompiler engine went into SharpDevelop
  in April 2011.
- **NRefactory** analyzed C# code in SharpDevelop and in MonoDevelop.

## The license

SharpDevelop was first under the GPL. It changed to the LGPL on 18 December 2005
([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), and to the MIT License on 25 January 2014
([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop is under the MIT License as well.

## The end of development

Version 5.1, in April 2016, was the last release. In September 2017, Daniel Grunwald [confirmed][end] that the project was no
longer developed. Support for C# 7 and .NET Core would have taken at least two person-years, too much for a hobby project.
The source was tagged `v5.1-archival` in October 2019, and the [repository][repo] is now archived.

## The team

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

Many more people contributed; the [repository][repo] has the full record.

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
