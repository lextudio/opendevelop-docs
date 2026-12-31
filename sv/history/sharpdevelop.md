# SharpDevelop, 2000 till 2019

## En redigerare för en förhandsversion av .NET {#an-editor-for-a-preview-of-net}

Mike Krüger startade SharpDevelop, även skrivet #develop, den 11 september 2000, när Krüger provade den första publika förhandsversionen av .NET Framework 1.0. Det fanns ingen utvecklingsmiljö för den som folk kunde få tag på, så Mike skrev en redigerare som kunde köra kompilatorn. De första versionerna hade redan syntaxfärgning, kodmallar, en projektutforskare och en konfigurerbar verktygsmeny ([Christoph Wille, ”Happy Anniversary”][anniversary], [ändringsloggen][changes]).

Mike skrev senare att projektet försenade Mikes universitetsexamen med flera år. Ungefär ett halvår efter starten erbjöd sig Christoph Wille att sponsra det och blev teamets ledare ([Mike Krüger, 2008][kruger]). Den första C#-tolken bidrogs av Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volym 1, kapitel 16; på kinesiska).

Fler anslöt sig, och projektet drevs tillsammans med AlphaSierraPapa, ett företag i Leoben i Österrike. Teamet beskrev hur programmet byggdes i en bok, *Dissecting a C# Application: Inside SharpDevelop*, av Christian Holm, Mike Krüger och Bernhard Spuida (2003).

Visual Studio .NET kom ut i februari 2002. De fullständiga utgåvorna var dyra, och alla kunde inte köpa den akademiska utgåvan, så en kostnadsfri utvecklingsmiljö hade en plats. SharpDevelop byggde på andra verktyg med öppen källkod från den tiden, såsom NAnt, NUnit och NCover, och förblev populär för testdriven utveckling efter att Visual Studio hade släppts (*.NET 传奇*, volym 1, kapitel 16).

Mike lämnade projektet 2005, när arbetet från 1.1 till 2.0 till största delen var klart. Daniel Grunwald, som anslöt sig till utvecklingen ungefär då ([Mike Krüger, 2008][kruger]), blev senare teknisk ledare.

## MonoDevelop, en separat linje {#monodevelop-a-separate-line}

I slutet av 2003 började Pedro Abelleira flytta redigeraren och kompletteringsmotorn till Gtk#, så att de kunde köras på Linux. Det blev MonoDevelop, som Todd Berman sedan underhöll ([Miguel de Icaza, 2008][monodevelop]). De två utvecklingsmiljöerna utvecklades separat; Mike Krüger anslöt sig till MonoDevelop i april 2007 ([Mike Krüger, 2008][kruger]).

Från 2008 var MonoDevelop också den utvecklingsmiljö som följde med Unity. Xamarin släppte senare Xamarin Studio, som kombinerade MonoDevelop-kärnan med egna tillägg med sluten källkod och stödde Windows och OS X, men inte Linux (*.NET 传奇*, volym 1, kapitel 16). Efter att Microsoft köpt Xamarin blev Xamarin Studio Visual Studio for Mac ([Wikipedia][mdwiki]). I Unity 2018.1 innehöll installationsprogrammet för Mac Visual Studio for Mac i stället för MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio for Mac lades ned den 31 augusti 2024 (anteckningen överst på samma sida).

