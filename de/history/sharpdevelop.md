# SharpDevelop, 2000 bis 2019

## Ein Editor für eine Vorschau von .NET {#an-editor-for-a-preview-of-net}

Mike Krüger begann SharpDevelop, auch #develop geschrieben, am 11. September 2000, als er die erste öffentliche Vorschau des .NET Framework 1.0 ausprobierte. Dafür gab es keine IDE, die man bekommen konnte, also schrieb Mike einen Editor, der den Compiler ausführen konnte. Schon die ersten Versionen hatten Syntaxhervorhebung, Codevorlagen, einen Projektexplorer und ein konfigurierbares Werkzeugmenü ([Christoph Wille, „Happy Anniversary“][anniversary], [Änderungsprotokoll][changes]).

Mike schrieb später, dass das Projekt seinen Universitätsabschluss um mehrere Jahre verzögerte. Etwa ein halbes Jahr nach dem Start bot Christoph Wille an, es zu sponsern, und wurde Leiter des Teams ([Mike Krüger, 2008][kruger]). Den ersten C#-Parser steuerte Andrea Krüger bei (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, Band 1, Kapitel 16; auf Chinesisch).

Weitere Leute kamen hinzu, und das Projekt wurde mit AlphaSierraPapa, einem Unternehmen in Leoben, Österreich, betrieben. Das Team beschrieb den Aufbau des Programms in einem Buch, *Dissecting a C# Application: Inside SharpDevelop*, von Christian Holm, Mike Krüger und Bernhard Spuida (2003).

Visual Studio .NET erschien im Februar 2002. Die Volleditionen waren teuer, und nicht jeder konnte die akademische Edition kaufen, also hatte eine kostenlose IDE ihren Platz. SharpDevelop baute auf anderen Open-Source-Werkzeugen der Zeit auf, etwa NAnt, NUnit und NCover, und blieb für testgetriebene Entwicklung beliebt, nachdem Visual Studio erschienen war (*.NET 传奇*, Band 1, Kapitel 16).

Mike verließ das Projekt 2005, als die Arbeit von 1.1 zu 2.0 weitgehend erledigt war. Daniel Grunwald, der um diese Zeit zur Entwicklung stieß ([Mike Krüger, 2008][kruger]), wurde später technischer Leiter.

## MonoDevelop, eine eigene Linie {#monodevelop-a-separate-line}

Ende 2003 begann Pedro Abelleira, den Editor und die Vervollständigungs-Engine auf Gtk# zu übertragen, damit sie unter Linux laufen konnten. Daraus wurde MonoDevelop, das dann Todd Berman betreute ([Miguel de Icaza, 2008][monodevelop]). Die beiden IDEs entwickelten sich getrennt; Mike Krüger kam im April 2007 zu MonoDevelop ([Mike Krüger, 2008][kruger]).

Ab 2008 war MonoDevelop auch die IDE, die mit Unity ausgeliefert wurde. Xamarin brachte später Xamarin Studio heraus, das den Kern von MonoDevelop mit eigenen proprietären Add-Ins verband und Windows und OS X unterstützte, aber nicht Linux (*.NET 传奇*, Band 1, Kapitel 16). Nachdem Microsoft Xamarin gekauft hatte, wurde aus Xamarin Studio Visual Studio für Mac ([Wikipedia][mdwiki]). In Unity 2018.1 enthielt das Mac-Installationsprogramm Visual Studio für Mac anstelle von MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio für Mac wurde am 31. August 2024 eingestellt (der Hinweis am Anfang derselben Seite).

