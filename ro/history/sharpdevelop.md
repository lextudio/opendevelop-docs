# SharpDevelop, 2000–2019

## Un editor pentru o versiune preliminară a .NET {#an-editor-for-a-preview-of-net}

Mike Krüger a pornit SharpDevelop, scris și #develop, la 11 septembrie 2000, în timp ce încerca prima versiune preliminară publică a .NET Framework 1.0. Nu exista niciun IDE pentru ea pe care oamenii să îl poată obține, așa că Mike a scris un editor care putea rula compilatorul. Primele versiuni aveau deja evidențierea sintaxei, șabloane de cod, un explorator de proiecte și un meniu de instrumente configurabil ([Christoph Wille, „Happy Anniversary”][anniversary], [jurnalul modificărilor][changes]).

Mike a scris mai târziu că proiectul i-a întârziat diploma universitară cu câțiva ani. La aproximativ jumătate de an de la început, Christoph Wille s-a oferit să îl sponsorizeze și a devenit conducătorul echipei ([Mike Krüger, 2008][kruger]). Primul parser C# a fost contribuția Andreei Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volumul 1, capitolul 16; în chineză).

S-au alăturat mai mulți oameni, iar proiectul a fost condus împreună cu AlphaSierraPapa, o companie din Leoben, Austria. Echipa a descris cum a fost construit programul într-o carte, *Dissecting a C# Application: Inside SharpDevelop*, de Christian Holm, Mike Krüger și Bernhard Spuida (2003).

Visual Studio .NET a apărut în februarie 2002. Edițiile sale complete erau scumpe și nu toată lumea putea cumpăra ediția academică, așa că un IDE gratuit își avea locul. SharpDevelop se baza pe alte instrumente open source ale vremii, cum ar fi NAnt, NUnit și NCover, și a rămas popular pentru dezvoltarea bazată pe teste și după apariția Visual Studio (*.NET 传奇*, volumul 1, capitolul 16).

Mike a părăsit proiectul în 2005, când lucrul de la 1.1 la 2.0 era în mare parte terminat. Daniel Grunwald, care s-a alăturat dezvoltării în acea perioadă ([Mike Krüger, 2008][kruger]), a devenit mai târziu liderul tehnic.

## MonoDevelop, o linie separată {#monodevelop-a-separate-line}

La sfârșitul lui 2003, Pedro Abelleira a început să mute editorul și motorul de completare pe Gtk#, ca să poată rula pe Linux. Acesta a devenit MonoDevelop, pe care l-a întreținut apoi Todd Berman ([Miguel de Icaza, 2008][monodevelop]). Cele două IDE-uri s-au dezvoltat separat; Mike Krüger s-a alăturat MonoDevelop în aprilie 2007 ([Mike Krüger, 2008][kruger]).

Din 2008, MonoDevelop a fost și IDE-ul livrat cu Unity. Xamarin a lansat mai târziu Xamarin Studio, care combina nucleul MonoDevelop cu propriile suplimente cu sursă închisă și accepta Windows și OS X, dar nu Linux (*.NET 传奇*, volumul 1, capitolul 16). După ce Microsoft a cumpărat Xamarin, Xamarin Studio a devenit Visual Studio for Mac ([Wikipedia][mdwiki]). În Unity 2018.1, programul de instalare pentru Mac includea Visual Studio for Mac în locul MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio for Mac a fost retras la 31 august 2024 (nota din partea de sus a aceleiași pagini).

