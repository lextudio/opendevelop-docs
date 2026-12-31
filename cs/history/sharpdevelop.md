# SharpDevelop, 2000 až 2019

## Editor pro zkušební verzi .NET {#an-editor-for-a-preview-of-net}

Mike Krüger začal se SharpDevelopem, psaným také #develop, 11. září 2000, když zkoušel první veřejnou zkušební verzi .NET Framework 1.0. Neexistovalo pro něj žádné IDE, které by si lidé mohli pořídit, a tak Mike napsal editor, který uměl spustit kompilátor. Už první verze měly zvýrazňování syntaxe, šablony kódu, průzkumníka projektu a konfigurovatelnou nabídku nástrojů ([Christoph Wille, „Happy Anniversary“][anniversary], [seznam změn][changes]).

Mike později napsal, že projekt mu oddálil vysokoškolský titul o několik let. Asi půl roku po začátku Christoph Wille nabídl, že projekt bude sponzorovat, a stal se vedoucím týmu ([Mike Krüger, 2008][kruger]). První parser C# přispěla Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, díl 1, kapitola 16; v čínštině).

Přidali se další lidé a projekt běžel ve spolupráci s AlphaSierraPapa, společností v rakouském Leobenu. Tým popsal, jak byl program postaven, v knize *Dissecting a C# Application: Inside SharpDevelop* od Christiana Holma, Mika Krügera a Bernharda Spuidy (2003).

Visual Studio .NET vyšlo v únoru 2002. Jeho plné edice byly drahé a ne každý si mohl koupit akademickou edici, takže bezplatné IDE mělo své místo. SharpDevelop stavěl na dalších tehdejších open-source nástrojích, jako jsou NAnt, NUnit a NCover, a zůstal oblíbený pro vývoj řízený testy i po vydání Visual Studia (*.NET 传奇*, díl 1, kapitola 16).

Mike z projektu odešel v roce 2005, kdy byla většina práce od verze 1.1 k 2.0 hotová. Daniel Grunwald, který se k vývoji připojil přibližně v té době ([Mike Krüger, 2008][kruger]), se později stal technickým vedoucím.

## MonoDevelop, samostatná linie {#monodevelop-a-separate-line}

Koncem roku 2003 začal Pedro Abelleira přesouvat editor a engine doplňování na Gtk#, aby mohly běžet v Linuxu. Z toho se stal MonoDevelop, který pak udržoval Todd Berman ([Miguel de Icaza, 2008][monodevelop]). Obě IDE se vyvíjela samostatně; Mike Krüger se k MonoDevelopu připojil v dubnu 2007 ([Mike Krüger, 2008][kruger]).

Od roku 2008 byl MonoDevelop také IDE dodávaným s Unity. Xamarin později vydal Xamarin Studio, které spojovalo jádro MonoDevelopu s vlastními doplňky s uzavřeným zdrojovým kódem a podporovalo Windows a OS X, ale ne Linux (*.NET 传奇*, díl 1, kapitola 16). Poté, co Microsoft koupil Xamarin, se z Xamarin Studia stalo Visual Studio pro Mac ([Wikipedie][mdwiki]). V Unity 2018.1 instalátor pro Mac obsahoval místo MonoDevelopu Visual Studio pro Mac ([Jb Evain, 2018][evain]). Visual Studio pro Mac bylo ukončeno 31. srpna 2024 (poznámka v horní části téže stránky).