Die Entwicklung in Microsofts MonoDevelop-Repository auf GitHub endete mit dem Commit vom 29. Januar 2020 ([Lex Li, 2020][mdend]). Danach folgten 2021 nur noch wenige Wartungscommits, und das Repository ist archiviert. Das Community-Projekt [dotdevelop][dotdevelop] führt MonoDevelop von diesem letzten Entwicklungscommit aus weiter, mit einer GTK-Benutzeroberfläche. Die Roadmap von 2023 sah den Umstieg von GTK 2 auf GTK 3 vor; dieses Issue war im Dezember 2026 noch offen ([dotdevelop #109][gtk3]).

Heute gibt es also zwei getrennte Linien: dotdevelop führt MonoDevelop weiter, und [OpenDevelop](opendevelop.md) führt SharpDevelop weiter. Ihre frühe Geschichte ist gemeinsam, aber jede hat sich viele Jahre lang eigenständig entwickelt.

## Releases {#releases}

Die Git-Historie beginnt im Januar 2005, als der Code in Subversion lag.

| Version | Datum | Wichtigste Änderungen |
|---|---|---|
| 2.0 | Juli 2006 | Code-Abdeckung, Boo-Unterstützung, ASP.NET-Vorlagen |
| 2.1 | März 2007 | Mehrere Zielframeworks, FxCop, WiX, Ressourcen-Toolkit |
| 2.2 | Juni 2007 | Bessere Vorlagen, SharpDevelop Reports 2.2 |
| 3.0 | Februar 2009 | Vervollständigung für C# 3.0, F# und IronPython, ein neu geschriebener Debugger, parallele Builds |
| 3.1 | September 2009 | Ein Profiler; ein Windows Forms-Designer für IronPython |
| 3.2 | Mai 2010 | Unterstützung für IronRuby |
| 4.0 | Januar 2011 | Eine neue Arbeitsumgebung und ein neuer Texteditor, beide in WPF; Unterstützung für .NET 4.0; ein Git-Add-In |
| 4.1 | September 2011 | NuGet, T4-Vorlagen, Debugger-Schnellansichten |
| 4.2 | Mai 2012 | Unterstützung für .NET 4.5, ASP.NET MVC 3, Codequalitätsanalyse |
| 4.3 | März 2013 | Portable Bibliotheken, Entity-Framework-Migrationen |
| 4.4 | Dezember 2013 | Unterstützung für .NET 4.5.1 |
| 5.0 | Oktober 2014 | Eine neue C#-Engine auf Basis von NRefactory 5; nur C# |
| 5.1 | April 2016 | TypeScript-Unterstützung, Verbesserungen am WPF-Designer |

Das [Änderungsprotokoll][changes] listet jedes Release auf.

Die Commits pro Jahr in der Git-Historie zeigen, wie aktiv das Projekt war:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Was daraus hervorging {#what-came-out-of-it}

Mehrere Teile von SharpDevelop werden weit über das Projekt hinaus verwendet:

- **AvalonEdit**, der vom SharpDevelop-Team geschriebene WPF-Texteditor ([Repository][avalonedit]), wurde im November 2008 in SharpDevelop aufgenommen.
- **ILSpy**, der .NET-Decompiler, wurde vom Team im Februar 2011 begonnen, kurz nach der Ankündigung, dass der .NET Reflector nicht mehr kostenlos sein würde ([Jeroen Wiert Pluimers, 2011][reflector]). Seine Decompiler-Engine kam im April 2011 in SharpDevelop. Visual Studio 2017 15.6 nutzte ILSpy, um dekompilierten Quellcode anzuzeigen, wenn man zu einer Definition ohne Quellcode wechselte ([Versionshinweise][vs156]). ILSpy 11.0 ersetzte am 12. August 2026 seine WPF-Benutzeroberfläche durch eine in Avalonia, die auch unter Linux und macOS läuft ([Versionshinweise][ilspy11]).
- **NRefactory** analysierte C#-Code in SharpDevelop und in MonoDevelop; Entwickler beider Projekte arbeiteten daran (*.NET 传奇*, Band 1, Kapitel 16).

Nicht alles in der Arbeitsumgebung stammte vom Team. **AvalonDock**, die Andockbibliothek der WPF-Arbeitsumgebung, wurde von Adolfo Marinucci geschaffen, und SharpDevelop behielt eine Kopie davon unter seiner Lizenz ([Lizenz][avalondock-license]).

## Die Lizenz {#the-license}

SharpDevelop stand zunächst unter der GPL. Am 18. Dezember 2005 wechselte es zur LGPL ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) und am 25. Januar 2014 zur MIT-Lizenz ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). Auch OpenDevelop steht unter der MIT-Lizenz.

## Das Ende der Entwicklung {#the-end-of-development}

Version 5.1 vom April 2016 war das letzte Release. Im September 2017 [bestätigte][end] Daniel Grunwald, dass das Projekt nicht mehr entwickelt wird. Die Unterstützung von C# 7 und .NET Core hätte mindestens zwei Personenjahre gekostet, zu viel für ein Hobbyprojekt. Der Quellcode wurde im Oktober 2019 mit `v5.1-archival` markiert, und das [Repository][repo] wurde am 16. Oktober 2020 archiviert.

Die MIT-Lizenz erlaubt jedem, den Code zu ändern und zu veröffentlichen, aber sie bringt keine Leute mit, die Zeit zur Pflege haben. Die Teile mit eigenen Benutzern und Betreuern, etwa ILSpy und AvalonEdit, gingen weiter; die IDE als Ganzes blieb stehen.

## Das Team {#the-team}

Die README der letzten Version nennt:

- Mike Krüger, Gründer
- Daniel Grunwald, technischer Leiter
- Matt Ward
- Siegfried Pammer
- David Srbecky, Debugger
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, Projektmanagement
- Bernhard Spuida

Viele weitere Menschen haben beigetragen; das [Repository][repo] enthält die vollständige Aufzeichnung. OpenDevelop bewahrt ihre Historie in Git, und seine Lizenz behält den Vermerk „Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team“ ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
