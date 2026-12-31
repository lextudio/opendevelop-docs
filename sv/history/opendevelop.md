# OpenDevelop, sedan 2026

## Nystarten {#the-restart}

LeXtudio förgrenade SharpDevelop den 3 juli 2026. Den första commiten, av Lex Li samma dag, flyttade de första projekten till .NET 11 och började ta bort Windows Forms. Förgreningen behåller hela git-historiken, så SharpDevelop-teamets arbete syns fortfarande i den.

Även versionsnumren fortsätter: den första utgåvan av OpenDevelop var 5.2, efter SharpDevelop 5.1.

OpenDevelop fortsätter SharpDevelop, inte MonoDevelop. MonoDevelop-linjen lever vidare separat i dotdevelop; se [MonoDevelop, en separat linje](sharpdevelop.md#monodevelop-a-separate-line).

Svårigheterna att hålla den linjen vid liv började före nystarten 2026. Microsoft avslutade utvecklingen av sin publika MonoDevelop-lagringsplats i januari 2020, och communityn fortsatte den som dotdevelop. Senare, 2023, meddelade Microsoft att Visual Studio for Mac skulle läggas ned; stödet upphörde 2024 ([Microsofts meddelande](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Det var separata händelser, men de lämnade utvecklare som förlitade sig på den verktygsfamiljen med en allt smalare väg framåt. Lex Li arbetade med dotdevelop innan han återvände till SharpDevelops kodbas. Dess [GTK-modernisering][gtk3] förblev ofullbordad, och beroendet av Mono gjorde det dessutom svårare att uppdatera MSBuild. Felsökaren var en annan begränsning: Microsoft inskränkte licensen för vsdbg till angivna produkter, så 2019 kopplade Lex Li Samsungs netcoredbg med öppen källkod till MonoDevelop ([Lex Lis redogörelse](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [förklaring av licensen](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop och Project Roma {#unodevelop-and-project-roma}

Två tidigare experiment av LeXtudio använde [Uno Platform](https://platform.uno) i stället för WPF. När de påbörjades fanns det inget WPF med öppen källkod för macOS och Linux:

- [Project Roma][roma] var en sammansättningsbläddrare och dekompilator byggd på ILSpy och Uno Platform, för Windows och macOS. Den arkiverades den 13 augusti 2026 och är markerad som ersatt av OpenDevelop. Dess ikon är nu ikonen för [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] var en portering av SharpDevelop till Uno Platform, påbörjad i juli 2026. Den använde även MIT-licensierad kod från MonoDevelop (T4 och NuGet-tilläggen) och från XAML Studio. Den arkiverades den 30 augusti 2026.

Wiesław Šoltés tillkännagav LibreWPF den 4 juli 2026 ([tillkännagivandet][librewpf-announce]). Med det kunde SharpDevelops WPF-gränssnitt finnas kvar, så OpenDevelop flyttade SharpDevelop till LibreWPF, och under några veckor löpte de två projekten sida vid sida. UnoDevelops [synkroniseringslogg][unosync] har regeln ”Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop” (flytta först tjänster och kontrakt utan gränssnitt till OpenDevelop och länka sedan tillbaka dem till UnoDevelop). Så kom de tjänster som hittar och kör enhetstester med Microsoft.Testing.Platform in i OpenDevelop, och andra tjänster utan användargränssnitt delades på samma sätt. Det arbetet stannade i OpenDevelop när UnoDevelop upphörde.

## Att bli plattformsoberoende {#becoming-cross-platform}

SharpDevelop var ett Windows-program, eftersom WPF bara körs där. OpenDevelop körs på macOS och Linux med [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) och [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), som för WPF och Windows Forms till de systemen; se [UI-ramverk](../ui-framework/README.md).

LibreWPF och LibreWinForms är Wiesław Šoltés projekt. LibreWPF behåller den hanterade delen av WPF, såsom layout, kontroller, bindning och XAML, och ersätter renderingen som bara fungerar i Windows med [ProGPU][progpu], som ritar med WebGPU ([README för LibreWPF][librewpf-arch]). De första versionerna hade många fel som en utvecklingsmiljö stöter på direkt. I juli 2026 rapporterade Lex Li bland annat undermenyer som inte öppnades på macOS ([#1][lw1]), saknade ikoner ([#12][lw12]), dockningsfönster ([#26][lw26]) och fönsterfokus ([#43][lw43]). LeXtudio rättade sådana fel i sin egen gren och erbjöd rättningar uppströms; Wiesław Šoltés tog till exempel in en rättning av linjeskalning i ProGPU den 12 augusti 2026 ([#86][pg86]) och reservteckensnitt för kinesiska, japanska och koreanska på macOS i LibreWPF den 11 oktober 2026 ([#262][lw262]). I augusti 2026 startade Lex Li [OpenAvalon][openavalon] vid LeXtudio. Det samordnar källkoden för LibreWPF, LibreWinForms och ProGPU och publicerar en versionssynkroniserad uppsättning OpenAvalon-paket som OpenDevelop använder. Ändringar i OpenAvalons gren ingår inte i LibreWPF uppströms.

Andra delar ersattes med de verktyg som .NET-världen använder i dag:

- Roslyn i stället för NRefactory, för att förstå C# och Visual Basic;
- Microsoft.Testing.Platform i stället för de gamla testkörarna;
- SharpDbg, via Debug Adapter Protocol, i stället för den gamla felsökaren;
- designers som körs i egna processer, så att ett fel i en av dem inte stoppar utvecklingsmiljön.

MonoDevelop hade också gått från NRefactory till Roslyn efter att Microsoft gjort Roslyn till öppen källkod (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, kapitel 16; på kinesiska).

[SharpDbg][sharpdbg] är en .NET-felsökare med öppen källkod för Windows, macOS och Linux av Matt Parker, helt skriven i C#. Den påbörjades i december 2025 för Parkers egen utvecklingsmiljö, SharpIDE, och visar variabler med `DebuggerDisplay` och `DebuggerTypeProxy`. OpenDevelop använder LeXtudios [förgrening](https://github.com/lextudio/sharpdbg) med egna ändringar. Den första ändringen från LeXtudio, som startar programmet som ska felsökas, togs in i SharpDbg den 25 januari 2026 ([#6][sd6]); Matt Parker implementerade själv flera senare ändringar i huvudgrenen ([ett exempel][sd65]).

SharpIDE och det ursprungliga SharpDbg förblir separata projekt. LeXtudios SharpDbg-förgrening lade till funktioner för OpenDevelop, bland annat mobil felsökning och blandad hanterad/inbyggd felsökning. Deras ansvariga väljer sina egna prioriteringar; [lagringsplatsen uppströms](https://github.com/MattParkerDev/sharpdbg) och [förgreningen](https://github.com/lextudio/sharpdbg) har separata historiker.

Dekompilatorn är ILSpys motor, ett verk av ILSpy-teamet, som började som en del av SharpDevelop-teamet.

Vissa delar kom från MonoDevelop, projektet som en gång hade utgått från SharpDevelop. README-filen nämner MonoDevelop och Visual Studio for Mac bland de projekt som OpenDevelop bygger på ([README][readme]), och [meddelandena om tredje part][notices] anger varje paket med dess licens. Visual Studios redigerar-API, som Xamarin också hade fört till Visual Studio for Mac (*.NET 传奇*, volym 1, kapitel 16), är byggt från Microsofts MIT-licensierade källkod; en [teknisk anteckning][editor-gap] listar vad som fortfarande saknas. Dockningsfönstren använder [AvalonDock][avalondock], skapat av Adolfo Marinucci, i en förgrening som underhålls separat.

## En bredare öppen plattform {#a-broader-open-platform}

Att behålla WPF-arbetsmiljön var bara början. OpenAvalon publicerar nu ett `OpenAvalon.Sdk` och matchande förhandspaket, och lägger till en valbar XAML-källgenerator. Bland exemplen finns ett Native AOT-program för macOS ARM64. Projektet redovisar både resultaten och funktionerna utanför den AOT-delmängden ([README för OpenAvalon][openavalon]).

OpenDevelop återanvänder arbete från MonoDevelop, till exempel T4-komponenter, och bygger på öppna Microsoft-projekt: Roslyn, Visual Studios redigerar-API och [.NET-projektsystemet med CPS-shimmar](https://github.com/lextudio/cps-shims). Det kopplar in felsökare via Debug Adapter Protocol. Den valfria [HTML-språkservern](../manual/html-intellisense.md) kommer från VS Code-familjen och installeras separat. Detta är skilda projekt med egna författare, versioner och licenser, inte ett påstående om att hela Visual Studio är öppen källkod. Tillsammans med SharpDevelops arbetsmiljö gav de projektet en mycket bredare grund än en portering av enbart den gamla utvecklingsmiljön ([meddelanden om tredje part][notices]; [arbetet med redigerar-API:et][editor-gap]).

Arbetet har nått bortom skrivbordet. Enligt dokumentationen i december 2026 har OpenDevelop en [förhandsversion för Chromium-webbläsare](../features/mobile-and-web.md), medan byggen av utvecklingsmiljön för iPad och Android-surfplattor är under utveckling. Det är något annat än att använda utvecklingsmiljön för datorer till att bygga och felsöka appar *för* iOS och Android ([mobilutveckling](../features/mobile.md)). Utvecklingen har också gett Hot Reload för C# och XAML och [blandad hanterad/inbyggd felsökning](../manual/debugging.md#native-code); den senare är dokumenterad för Windows x64 och stänger av Hot Reload i det läget. Hot Reload beror på målet och konfigurationen; förhandsversionen för webbläsaren stöder det inte. Vägarna för surfplatta och webbläsare har egna begränsningar för utgivning och testning, som anges på de länkade sidorna.

Lex Li leder också utvecklingen av OpenAvalon, underhåller LibreWPF-förgreningen och samordnar utgåvorna vid sidan av OpenDevelop. Det gör det möjligt att ändra utvecklingsmiljön och dess UI-grund tillsammans. För Lex Li är detta ett val för öppenhet: utvecklare ska kunna granska, anpassa och underhålla de lager som deras verktyg vilar på. Enligt Lex Li ger det OpenDevelops ekosystem mer frihet och flexibilitet än att förlita sig på Avalonias kommersiella ekosystem. Avalonia självt är MIT-licensierat, medan dess ekosystem innehåller kommersiella verktyg; enskilda produkter har egna licenser. OpenDevelops svar är att föra samman en öppen utvecklingsmiljö, felsökare och UI-grund och samtidigt ta ansvar för det fortsatta underhållet.

Kombinationen fyller en lucka som länge funnits i .NET-ekosystemet. Det fanns komponenter med öppen källkod före OpenDevelop: Samsungs [netcoredbg](https://github.com/Samsung/netcoredbg) var en .NET-felsökare, och projekt som MonoDevelop och dotdevelop förde utvecklingsmiljölinjen vidare. Men att bygga och underhålla en komplett, modern, plattformsoberoende .NET-utvecklingsmiljö med en granskningsbar felsökare och UI-grund förblev svårt, och Microsofts felsökare är, som sagts ovan, endast till för angivna produkter. SharpDbg och OpenDevelop bygger på det tidigare arbetet och hjälper tillsammans till att fylla luckan: det ena tillhandahåller en felsökare som kan utvecklas självständigt, det andra för in den i en utvecklingsmiljö tillsammans med redigeraren, projektsystemet och designerna.

Netcoredbgs tempo blev också ett bekymmer. Enligt Lex Lis bedömning hade utvecklingen av den saktat ned; när historikerna för standardgrenarna kontrollerades i slutet av 2026 var den senaste listade commiten i netcoredbg daterad den 19 juni, medan SharpDbgs var daterad den 15 december ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Datumen beskriver publika commits vid den tidpunkten, inte orsakerna till skillnaden och är inte heller ett besked om att något av projekten har upphört. LeXtudios SharpDbg-förgrening fortsatte separat för att stödja OpenDevelop.

Den öppenheten svarar mot ett praktiskt behov. Ett team som är beroende av en utvecklingsmiljö behöver mer än ett sätt att köra den: när en plattform ändras eller ett fel blockerar arbetet behöver det en väg att förstå problemet och hålla verktyget användbart. Med OpenDevelop och dess öppna grunder kan utvecklare granska koden, föreslå en rättning eller underhålla egna ändringar enligt tillämpliga licenser. Arbetet kräver fortfarande människor och testning, och en underhållare uppströms är inte skyldig att ta emot varje bidrag. Men möjligheten att agera är en del av verktygets värde, inte en extrafunktion.

Visual Studio, Rider och C# Dev Kit har egna produktvillkor; C# Dev Kit är skilt från VS Codes källkod med öppen licens och Microsofts C#-tillägg ([vanliga frågor om C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop finns eftersom en .NET-utvecklingsmiljö som kan underhållas öppet, stödd av en öppen felsökare och UI-grund, fortfarande behövs för utveckling för skrivbord, mobil och webbläsare.

## Utgåvor {#releases}

| Version | Datum | Viktigaste ändringarna |
|---|---|---|
| 5.2 | 13 augusti 2026 | macOS och Linux, Roslyn, den nya testplattformen, integration av ILSpy |
| 5.3 | 21 augusti 2026 | HTML, CSS, JavaScript och TypeScript; designers i egna processer; Visual Studios redigerar-API |
| 5.4 | 28 augusti 2026 | Ett SDK för tillägg; designers för MewUI och GTK 4 |
| 5.5 | 2 september 2026 | Experimentella byggen för Windows |
| 5.6 | 17 oktober 2026 | Förbättringar av designerna, en bättre XAML-tolk för WPF |
| 5.7 | 30 oktober 2026 | En inbyggd terminal; Linux-paket för x64 och ARM64 |
| 5.8 | 12 november 2026 | Startprofiler, felsökning av Android- och iOS-appar, Enhetshanteraren, ett nytt NuGet-fönster |
| 5.9 | 15 november 2026 | Körs på .NET 11; senare uppdateringar lade till Razor, `.editorconfig` och OpenMono-teckensnitten |
| 6.0 | December 2026 | Ett nytt [tilläggs-API](../extensibility/README.md); tilläggs-API:et ärvt från SharpDevelop markeras som föråldrat |

[Sidan med utgåvor](https://github.com/lextudio/OpenDevelop/releases) har information om varje utgåva.

6.0 ändrade hur OpenDevelop använder ILSpy: en sammansättning öppnas som ett skrivskyddat projekt i panelen **Projekt**, och du kan ange brytpunkter i den dekompilerade koden ([versionsinformationen][rc10] för en releasekandidat). Den informationen listar också begränsningarna. Det kräver .NET 11-körmiljön, och ett .NET 10-projekt kräver att ett .NET 10 SDK har valts i inställningarna. På Linux ”there can be many issues” (kan det finnas många problem). Ett projekt som sparats från en dekompilerad .NET Standard-sammansättning kan behöva ändras för hand innan det går att bygga. Panelen **Projekt** listar sammansättningens namnrymder, typer och medlemmar ([Läs en sammansättning utan dess källkod](../manual/assemblies.md)). Enligt README-filen är OpenDevelop ”is not yet a complete replacement for Visual Studio or Rider”, alltså ännu ingen fullständig ersättning för Visual Studio eller Rider ([README][readme]).

## Människor och verktyg {#people-and-tools}

Lex Li startade OpenDevelop vid LeXtudio, men det mesta av det som programmet vilar på är andras arbete: SharpDevelop-teamet, utvecklarna av MonoDevelop och Visual Studio for Mac, ILSpy-teamet, Wiesław Šoltés för LibreWPF, LibreWinForms och ProGPU, Matt Parker för SharpDbg och Roslyn-teamet. Varje projekt behåller sin egen licens och sina egna underhållare.

I arbetet används AI-kodverktyg. Utvecklingen stöds av Anthropic genom programmet Claude for Open Source ([README][readme]), och vissa commits anger Claude som medförfattare, till exempel en rättning i ProGPU som gjorde att AvalonDocks roterade flikar för automatiskt dolda fönster svarade på klick ([commit][pg-claude]). En sådan rad visar att ett verktyg har hjälpt till; den visar inte vem som skrev varje rad. Verktygen gör det snabbare att läsa obekant kod och prova ändringar; människor bestämmer riktningen och granskar och testar resultatet.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
