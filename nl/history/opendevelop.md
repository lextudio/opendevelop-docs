# OpenDevelop, sinds 2026

## De herstart {#the-restart}

LeXtudio forkte SharpDevelop op 3 juli 2026. De eerste commit, van Lex Li op dezelfde dag, verplaatste de eerste projecten naar .NET 11 en begon Windows Forms te verwijderen. De fork behoudt de hele git-geschiedenis, zodat het werk van het SharpDevelop-team daarin nog zichtbaar is.

Ook de versienummers lopen door: de eerste release van OpenDevelop was 5.2, na SharpDevelop 5.1.

OpenDevelop zet SharpDevelop voort, niet MonoDevelop. De lijn van MonoDevelop gaat afzonderlijk verder in dotdevelop; zie [MonoDevelop, een aparte lijn](sharpdevelop.md#monodevelop-a-separate-line).

De moeilijkheden om die lijn in leven te houden begonnen vóór de herstart van 2026. Microsoft beëindigde in januari 2020 de ontwikkeling van zijn openbare MonoDevelop-opslagplaats, en de gemeenschap zette deze voort als dotdevelop. Later kondigde Microsoft in 2023 aan Visual Studio voor Mac te stoppen; de ondersteuning eindigde in 2024 ([aankondiging van Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Dat waren afzonderlijke gebeurtenissen, maar ze lieten ontwikkelaars die op die familie van hulpmiddelen vertrouwden achter met een steeds smallere weg vooruit. Lex Li werkte aan dotdevelop voordat die terugkeerde naar de codebase van SharpDevelop. De [GTK-modernisering][gtk3] ervan bleef onvoltooid, en de afhankelijkheid van Mono maakte het ook moeilijker om MSBuild bij te werken. De debugger was een andere beperking: Microsoft beperkte de licentie van vsdbg tot bepaalde producten, dus verbond Lex Li in 2019 de open-source netcoredbg van Samsung met MonoDevelop ([eigen verslag](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [uitleg over de licentie](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop en Project Roma {#unodevelop-and-project-roma}

Twee eerdere experimenten van LeXtudio gebruikten [Uno Platform](https://platform.uno) in plaats van WPF. Toen ze begonnen, was er geen open-source WPF voor macOS en Linux:

- [Project Roma][roma] was een assemblybrowser en decompiler op basis van ILSpy en Uno Platform, voor Windows en macOS. Het werd op 13 augustus 2026 gearchiveerd en is gemarkeerd als opgevolgd door OpenDevelop. Het pictogram ervan is nu het pictogram van [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] was een overzetting van SharpDevelop naar Uno Platform, gestart in juli 2026. Het gebruikte ook code onder de MIT-licentie van MonoDevelop (T4 en de NuGet-extensies) en van XAML Studio. Het werd op 30 augustus 2026 gearchiveerd.

Wiesław Šoltés kondigde op 4 juli 2026 LibreWPF aan ([aankondiging][librewpf-announce]). Daarmee kon de WPF-gebruikersinterface van SharpDevelop blijven, dus zette OpenDevelop SharpDevelop over naar LibreWPF, en enkele weken liepen de twee projecten naast elkaar. Het [synchronisatielogboek][unosync] van UnoDevelop heeft de regel "Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop". Zo kwamen de services die unittests met Microsoft.Testing.Platform zoeken en uitvoeren in OpenDevelop terecht, en andere services zonder gebruikersinterface werden op dezelfde manier gedeeld. Dat werk bleef in OpenDevelop toen UnoDevelop stopte.

## Platformonafhankelijk worden {#becoming-cross-platform}

SharpDevelop was een Windows-programma, omdat WPF alleen daar draait. OpenDevelop draait op macOS en Linux met [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) en [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), die WPF en Windows Forms naar die systemen brengen; zie [UI-framework](../ui-framework/README.md).

LibreWPF en LibreWinForms zijn projecten van Wiesław Šoltés. LibreWPF behoudt het beheerde deel van WPF, zoals indeling, besturingselementen, binding en XAML, en vervangt de rendering die alleen op Windows werkt door [ProGPU][progpu], dat tekent met WebGPU ([README van LibreWPF][librewpf-arch]). De eerste versies hadden veel fouten waar een IDE meteen tegenaan loopt. In juli 2026 meldde Lex Li onder andere submenu’s die niet openden op macOS ([#1][lw1]), ontbrekende pictogrammen ([#12][lw12]), problemen met vastgezette vensters ([#26][lw26]) en vensterfocus ([#43][lw43]). LeXtudio herstelde zulke fouten in een eigen branch en bood de oplossingen upstream aan; Wiesław Šoltés voegde bijvoorbeeld op 12 augustus 2026 een oplossing voor lijnschaling in ProGPU samen ([#86][pg86]) en op 11 oktober 2026 een lettertype-terugval voor Chinees, Japans en Koreaans op macOS in LibreWPF ([#262][lw262]). In augustus 2026 startte Lex Li [OpenAvalon][openavalon] bij LeXtudio. Het coördineert de broncode van LibreWPF, LibreWinForms en ProGPU en publiceert een op versie afgestemde set OpenAvalon-pakketten die OpenDevelop gebruikt. Wijzigingen in de branch van OpenAvalon maken geen deel uit van het upstream-LibreWPF.

Andere onderdelen zijn vervangen door de hulpmiddelen die de .NET-wereld nu gebruikt:

- Roslyn in plaats van NRefactory, om C# en Visual Basic te begrijpen;
- Microsoft.Testing.Platform in plaats van de oude testrunners;
- SharpDbg, via het Debug Adapter Protocol, in plaats van de oude debugger;
- designers die in hun eigen processen draaien, zodat een fout in de ene de IDE niet stopt.

MonoDevelop was ook overgestapt van NRefactory naar Roslyn nadat Microsoft Roslyn open source had gemaakt (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, hoofdstuk 16; in het Chinees).

[SharpDbg][sharpdbg] is een open-source .NET-debugger voor Windows, macOS en Linux van Matt Parker, volledig geschreven in C#. Hij is in december 2025 begonnen voor Parkers eigen IDE, SharpIDE, en toont variabelen met `DebuggerDisplay` en `DebuggerTypeProxy`. OpenDevelop gebruikt de [fork](https://github.com/lextudio/sharpdbg) van LeXtudio met eigen wijzigingen. De eerste wijziging van LeXtudio, die het te debuggen programma start, werd op 25 januari 2026 in SharpDbg samengevoegd ([#6][sd6]); Matt Parker implementeerde zelf een aantal latere wijzigingen op de hoofdbranch ([een voorbeeld][sd65]).

SharpIDE en de oorspronkelijke SharpDbg blijven afzonderlijke projecten. De SharpDbg-fork van LeXtudio voegde functies voor OpenDevelop toe, waaronder mobiele foutopsporing en gemengde beheerde/systeemeigen foutopsporing. Hun beheerders kiezen hun eigen prioriteiten; de [upstream-opslagplaats](https://github.com/MattParkerDev/sharpdbg) en de [fork](https://github.com/lextudio/sharpdbg) houden afzonderlijke geschiedenissen bij.

De decompiler is de engine van ILSpy, het werk van het ILSpy-team, dat begon als onderdeel van het SharpDevelop-team.

Sommige onderdelen kwamen van MonoDevelop, het project dat ooit uit SharpDevelop was begonnen. De README noemt MonoDevelop en Visual Studio voor Mac onder de projecten waarop OpenDevelop voortbouwt ([README][readme]), en de [kennisgevingen van derden][notices] noemen elk pakket met zijn licentie. De editor-API van Visual Studio, die Xamarin ook naar Visual Studio voor Mac had gebracht (*.NET 传奇*, deel 1, hoofdstuk 16), wordt gebouwd uit de broncode van Microsoft onder de MIT-licentie; een [technische notitie][editor-gap] noemt wat nog ontbreekt. De vastzetbare vensters gebruiken [AvalonDock][avalondock], gemaakt door Adolfo Marinucci, in een fork die afzonderlijk wordt onderhouden.

## Een breder open platform {#a-broader-open-platform}

De WPF-werkbank behouden was slechts het begin. OpenAvalon publiceert nu een `OpenAvalon.Sdk` en bijbehorende previewpakketten, en voegt een optionele XAML-brongenerator toe. Tot de voorbeelden behoort een Native AOT-toepassing voor macOS ARM64. Het project legt zowel de resultaten als de functies buiten die AOT-deelverzameling vast ([README van OpenAvalon][openavalon]).

OpenDevelop hergebruikt werk van MonoDevelop, zoals T4-onderdelen, en bouwt voort op open projecten van Microsoft: Roslyn, de editor-API van Visual Studio en het [.NET-projectsysteem met CPS-shims](https://github.com/lextudio/cps-shims). Het koppelt debuggers via het Debug Adapter Protocol. De optionele [HTML-taalserver](../manual/html-intellisense.md) komt uit de VS Code-familie en wordt afzonderlijk geïnstalleerd. Dit zijn afzonderlijke projecten met eigen auteurs, versies en licenties, en geen bewering dat heel Visual Studio open source is. Samen met de werkbank van SharpDevelop gaven ze het project een veel bredere basis dan alleen een overzetting van de oude IDE ([kennisgevingen van derden][notices]; [werk aan de editor-API][editor-gap]).

Het werk gaat inmiddels verder dan de desktop. Zoals vastgelegd in december 2026 heeft OpenDevelop een [preview voor de Chromium-browser](../features/mobile-and-web.md), terwijl builds van de IDE voor iPad en Android-tablets in ontwikkeling zijn. Dat staat los van het gebruik van de desktop-IDE om apps *voor* iOS en Android te bouwen en te debuggen ([mobiele ontwikkeling](../features/mobile.md)). De ontwikkeling heeft ook C#- en XAML-Hot Reload en [gemengde beheerde/systeemeigen foutopsporing](../manual/debugging.md#native-code) gebracht; dat laatste is gedocumenteerd voor Windows x64 en schakelt Hot Reload in die modus uit. Hot Reload hangt af van het doel en de configuratie; de browserpreview ondersteunt het niet. De paden voor tablet en browser hebben hun eigen release- en testbeperkingen, vastgelegd op de gekoppelde pagina’s.

Lex Li leidt ook de ontwikkeling van OpenAvalon, onderhoudt de fork van LibreWPF en coördineert releases samen met OpenDevelop. Daardoor kunnen de IDE en de UI-basis samen worden gewijzigd. Voor Lex Li is dit een keuze voor openheid: ontwikkelaars moeten de lagen waarvan hun hulpmiddelen afhangen kunnen inzien, aanpassen en onderhouden. Volgens Lex Li geeft dat het ecosysteem van OpenDevelop meer vrijheid en flexibiliteit dan vertrouwen op het commerciële ecosysteem van Avalonia. Avalonia zelf valt onder de MIT-licentie, terwijl het ecosysteem commerciële hulpmiddelen omvat; afzonderlijke producten hebben hun eigen licenties. Het antwoord van OpenDevelop is een open IDE, debugger en UI-basis samen te brengen en daarbij de verantwoordelijkheid voor het verdere onderhoud te nemen.

De combinatie vult een al lang bestaande leemte in het .NET-ecosysteem. Er bestonden al open-sourceonderdelen vóór OpenDevelop: [netcoredbg](https://github.com/Samsung/netcoredbg) van Samsung bood een .NET-debugger, en projecten als MonoDevelop en dotdevelop zetten de IDE-lijn voort. Maar een volledige, moderne, platformonafhankelijke .NET-IDE met een inzichtelijke debugger en UI-basis bouwen en onderhouden bleef moeilijk, en de debugger van Microsoft is, zoals hierboven gezegd, alleen voor bepaalde producten. SharpDbg en OpenDevelop bouwen voort op dat eerdere werk en helpen samen de leemte te vullen: de een levert een debugger die zich onafhankelijk kan ontwikkelen, de ander brengt hem in een IDE naast de editor, het projectsysteem en de designers.

Ook het tempo van netcoredbg werd een zorg. Volgens Lex Li was de ontwikkeling vertraagd; toen de geschiedenis van de standaardbranches eind 2026 werd gecontroleerd, was de nieuwste vermelde commit van netcoredbg gedateerd op 19 juni, terwijl die van SharpDbg van 15 december was ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Die data beschrijven openbare commits op dat moment, niet de redenen voor het verschil en ook geen verklaring dat een van beide projecten is beëindigd. De SharpDbg-fork van LeXtudio ging afzonderlijk verder om OpenDevelop te ondersteunen.

Die openheid komt tegemoet aan een praktische behoefte. Een team dat van een IDE afhankelijk is, heeft meer nodig dan een manier om deze uit te voeren: wanneer een platform verandert of een defect het werk blokkeert, heeft het een weg nodig om het probleem te begrijpen en het hulpmiddel bruikbaar te houden. Met OpenDevelop en de open basis ervan kunnen ontwikkelaars de code inzien, een oplossing voorstellen of hun eigen wijzigingen onderhouden onder de geldende licenties. Het werk heeft nog steeds mensen en tests nodig, en een upstream-beheerder is niet verplicht elke bijdrage te accepteren. Maar het vermogen om te handelen is een deel van de waarde van het hulpmiddel, geen extra functie.

Visual Studio, Rider en C# Dev Kit hebben hun eigen productvoorwaarden; C# Dev Kit staat los van de open-source broncode van VS Code en de C#-extensie van Microsoft ([veelgestelde vragen over C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop bestaat omdat een openlijk te onderhouden .NET-IDE, ondersteund door een open debugger en UI-basis, een behoefte blijft voor desktop-, mobiele en browserontwikkeling.

## Releases {#releases}

| Versie | Datum | Belangrijkste wijzigingen |
|---|---|---|
| 5.2 | 13 augustus 2026 | macOS en Linux, Roslyn, het nieuwe testplatform, integratie van ILSpy |
| 5.3 | 21 augustus 2026 | HTML, CSS, JavaScript en TypeScript; designers in eigen processen; de editor-API van Visual Studio |
| 5.4 | 28 augustus 2026 | Een SDK voor invoegtoepassingen; designers voor MewUI en GTK 4 |
| 5.5 | 2 september 2026 | Experimentele builds voor Windows |
| 5.6 | 17 oktober 2026 | Verbeteringen aan de designer, een betere XAML-parser voor WPF |
| 5.7 | 30 oktober 2026 | Een ingebouwde terminal; Linux-pakketten voor x64 en ARM64 |
| 5.8 | 12 november 2026 | Startprofielen, foutopsporing van Android- en iOS-apps, Apparaatbeheer, een nieuw NuGet-venster |
| 5.9 | 15 november 2026 | Draait op .NET 11; latere updates voegden Razor, `.editorconfig` en de OpenMono-lettertypen toe |
| 6.0 | December 2026 | Een nieuwe [extensie-API](../extensibility/README.md); de van SharpDevelop geërfde API voor invoegtoepassingen is verouderd |

De [releasepagina](https://github.com/lextudio/OpenDevelop/releases) bevat de opmerkingen bij elke release.

6.0 veranderde de manier waarop OpenDevelop ILSpy gebruikt: een assembly wordt geopend als alleen-lezen project in het venster **Projecten**, en u kunt onderbrekingspunten in de gedecompileerde code instellen ([releaseopmerkingen][rc10] van een release candidate). Deze opmerkingen noemen ook de beperkingen. Het heeft de .NET 11-runtime nodig, en een .NET 10-project heeft een in de opties gekozen .NET 10 SDK nodig. Op Linux "there can be many issues". Een project dat is opgeslagen uit een gedecompileerde .NET Standard-assembly, moet mogelijk met de hand worden aangepast voordat het wordt gebouwd. Het venster **Projecten** toont de naamruimten, typen en leden van de assembly ([Een assembly lezen zonder de broncode](../manual/assemblies.md)). De README zegt dat OpenDevelop "is not yet a complete replacement for Visual Studio or Rider" ([README][readme]).

## Mensen en hulpmiddelen {#people-and-tools}

Lex Li startte OpenDevelop bij LeXtudio, maar het meeste waarop het draait is het werk van anderen: het SharpDevelop-team, de ontwikkelaars van MonoDevelop en Visual Studio voor Mac, het ILSpy-team, Wiesław Šoltés voor LibreWPF, LibreWinForms en ProGPU, Matt Parker voor SharpDbg en het Roslyn-team. Elk project behoudt zijn eigen licentie en zijn eigen beheerders.

Het werk gebruikt AI-codeerhulpmiddelen. De ontwikkeling wordt ondersteund door Anthropic via het programma Claude for Open Source ([README][readme]), en sommige commits noemen Claude als medeauteur, zoals een oplossing in ProGPU waardoor de gedraaide tabbladen voor automatisch verbergen van AvalonDock op klikken reageerden ([commit][pg-claude]). Zo’n regel laat zien dat een hulpmiddel heeft geholpen; ze laat niet zien wie elke regel heeft geschreven. De hulpmiddelen maken het sneller om onbekende code te lezen en wijzigingen uit te proberen; mensen bepalen de richting en controleren en testen het resultaat.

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