Dezvoltarea din depozitul MonoDevelop al Microsoft de pe GitHub s-a încheiat cu commit-ul din 29 ianuarie 2020 ([Lex Li, 2020][mdend]). În 2021 au urmat doar câteva commit-uri de întreținere, iar depozitul este arhivat. Proiectul comunitar [dotdevelop][dotdevelop] continuă MonoDevelop de la acel ultim commit de dezvoltare, cu o interfață GTK. Foaia sa de parcurs din 2023 plănuia trecerea de la GTK 2 la GTK 3; acea problemă era încă deschisă în decembrie 2026 ([dotdevelop #109][gtk3]).

Așadar, astăzi există două linii separate: dotdevelop continuă MonoDevelop, iar [OpenDevelop](opendevelop.md) continuă SharpDevelop. Istoria lor timpurie este comună, dar fiecare s-a dezvoltat singur timp de mulți ani.

## Lansări {#releases}

Istoricul git începe în ianuarie 2005, când codul se afla în Subversion.

| Versiune | Dată | Modificări principale |
|---|---|---|
| 2.0 | Iulie 2006 | Acoperirea codului, suport pentru Boo, șabloane ASP.NET |
| 2.1 | Martie 2007 | Țintirea mai multor framework-uri, FxCop, WiX, set de instrumente pentru resurse |
| 2.2 | Iunie 2007 | Șabloane mai bune, SharpDevelop Reports 2.2 |
| 3.0 | Februarie 2009 | Completare pentru C# 3.0, F# și IronPython, un depanator rescris, compilări în paralel |
| 3.1 | Septembrie 2009 | Un profiler; un designer Windows Forms pentru IronPython |
| 3.2 | Mai 2010 | Suport pentru IronRuby |
| 4.0 | Ianuarie 2011 | Un spațiu de lucru și un editor de text noi, ambele în WPF; suport pentru .NET 4.0; un supliment Git |
| 4.1 | Septembrie 2011 | NuGet, șabloane T4, vizualizatoare pentru depanator |
| 4.2 | Mai 2012 | Suport pentru .NET 4.5, ASP.NET MVC 3, analiza calității codului |
| 4.3 | Martie 2013 | Biblioteci portabile, migrări Entity Framework |
| 4.4 | Decembrie 2013 | Suport pentru .NET 4.5.1 |
| 5.0 | Octombrie 2014 | Un nou motor C# bazat pe NRefactory 5; numai C# |
| 5.1 | Aprilie 2016 | Suport pentru TypeScript, îmbunătățiri ale designerului WPF |

[Jurnalul modificărilor][changes] listează fiecare lansare.

Commit-urile din istoricul git pe ani arată cât de activ a fost proiectul:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Ce a ieșit din el {#what-came-out-of-it}

Mai multe părți din SharpDevelop sunt folosite mult dincolo de el:

- **AvalonEdit**, editorul de text WPF scris de echipa SharpDevelop ([depozitul][avalonedit]), a fost adăugat în SharpDevelop în noiembrie 2008.
- **ILSpy**, decompilatorul .NET, a fost pornit de echipă în februarie 2011, la puțin timp după anunțul că .NET Reflector nu va mai fi gratuit ([Jeroen Wiert Pluimers, 2011][reflector]). Motorul său de decompilare a intrat în SharpDevelop în aprilie 2011. Visual Studio 2017 15.6 folosea ILSpy pentru a arăta sursa decompilată când mergeați la o definiție fără sursă ([note de lansare][vs156]). ILSpy 11.0, la 12 august 2026, și-a înlocuit interfața WPF cu una în Avalonia, care rulează și pe Linux și macOS ([note de lansare][ilspy11]).
- **NRefactory** analiza codul C# în SharpDevelop și în MonoDevelop; la el au lucrat dezvoltatori din ambele proiecte (*.NET 传奇*, volumul 1, capitolul 16).

Nu totul din spațiul de lucru a fost făcut de echipă. **AvalonDock**, biblioteca de andocare a spațiului de lucru WPF, a fost creată de Adolfo Marinucci, iar SharpDevelop păstra o copie a ei sub licența autorului ([licență][avalondock-license]).

## Licența {#the-license}

SharpDevelop a fost mai întâi sub GPL. A trecut la LGPL la 18 decembrie 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) și la licența MIT la 25 ianuarie 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). Și OpenDevelop este sub licența MIT.

## Sfârșitul dezvoltării {#the-end-of-development}

Versiunea 5.1, din aprilie 2016, a fost ultima lansare. În septembrie 2017, Daniel Grunwald [a confirmat][end] că proiectul nu mai este dezvoltat. Suportul pentru C# 7 și .NET Core ar fi cerut cel puțin doi ani-om, prea mult pentru un proiect de hobby. Sursa a fost etichetată `v5.1-archival` în octombrie 2019, iar [depozitul][repo] a fost arhivat la 16 octombrie 2020.

Licența MIT permite oricui să modifice și să publice codul, dar nu aduce oameni care au timp să îl întrețină. Părțile care aveau propriii utilizatori și întreținători, cum ar fi ILSpy și AvalonEdit, au mers mai departe; IDE-ul în ansamblu s-a oprit.

## Echipa {#the-team}

README-ul versiunii finale îi numește pe:

- Mike Krüger, fondator
- Daniel Grunwald, lider tehnic
- Matt Ward
- Siegfried Pammer
- David Srbecky, depanator
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, managementul proiectului
- Bernhard Spuida

Au contribuit mult mai mulți oameni; [depozitul][repo] păstrează evidența completă. OpenDevelop le păstrează istoricul în git, iar licența sa păstrează notificarea „Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team” ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
