# SharpDevelop, 2000 tot 2019

## Een editor voor een preview van .NET {#an-editor-for-a-preview-of-net}

Mike Krüger begon SharpDevelop, ook geschreven als #develop, op 11 september 2000, tijdens het uitproberen van de eerste openbare preview van het .NET Framework 1.0. Er was geen IDE voor te krijgen, dus schreef Krüger een editor die de compiler kon uitvoeren. De eerste versies hadden al syntaxiskleuring, codesjablonen, een projectverkenner en een configureerbaar menu met hulpprogramma’s ([Christoph Wille, "Happy Anniversary"][anniversary], [wijzigingenlogboek][changes]).

Krüger schreef later dat het project de universitaire studie enkele jaren had vertraagd. Ongeveer een half jaar na de start bood Christoph Wille aan het te sponsoren en werd de leider van het team ([Mike Krüger, 2008][kruger]). De eerste C#-parser werd bijgedragen door Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, deel 1, hoofdstuk 16; in het Chinees).

Meer mensen sloten zich aan, en het project werd geleid met AlphaSierraPapa, een bedrijf in Leoben, Oostenrijk. Het team beschreef hoe het programma was gebouwd in een boek, *Dissecting a C# Application: Inside SharpDevelop*, van Christian Holm, Mike Krüger en Bernhard Spuida (2003).

Visual Studio .NET verscheen in februari 2002. De volledige edities waren duur, en niet iedereen kon de academische editie kopen, dus was er plaats voor een gratis IDE. SharpDevelop bouwde voort op andere open-sourcehulpmiddelen van die tijd, zoals NAnt, NUnit en NCover, en bleef populair voor testgestuurde ontwikkeling nadat Visual Studio was uitgebracht (*.NET 传奇*, deel 1, hoofdstuk 16).

Krüger verliet het project in 2005, toen het werk van 1.1 naar 2.0 grotendeels klaar was. Daniel Grunwald, die rond die tijd bij de ontwikkeling kwam ([Mike Krüger, 2008][kruger]), werd later de technisch leider.

## MonoDevelop, een aparte lijn {#monodevelop-a-separate-line}

Eind 2003 begon Pedro Abelleira de editor en de voltooiingsengine naar Gtk# te verplaatsen, zodat ze op Linux konden draaien. Dat werd MonoDevelop, dat daarna door Todd Berman werd onderhouden ([Miguel de Icaza, 2008][monodevelop]). De twee IDE’s ontwikkelden zich afzonderlijk; Mike Krüger kwam in april 2007 bij MonoDevelop ([Mike Krüger, 2008][kruger]).

Vanaf 2008 was MonoDevelop ook de IDE die met Unity werd meegeleverd. Xamarin bracht later Xamarin Studio uit, dat de kern van MonoDevelop combineerde met eigen invoegtoepassingen met gesloten broncode en Windows en OS X ondersteunde, maar geen Linux (*.NET 传奇*, deel 1, hoofdstuk 16). Nadat Microsoft Xamarin had gekocht, werd Xamarin Studio Visual Studio voor Mac ([Wikipedia][mdwiki]). In Unity 2018.1 bevatte het Mac-installatieprogramma Visual Studio voor Mac in plaats van MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio voor Mac is op 31 augustus 2024 stopgezet (de opmerking bovenaan dezelfde pagina).