Utvecklingen i Microsofts MonoDevelop-lagringsplats på GitHub avslutades med commiten den 29 januari 2020 ([Lex Li, 2020][mdend]). Endast ett fåtal underhållscommits följde 2021, och lagringsplatsen är arkiverad. Communityprojektet [dotdevelop][dotdevelop] fortsätter MonoDevelop från den sista utvecklingscommiten, med ett GTK-gränssnitt. Dess färdplan från 2023 planerade en flytt från GTK 2 till GTK 3; det ärendet var fortfarande öppet i december 2026 ([dotdevelop #109][gtk3]).

Så det finns två separata linjer i dag: dotdevelop fortsätter MonoDevelop, och [OpenDevelop](opendevelop.md) fortsätter SharpDevelop. Den tidiga historien är gemensam, men var och en har utvecklats för sig i många år.

## Utgåvor {#releases}

Git-historiken börjar i januari 2005, när koden låg i Subversion.

| Version | Datum | Viktigaste ändringarna |
|---|---|---|
| 2.0 | Juli 2006 | Kodtäckning, stöd för Boo, ASP.NET-mallar |
| 2.1 | Mars 2007 | Flera målramverk, FxCop, WiX, resursverktyg |
| 2.2 | Juni 2007 | Bättre mallar, SharpDevelop Reports 2.2 |
| 3.0 | Februari 2009 | Komplettering för C# 3.0, F# och IronPython, en omskriven felsökare, parallella byggen |
| 3.1 | September 2009 | En profilerare; en Windows Forms-designer för IronPython |
| 3.2 | Maj 2010 | Stöd för IronRuby |
| 4.0 | Januari 2011 | En ny arbetsmiljö och textredigerare, båda i WPF; stöd för .NET 4.0; ett Git-tillägg |
| 4.1 | September 2011 | NuGet, T4-mallar, felsökningsvisualiserare |
| 4.2 | Maj 2012 | Stöd för .NET 4.5, ASP.NET MVC 3, kodkvalitetsanalys |
| 4.3 | Mars 2013 | Portabla bibliotek, migreringar för Entity Framework |
| 4.4 | December 2013 | Stöd för .NET 4.5.1 |
| 5.0 | Oktober 2014 | En ny C#-motor byggd på NRefactory 5; endast C# |
| 5.1 | April 2016 | Stöd för TypeScript, förbättringar av WPF-designern |

[Ändringsloggen][changes] listar alla utgåvor.

Antalet commits per år i git-historiken visar hur aktivt projektet var:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Vad det gav upphov till {#what-came-out-of-it}

Flera delar av SharpDevelop används långt utanför det:

- **AvalonEdit**, WPF-textredigeraren som SharpDevelop-teamet skrev ([lagringsplats][avalonedit]), lades till i SharpDevelop i november 2008.
- **ILSpy**, .NET-dekompilatorn, startades av teamet i februari 2011, kort efter tillkännagivandet att .NET Reflector inte längre skulle vara kostnadsfri ([Jeroen Wiert Pluimers, 2011][reflector]). Dess dekompilatormotor kom in i SharpDevelop i april 2011. Visual Studio 2017 15.6 använde ILSpy för att visa dekompilerad källkod när du går till en definition utan källkod ([versionsinformation][vs156]). ILSpy 11.0, den 12 augusti 2026, ersatte sitt WPF-gränssnitt med ett i Avalonia, som även körs på Linux och macOS ([versionsinformation][ilspy11]).
- **NRefactory** analyserade C#-kod i SharpDevelop och i MonoDevelop; utvecklare från båda projekten arbetade med det (*.NET 传奇*, volym 1, kapitel 16).

Allt i arbetsmiljön gjordes inte av teamet. **AvalonDock**, dockningsbiblioteket för WPF-arbetsmiljön, skapades av Adolfo Marinucci, och SharpDevelop behöll en kopia av det under Marinuccis licens ([licens][avalondock-license]).

## Licensen {#the-license}

SharpDevelop stod först under GPL. Licensen byttes till LGPL den 18 december 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), och till MIT-licensen den 25 januari 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). Även OpenDevelop står under MIT-licensen.

## Utvecklingens slut {#the-end-of-development}

Version 5.1, i april 2016, var den sista utgåvan. I september 2017 [bekräftade][end] Daniel Grunwald att projektet inte längre utvecklades. Stöd för C# 7 och .NET Core skulle ha krävt minst två personår, för mycket för ett hobbyprojekt. Källkoden taggades `v5.1-archival` i oktober 2019, och [lagringsplatsen][repo] arkiverades den 16 oktober 2020.

MIT-licensen låter vem som helst ändra och publicera koden, men den för inte med sig människor som har tid att underhålla den. De delar som hade egna användare och underhållare, såsom ILSpy och AvalonEdit, levde vidare; utvecklingsmiljön som helhet stannade.

## Teamet {#the-team}

README-filen i den sista versionen nämner:

- Mike Krüger, grundare
- Daniel Grunwald, teknisk ledare
- Matt Ward
- Siegfried Pammer
- David Srbecky, felsökaren
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, projektledning
- Bernhard Spuida

Många fler har bidragit; [lagringsplatsen][repo] har hela förteckningen. OpenDevelop bevarar deras historik i git, och licensen behåller meddelandet ”Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team” ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