Vývoj v repozitáři MonoDevelop od Microsoftu na GitHubu skončil commitem z 29. ledna 2020 ([Lex Li, 2020][mdend]). V roce 2021 následovalo jen několik údržbových commitů a repozitář je archivován. Komunitní projekt [dotdevelop][dotdevelop] pokračuje v MonoDevelopu od tohoto posledního vývojového commitu s uživatelským rozhraním v GTK. Jeho plán z roku 2023 počítal s přechodem z GTK 2 na GTK 3; tento issue byl v prosinci 2026 stále otevřený ([dotdevelop #109][gtk3]).

Dnes tedy existují dvě samostatné linie: dotdevelop pokračuje v MonoDevelopu a [OpenDevelop](opendevelop.md) v SharpDevelopu. Jejich raná historie je společná, ale každý se už mnoho let vyvíjí sám.

## Vydání {#releases}

Historie gitu začíná v lednu 2005, kdy byl kód v Subversion.

| Verze | Datum | Hlavní změny |
|---|---|---|
| 2.0 | červenec 2006 | Pokrytí kódu, podpora Boo, šablony ASP.NET |
| 2.1 | březen 2007 | Cílení na několik frameworků, FxCop, WiX, sada nástrojů pro prostředky |
| 2.2 | červen 2007 | Lepší šablony, SharpDevelop Reports 2.2 |
| 3.0 | únor 2009 | Doplňování C# 3.0, F# a IronPython, přepsaný ladicí program, paralelní sestavení |
| 3.1 | září 2009 | Profiler; návrhář Windows Forms pro IronPython |
| 3.2 | květen 2010 | Podpora IronRuby |
| 4.0 | leden 2011 | Nové pracovní prostředí a textový editor, oboje ve WPF; podpora .NET 4.0; doplněk pro Git |
| 4.1 | září 2011 | NuGet, šablony T4, vizualizéry ladicího programu |
| 4.2 | květen 2012 | Podpora .NET 4.5, ASP.NET MVC 3, analýza kvality kódu |
| 4.3 | březen 2013 | Přenositelné knihovny, migrace Entity Frameworku |
| 4.4 | prosinec 2013 | Podpora .NET 4.5.1 |
| 5.0 | říjen 2014 | Nový engine C# založený na NRefactory 5; pouze C# |
| 5.1 | duben 2016 | Podpora TypeScriptu, vylepšení návrháře WPF |

[Seznam změn][changes] uvádí každé vydání.

Počty commitů v historii gitu za jednotlivé roky ukazují, jak byl projekt aktivní:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Co z toho vzešlo {#what-came-out-of-it}

Několik částí SharpDevelopu se používá daleko za jeho hranicemi:

- **AvalonEdit**, textový editor pro WPF napsaný týmem SharpDevelop ([repozitář][avalonedit]), byl do SharpDevelopu přidán v listopadu 2008.
- **ILSpy**, dekompilátor .NET, tým zahájil v únoru 2011, krátce po oznámení, že .NET Reflector už nebude zdarma ([Jeroen Wiert Pluimers, 2011][reflector]). Jeho dekompilační engine se do SharpDevelopu dostal v dubnu 2011. Visual Studio 2017 15.6 používalo ILSpy k zobrazení dekompilovaného zdrojového kódu při přechodu k definici bez zdrojového kódu ([poznámky k vydání][vs156]). ILSpy 11.0 z 12. srpna 2026 nahradil své uživatelské rozhraní ve WPF rozhraním v Avalonia, které běží i v Linuxu a macOS ([poznámky k vydání][ilspy11]).
- **NRefactory** analyzovalo kód C# v SharpDevelopu i v MonoDevelopu; pracovali na něm vývojáři obou projektů (*.NET 传奇*, díl 1, kapitola 16).

Ne všechno v pracovním prostředí vytvořil tým. **AvalonDock**, dokovací knihovnu pracovního prostředí ve WPF, vytvořil Adolfo Marinucci a SharpDevelop si ponechával její kopii pod jeho licencí ([licence][avalondock-license]).

## Licence {#the-license}

SharpDevelop byl nejprve pod GPL. Dne 18. prosince 2005 přešel na LGPL ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) a 25. ledna 2014 na licenci MIT ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop je rovněž pod licencí MIT.

## Konec vývoje {#the-end-of-development}

Verze 5.1 z dubna 2016 byla posledním vydáním. V září 2017 Daniel Grunwald [potvrdil][end], že projekt se už nevyvíjí. Podpora C# 7 a .NET Core by vyžadovala nejméně dva člověkoroky, což je na koníčkový projekt příliš. Zdrojový kód byl v říjnu 2019 označen značkou `v5.1-archival` a [repozitář][repo] byl archivován 16. října 2020.

Licence MIT dovoluje komukoli kód měnit a publikovat, ale nepřináší lidi, kteří mají čas ho udržovat. Části, které měly vlastní uživatele a správce, například ILSpy a AvalonEdit, pokračovaly; IDE jako celek se zastavilo.

## Tým {#the-team}

README poslední verze jmenuje:

- Mike Krüger, zakladatel
- Daniel Grunwald, technický vedoucí
- Matt Ward
- Siegfried Pammer
- David Srbecky, ladicí program
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, řízení projektu
- Bernhard Spuida

Přispělo mnoho dalších lidí; úplný záznam je v [repozitáři][repo]. OpenDevelop uchovává jejich historii v gitu a jeho licence zachovává oznámení „Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team“ ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