De ontwikkeling in de MonoDevelop-opslagplaats van Microsoft op GitHub eindigde met de commit van 29 januari 2020 ([Lex Li, 2020][mdend]). In 2021 volgden nog slechts enkele onderhoudscommits, en de opslagplaats is gearchiveerd. Het communityproject [dotdevelop][dotdevelop] zet MonoDevelop voort vanaf die laatste ontwikkelcommit, met een GTK-gebruikersinterface. De roadmap van 2023 plande een overstap van GTK 2 naar GTK 3; dat issue stond in december 2026 nog open ([dotdevelop #109][gtk3]).

Er zijn nu dus twee afzonderlijke lijnen: dotdevelop zet MonoDevelop voort en [OpenDevelop](opendevelop.md) zet SharpDevelop voort. Hun vroege geschiedenis is gedeeld, maar elk heeft zich vele jaren zelfstandig ontwikkeld.

## Releases {#releases}

De git-geschiedenis begint in januari 2005, toen de code in Subversion stond.

| Versie | Datum | Belangrijkste wijzigingen |
|---|---|---|
| 2.0 | Juli 2006 | Codedekking, ondersteuning voor Boo, ASP.NET-sjablonen |
| 2.1 | Maart 2007 | Meerdere frameworks als doel, FxCop, WiX, resourcetoolkit |
| 2.2 | Juni 2007 | Betere sjablonen, SharpDevelop Reports 2.2 |
| 3.0 | Februari 2009 | Voltooiing voor C# 3.0, F# en IronPython, een herschreven debugger, parallelle builds |
| 3.1 | September 2009 | Een profiler; een Windows Forms-designer voor IronPython |
| 3.2 | Mei 2010 | Ondersteuning voor IronRuby |
| 4.0 | Januari 2011 | Een nieuwe werkbank en teksteditor, beide in WPF; ondersteuning voor .NET 4.0; een Git-invoegtoepassing |
| 4.1 | September 2011 | NuGet, T4-sjablonen, visualizers voor de debugger |
| 4.2 | Mei 2012 | Ondersteuning voor .NET 4.5, ASP.NET MVC 3, analyse van de codekwaliteit |
| 4.3 | Maart 2013 | Draagbare bibliotheken, migraties van Entity Framework |
| 4.4 | December 2013 | Ondersteuning voor .NET 4.5.1 |
| 5.0 | Oktober 2014 | Een nieuwe C#-engine op basis van NRefactory 5; alleen C# |
| 5.1 | April 2016 | Ondersteuning voor TypeScript, verbeteringen aan de WPF-designer |

Het [wijzigingenlogboek][changes] vermeldt elke release.

Het aantal commits per jaar in de git-geschiedenis laat zien hoe actief het project was:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Wat eruit is voortgekomen {#what-came-out-of-it}

Verschillende onderdelen van SharpDevelop worden ver daarbuiten gebruikt:

- **AvalonEdit**, de WPF-teksteditor die door het SharpDevelop-team is geschreven ([opslagplaats][avalonedit]), werd in november 2008 aan SharpDevelop toegevoegd.
- **ILSpy**, de .NET-decompiler, werd door het team in februari 2011 gestart, kort na de aankondiging dat .NET Reflector niet langer gratis zou zijn ([Jeroen Wiert Pluimers, 2011][reflector]). De decompiler-engine ervan kwam in april 2011 in SharpDevelop. Visual Studio 2017 15.6 gebruikte ILSpy om gedecompileerde broncode te tonen wanneer u naar een definitie zonder broncode gaat ([releaseopmerkingen][vs156]). ILSpy 11.0 verving op 12 augustus 2026 de WPF-gebruikersinterface door een in Avalonia, die ook op Linux en macOS draait ([releaseopmerkingen][ilspy11]).
- **NRefactory** analyseerde C#-code in SharpDevelop en in MonoDevelop; ontwikkelaars van beide projecten werkten eraan (*.NET 传奇*, deel 1, hoofdstuk 16).

Niet alles in de werkbank is door het team gemaakt. **AvalonDock**, de bibliotheek voor vastzetbare vensters van de WPF-werkbank, is gemaakt door Adolfo Marinucci, en SharpDevelop bewaarde er een kopie van onder diens licentie ([licentie][avalondock-license]).

## De licentie {#the-license}

SharpDevelop viel eerst onder de GPL. Het veranderde op 18 december 2005 naar de LGPL ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) en op 25 januari 2014 naar de MIT-licentie ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop valt ook onder de MIT-licentie.

## Het einde van de ontwikkeling {#the-end-of-development}

Versie 5.1, in april 2016, was de laatste release. In september 2017 [bevestigde][end] Daniel Grunwald dat het project niet meer werd ontwikkeld. Ondersteuning voor C# 7 en .NET Core zou minstens twee persoonsjaren hebben gekost, te veel voor een hobbyproject. De broncode kreeg in oktober 2019 de tag `v5.1-archival`, en de [opslagplaats][repo] werd op 16 oktober 2020 gearchiveerd.

De MIT-licentie laat iedereen de code wijzigen en publiceren, maar brengt geen mensen mee die tijd hebben om haar te onderhouden. De delen met eigen gebruikers en beheerders, zoals ILSpy en AvalonEdit, gingen door; de IDE als geheel stopte.

## Het team {#the-team}

De README van de laatste versie noemt:

- Mike Krüger, oprichter
- Daniel Grunwald, technisch leider
- Matt Ward
- Siegfried Pammer
- David Srbecky, debugger
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, projectleiding
- Bernhard Spuida

Veel meer mensen hebben bijgedragen; de [opslagplaats][repo] bevat het volledige overzicht. OpenDevelop bewaart hun geschiedenis in git, en de licentie behoudt de vermelding "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
