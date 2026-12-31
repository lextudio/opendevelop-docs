# OpenDevelop, siden 2026

## Nystarten {#the-restart}

LeXtudio forket SharpDevelop 3. juli 2026. Den første innsjekkingen, av Lex Li samme dag, flyttet de første prosjektene til .NET 11 og begynte å fjerne Windows Forms. Forken beholder hele git-historikken, så arbeidet til SharpDevelop-teamet er fortsatt synlig i den.

Versjonsnumrene fortsetter også: Den første utgivelsen av OpenDevelop var 5.2, etter SharpDevelop 5.1.

OpenDevelop viderefører SharpDevelop, ikke MonoDevelop. MonoDevelop-linjen går videre for seg i dotdevelop; se [MonoDevelop, en egen linje](sharpdevelop.md#monodevelop-a-separate-line).

Vanskene med å holde den linjen i live begynte før nystarten i 2026. Microsoft avsluttet utviklingen av sitt offentlige MonoDevelop-repositorium i januar 2020, og fellesskapet førte det videre som dotdevelop. Microsoft kunngjorde senere, i 2023, at Visual Studio for Mac skulle legges ned; støtten opphørte i 2024 ([Microsofts kunngjøring](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Dette var separate hendelser, men de etterlot utviklere som var avhengige av denne verktøyfamilien, med en stadig smalere vei videre. Lex Li arbeidet med dotdevelop før hen vendte tilbake til SharpDevelop-kodebasen. [GTK-moderniseringen][gtk3] der ble aldri ferdig, og Mono-avhengigheten gjorde det også vanskeligere å oppdatere MSBuild. Feilsøkeren var en annen begrensning: Microsoft begrenset vsdbg-lisensen til bestemte produkter, så i 2019 koblet hen Samsungs netcoredbg med åpen kildekode til MonoDevelop ([egen beretning](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [forklaring av lisensen](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop og Project Roma {#unodevelop-and-project-roma}

To tidligere eksperimenter fra LeXtudio brukte [Uno Platform](https://platform.uno) i stedet for WPF. Da de startet, fantes det ingen WPF med åpen kildekode for macOS og Linux:

- [Project Roma][roma] var en assemblyutforsker og dekompilator bygget på ILSpy og Uno Platform, for Windows og macOS. Det ble arkivert 13. august 2026 og er merket som erstattet av OpenDevelop. Ikonet er nå ikonet til [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] var en overføring av SharpDevelop til Uno Platform, påbegynt i juli 2026. Det brukte også MIT-lisensiert kode fra MonoDevelop (T4 og NuGet-utvidelsene) og fra XAML Studio. Det ble arkivert 30. august 2026.

Wiesław Šoltés kunngjorde LibreWPF 4. juli 2026 ([kunngjøringen][librewpf-announce]). Med det kunne WPF-brukergrensesnittet i SharpDevelop bli værende, så OpenDevelop flyttet SharpDevelop til LibreWPF, og i noen uker gikk de to prosjektene side om side. [Synkroniseringsloggen][unosync] til UnoDevelop har regelen «Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop». Slik kom tjenestene som finner og kjører enhetstester med Microsoft.Testing.Platform, inn i OpenDevelop, og andre tjenester uten brukergrensesnitt ble delt på samme måte. Det arbeidet ble værende i OpenDevelop da UnoDevelop tok slutt.

## Veien til flere plattformer {#becoming-cross-platform}

SharpDevelop var et Windows-program, fordi WPF bare kjører der. OpenDevelop kjører på macOS og Linux med [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) og [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), som bringer WPF og Windows Forms til disse systemene; se [UI-rammeverket](../ui-framework/README.md).

LibreWPF og LibreWinForms er prosjekter av Wiesław Šoltés. LibreWPF beholder den administrerte delen av WPF, for eksempel layout, kontroller, databinding og XAML, og erstatter gjengivelsen som bare finnes på Windows, med [ProGPU][progpu], som tegner med WebGPU ([README for LibreWPF][librewpf-arch]). De første versjonene hadde mange feil som en IDE støter på med en gang. I juli 2026 rapporterte Lex Li blant annet undermenyer som ikke åpnet seg på macOS ([#1][lw1]), manglende ikoner ([#12][lw12]), forankring av vinduer ([#26][lw26]) og vindusfokus ([#43][lw43]). LeXtudio rettet slike feil i sin egen gren og tilbød rettelser oppstrøms; Wiesław Šoltés tok for eksempel inn en rettelse av linjeskalering i ProGPU 12. august 2026 ([#86][pg86]) og reserveskrift for kinesisk, japansk og koreansk på macOS i LibreWPF 11. oktober 2026 ([#262][lw262]). I august 2026 startet Lex Li [OpenAvalon][openavalon] hos LeXtudio. Det samordner kildekoden til LibreWPF, LibreWinForms og ProGPU og publiserer et OpenAvalon-pakkesett med samstemte versjoner, som OpenDevelop bruker. Endringene i OpenAvalon-grenen er ikke en del av LibreWPF oppstrøms.

Andre deler ble byttet ut med verktøyene .NET-verdenen bruker i dag:

- Roslyn i stedet for NRefactory, for å forstå C# og Visual Basic;
- Microsoft.Testing.Platform i stedet for de gamle testkjørerne;
- SharpDbg, gjennom Debug Adapter Protocol, i stedet for den gamle feilsøkeren;
- designere som kjører i egne prosesser, slik at en feil i én av dem ikke stopper IDE-en.

MonoDevelop hadde også gått fra NRefactory til Roslyn etter at Microsoft gjorde Roslyn til åpen kildekode (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, kapittel 16; på kinesisk).

[SharpDbg][sharpdbg] er en .NET-feilsøker med åpen kildekode for Windows, macOS og Linux av Matt Parker, skrevet utelukkende i C#. Den ble påbegynt i desember 2025 for Parkers egen IDE, SharpIDE, og viser variabler med `DebuggerDisplay` og `DebuggerTypeProxy`. OpenDevelop bruker LeXtudios [fork](https://github.com/lextudio/sharpdbg) med egne endringer. Den første endringen fra LeXtudio, som starter programmet som skal feilsøkes, ble flettet inn i SharpDbg 25. januar 2026 ([#6][sd6]); Matt Parker implementerte flere senere endringer i hovedgrenen på egen hånd ([et eksempel][sd65]).

SharpIDE og den opprinnelige SharpDbg er fortsatt separate prosjekter. LeXtudios SharpDbg-fork la til funksjoner for OpenDevelop, blant annet mobil feilsøking og blandet administrert/intern feilsøking. Vedlikeholderne velger sine egne prioriteringer; [oppstrømsrepositoriet](https://github.com/MattParkerDev/sharpdbg) og [forken](https://github.com/lextudio/sharpdbg) har adskilte historikker.

Dekompilatoren er motoren i ILSpy, et verk av ILSpy-teamet, som startet som en del av SharpDevelop-teamet.

Noen deler kom fra MonoDevelop, prosjektet som en gang hadde startet fra SharpDevelop. README-filen nevner MonoDevelop og Visual Studio for Mac blant prosjektene OpenDevelop bygger på ([README][readme]), og [merknadene om tredjeparter][notices] navngir hver pakke med lisensen. API-et til Visual Studios redigeringsprogram, som Xamarin også hadde brakt til Visual Studio for Mac (*.NET 传奇*, bind 1, kapittel 16), bygges fra Microsofts MIT-lisensierte kildekode; et [teknisk notat][editor-gap] lister opp hva som fortsatt mangler. Forankringsvinduene bruker [AvalonDock][avalondock], som Adolfo Marinucci skapte, i en fork som vedlikeholdes separat.

## En bredere, åpen plattform {#a-broader-open-platform}

Å beholde WPF-arbeidsbenken var bare begynnelsen. OpenAvalon publiserer nå en `OpenAvalon.Sdk` og tilsvarende forhåndsversjonspakker, og tilfører en valgfri XAML-kildegenerator. Eksemplene omfatter et Native AOT-program for macOS ARM64. Prosjektet dokumenterer både resultatene og funksjonene utenfor dette AOT-utvalget ([README for OpenAvalon][openavalon]).

OpenDevelop gjenbruker arbeid fra MonoDevelop, for eksempel T4-komponentene, og bygger på åpne Microsoft-prosjekter: Roslyn, API-et til Visual Studios redigeringsprogram og [.NET-prosjektsystemet med CPS-mellomlag](https://github.com/lextudio/cps-shims). Det kobler til feilsøkere med Debug Adapter Protocol. Den valgfrie [HTML-språkserveren](../manual/html-intellisense.md) kommer fra VS Code-familien og installeres separat. Dette er ulike prosjekter med egne forfattere, versjoner og lisenser, ikke en påstand om at hele Visual Studio har åpen kildekode. Sammen med SharpDevelop-arbeidsbenken ga de prosjektet et mye bredere grunnlag enn en ren overføring av den gamle IDE-en ([merknadene om tredjeparter][notices]; [arbeidet med redigerings-API-et][editor-gap]).

Arbeidet har gått forbi skrivebordet. Slik det var dokumentert i desember 2026, har OpenDevelop en [forhåndsversjon for Chromium-nettlesere](../features/mobile-and-web.md), mens bygg av IDE-en for iPad og Android-nettbrett er under utvikling. Det er noe annet enn å bruke skrivebords-IDE-en til å bygge og feilsøke apper *for* iOS og Android ([mobilutvikling](../features/mobile.md)). Utviklingen har også gitt C#- og XAML Hot Reload og [blandet administrert/intern feilsøking](../manual/debugging.md#native-code); sistnevnte er dokumentert for Windows x64 og deaktiverer Hot Reload i den modusen. Hot Reload avhenger av målet og konfigurasjonen; forhåndsversjonen i nettleseren støtter det ikke. Løpene for nettbrett og nettleser har sine egne begrensninger for utgivelse og testing, som er beskrevet på de lenkede sidene.

Lex Li leder også videreutviklingen av OpenAvalon, vedlikeholder LibreWPF-forken og samordner utgivelsene med OpenDevelop. Det gjør det mulig å endre IDE-en og UI-grunnlaget den står på, samtidig. For Lex Li er dette et valg om åpenhet: Utviklere skal kunne undersøke, tilpasse og vedlikeholde lagene verktøyene deres bygger på. Etter Lex Lis syn gir det OpenDevelop-økosystemet mer frihet og fleksibilitet enn å være avhengig av det kommersielle økosystemet til Avalonia. Selve Avalonia er MIT-lisensiert, mens økosystemet omfatter kommersielle verktøy; de enkelte produktene har sine egne lisenser. OpenDevelops svar er å samle en åpen IDE, en feilsøker og et UI-grunnlag, og ta ansvaret for det videre vedlikeholdet.

Kombinasjonen svarer på et gammelt hull i .NET-økosystemet. Det fantes komponenter med åpen kildekode før OpenDevelop: Samsungs [netcoredbg](https://github.com/Samsung/netcoredbg) ga en .NET-feilsøker, og prosjekter som MonoDevelop og dotdevelop førte IDE-linjen videre. Men å bygge og vedlikeholde en komplett, moderne .NET-IDE på flere plattformer, med en feilsøker og et UI-grunnlag som kan undersøkes, forble vanskelig, og Microsofts feilsøker er, som nevnt ovenfor, bare for bestemte produkter. SharpDbg og OpenDevelop bygger på dette tidligere arbeidet og bidrar til å fylle hullet sammen: Det ene leverer en feilsøker som kan utvikle seg uavhengig, det andre bringer den inn i en IDE sammen med redigeringsprogrammet, prosjektsystemet og designerne.

Tempoet i netcoredbg ble også en bekymring. Etter Lex Lis vurdering hadde utviklingen av det blitt tregere; da historikken i standardgrenene ble kontrollert sent i 2026, var den siste oppførte netcoredbg-innsjekkingen datert 19. juni, mens SharpDbgs var datert 15. desember ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Datoene beskriver offentlige innsjekkinger på det tidspunktet, ikke årsakene til forskjellen eller en erklæring om at noen av prosjektene er avsluttet. LeXtudios SharpDbg-fork fortsatte separat for å støtte OpenDevelop.

Denne åpenheten svarer på et praktisk behov. Et team som er avhengig av en IDE, trenger mer enn en måte å kjøre den på: Når en plattform endrer seg eller en feil blokkerer arbeidet, trenger det en vei til å forstå problemet og holde verktøyet brukbart. Med OpenDevelop og det åpne grunnlaget kan utviklere undersøke koden, foreslå en rettelse eller vedlikeholde egne endringer under de gjeldende lisensene. Arbeidet krever fortsatt folk og testing, og en vedlikeholder oppstrøms er ikke forpliktet til å ta imot alle bidrag. Men muligheten til å handle er en del av verdien til verktøyet, ikke en tilleggsfunksjon.

Visual Studio, Rider og C# Dev Kit har sine egne produktvilkår; C# Dev Kit er atskilt fra den åpne kildekoden til VS Code og fra Microsofts C#-utvidelse ([vanlige spørsmål om C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop finnes fordi en .NET-IDE som kan vedlikeholdes i åpenhet, støttet av en åpen feilsøker og et åpent UI-grunnlag, fortsatt er et behov innen utvikling for skrivebord, mobil og nettleser.

## Utgivelser {#releases}

| Versjon | Dato | Viktigste endringer |
|---|---|---|
| 5.2 | 13. august 2026 | macOS og Linux, Roslyn, den nye testplattformen, ILSpy-integrasjon |
| 5.3 | 21. august 2026 | HTML, CSS, JavaScript og TypeScript; designere i egne prosesser; API-et til Visual Studios redigeringsprogram |
| 5.4 | 28. august 2026 | En SDK for tillegg; designere for MewUI og GTK 4 |
| 5.5 | 2. september 2026 | Eksperimentelle Windows-bygg |
| 5.6 | 17. oktober 2026 | Forbedringer i designerne, en bedre XAML-parser for WPF |
| 5.7 | 30. oktober 2026 | En integrert terminal; Linux-pakker for x64 og ARM64 |
| 5.8 | 12. november 2026 | Startprofiler, feilsøking av Android- og iOS-apper, Enhetsbehandling, et nytt NuGet-vindu |
| 5.9 | 15. november 2026 | Kjører på .NET 11; senere oppdateringer la til Razor, `.editorconfig` og OpenMono-skriftene |
| 6.0 | Desember 2026 | Et nytt [utvidelses-API](../extensibility/README.md); tilleggs-API-et arvet fra SharpDevelop er avviklet |

[Utgivelsessiden](https://github.com/lextudio/OpenDevelop/releases) har merknadene for hver utgivelse.

6.0 endret hvordan OpenDevelop bruker ILSpy: En assembly åpnes som et skrivebeskyttet prosjekt i panelet **Prosjekter**, og du kan sette stoppunkter i den dekompilerte koden ([utgivelsesmerknader][rc10] for en utgivelseskandidat). Disse merknadene lister også opp begrensningene. Den krever .NET 11-kjøretiden, og et .NET 10-prosjekt trenger en .NET 10 SDK valgt i alternativene. På Linux kan det ifølge merknadene være mange problemer. Et prosjekt lagret fra en dekompilert .NET Standard-assembly kan trenge endringer for hånd før det bygges. Panelet **Prosjekter** lister opp navneområdene, typene og medlemmene i assemblyen ([Lese en assembly uten kildekoden](../manual/assemblies.md)). README-filen sier at OpenDevelop ennå ikke er en fullstendig erstatning for Visual Studio eller Rider ([README][readme]).

## Folk og verktøy {#people-and-tools}

Lex Li startet OpenDevelop hos LeXtudio, men det meste det kjører på, er andres arbeid: SharpDevelop-teamet, utviklerne av MonoDevelop og Visual Studio for Mac, ILSpy-teamet, Wiesław Šoltés for LibreWPF, LibreWinForms og ProGPU, Matt Parker for SharpDbg, og Roslyn-teamet. Hvert prosjekt beholder sin egen lisens og sine egne vedlikeholdere.

Arbeidet bruker KI-verktøy for koding. Utviklingen støttes av Anthropic gjennom programmet Claude for Open Source ([README][readme]), og noen innsjekkinger oppgir Claude som medforfatter, for eksempel en rettelse i ProGPU som fikk de roterte, automatisk skjulte fanene i AvalonDock til å reagere på klikk ([innsjekkingen][pg-claude]). En slik linje viser at et verktøy har hjulpet til; den viser ikke hvem som skrev hver linje. Verktøyene gjør det raskere å lese ukjent kode og prøve endringer; mennesker bestemmer retningen og gjennomgår og tester resultatet.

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
