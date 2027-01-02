# Ekstra tillegg (forhåndsversjon)

Repositoriet [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publiserer tillegg som ikke leveres i OpenDevelop-pakken. Installer dem fra **Tilleggsadministrasjon** når du trenger dem.

> **Mindre stabile, mindre støtte.** Disse tilleggene er mindre stabile enn tilleggene som følger med OpenDevelop. De får også mindre støtte. Regn med manglende deler, uoversatte ledetekster og funksjoner som ikke virker på alle plattformer. Rapporter problemer i [sakene til OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Installere dem {#install-them}

OpenDevelop 6.0 klarerer `lextudio/opendevelop-addins` uten videre. Tilleggene derfra er oppført under **Tilgjengelige** i **Verktøy > Tilleggsadministrasjon**. De kommer fra GitHub-utgivelsene i det repositoriet som `.odaddin`-filer.

1. Åpne **Verktøy > Tilleggsadministrasjon**.
2. Velg et tillegg i **Tilgjengelige** og velg **Installer**. Ingen bekreftelsesdialog vises.
3. Start OpenDevelop på nytt. Tillegget lastes inn etter omstarten.

Administrasjonsvinduet tilbyr den nyeste utgivelsen i repositoriet. Hvis det fortsatt viser en eldre, eller ikke viser et nytt tillegg, velger du **Oppdater**: Listen kan komme fra et tidligere besøk.

Den gjeldende utgivelsen er `v6.0.2`, og den virker med OpenDevelop 6.0.0 og nyere. Den legger til ni tillegg: Python, PowerShell, Firefox-feilsøkeren, .NET MAUI-designeren, Aspire, Azure Functions, AWS Lambda, Google Cloud og Copilot CLI for Chat. De andre tilleggene er de samme som i `v6.0.1`. Utgivelsesmerknadene for [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) og [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) lister opp endringene og de kjente problemene.

Et tillegg som ikke støtter systemet ditt, installeres ikke. På macOS viser **C++ Binding** «Cpp Binding cannot be installed here: it supports only windows, and this is macos.» **File Type Registerer** installeres heller ikke på macOS.

De 29 tilleggene i `v6.0.2` er til sammen en nedlasting på rundt 330 MB. Uno- og WinUI-designeren utgjør 117 MB av det, .NET MAUI-designeren 87 MB og Stride Game Studio 70 MB.

## Tilleggene {#the-addins}

Jeg installerte 14 tillegg fra `v6.0.1` i OpenDevelop 6.0.1 på macOS (Apple silicon): alle unntatt Profiler, Code Coverage, Container Manager, File Type Registerer, Stride Game Studio og C++ Binding. Alle ble lastet inn. Der den siste kolonnen nevner `v6.0.1`, så jeg det der. Resten er fra tidligere testbygg og utgivelseskandidater, på macOS hvis det ikke nevnes et annet system. På Windows installerte utviklerne tre tillegg fra utgivelsen `v6.0.0-rc12` med Tilleggsadministrasjon, i en sen testversjon av 6.0.0: C++ Binding, Reporting og Workflow Designer. Alle tre ble lastet inn. Litt eldre bygg av de andre ble også lastet inn der. På Ubuntu installerte utviklerne Workflow Designer og Code Coverage med Tilleggsadministrasjon: Workflow Designer ble brukt, med dialogboksene over et flytende vindu, og Code Coverage ble bare lastet inn.

| Tillegg | Hva det gjør | Hvor du finner det | Hva som ble sett |
|---|---|---|---|
| [Python](python.md) | Fullføring, kjøring, feilsøking og tester for Python | Åpne en `.py`-fil | Farger og meldingen om ty |
| [PowerShell](powershell.md) | Fullføring, kjøring og feilsøking av skript | Åpne en `.ps1`-fil | Fullføring virker |
| [Firefox-feilsøker](web-projects.md#debug-in-firefox) | Feilsøker sider i Firefox | En `launch.json`-konfigurasjon av typen `firefox` | Tilbys for en mappe |
| [.NET MAUI-designer](maui-designer.md) | Designer MAUI-sider | Åpne en MAUI-`.xaml`-fil | Virker, med mangler |
| [Copilot CLI for Chat](chat.md#github-copilot) | Legger til GitHub Copilot i Chat | **Vis > Chat** | Er oppført som agent |
| HTTP Client | Sender forespørsler fra `.http`-filer | **Verktøy > HTTP Client** | Virker |
| Resource Editor | Redigerer `.resx`-filer | Åpne en `.resx`-fil | Virker |
| Regular Expressions Toolkit | Tester regulære uttrykk | **Verktøy > Regular Expressions Toolkit** | Virker |
| [Hex Editor](#hex-editor) | Viser binærfiler heksadesimalt | **Åpne med...** på en fil i **Prosjekter** | Virker |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Designer aktiviteter for Windows Workflow Foundation (CoreWF) | Åpne en arbeidsflytfil i `.xaml` | Virker |
| MewUI Designer | Designer vinduer for Aprillz.MewUI | Åpne en `.mxaml`-fil | Virker |
| [GTK Designer](#gtk-designer) | Designer vinduer for GTK 4 | Åpne en `.ui`-fil for GTK 4 | Virker på Windows; `v6.0.1` også på macOS |
| [Uno- og WinUI-designer](#uno-and-winui-designer) | Designer XAML for Uno Platform og WinUI | Åpne en `.xaml`-fil i et slikt prosjekt | Ny i `v6.0.1` |
| Class Diagram | Tegner typene i et prosjekt | **Class Diagram** i hurtigmenyen til prosjektet | Virker, med mangler |
| Profiler | Tar opp CPU- og allokeringsprofiler | **Analyse > Profiler** | Virker, med mangler |
| Code Coverage | Viser hvilken kode testene kjørte | **Analyse > Test > Kjør alle tester med kodedekning** | Virker, med mangler |
| Container Manager | Lister opp beholdere og avbilder | **Vis > Beholdere** | Delvis |
| [Google Cloud](google-cloud.md) | Viser `gcloud`, Cloud Run-tjenester og logger, og distribuerer til Cloud Run | **Verktøy > Google Cloud...** | Åpnes |
| [AWS Lambda](aws-lambda.md) | Viser `aws`, Lambda-funksjoner og logger, og distribuerer til Lambda | **Verktøy > AWS Lambda...** | Åpnes |
| [Azure Functions](azure-functions.md) | Oppretter og kjører Azure Functions-prosjekter lokalt | **Verktøy > Azure Functions...** | Åpnes |
| [Aspire](aspire.md) | Oppretter Aspire-apper, kjører AppHost og kobler til feilsøkeren | **Verktøy > Aspire...** | Virker, med mangler |
| Database Explorer | Blar i databasetilkoblinger | **Vis > Database Explorer** | Panelet åpnes |
| Code Quality | Viser avhengighetsmatriser for assemblyer | **Analyse > Analyser kodekvalitet** | Åpnes |
| Icon Editor | Redigerer `.ico`-filer | Åpne en `.ico`-fil | Virker på Windows; `v6.0.1` viser et ikon også på macOS |
| AddIn Scout | Blar i det innlastede AddIn-treet | **Verktøy > AddIn Scout** | Virker i `v6.0.1` |
| File Type Registerer | Registrerer filtypene til OpenDevelop | **Verktøy > Alternativer > Generelt > Filformattilknytninger** | Bare Windows |
| [Reporting](#report-designer) | Designer rapporter | Åpne en `.srd`-fil | Virker på Windows, med mangler; `v6.0.1` åpner en på macOS |
| [Stride Game Studio](#stride-game-studio) | Vert for ressurs- og sceneredigeringsprogrammene til Stride | Åpne `.sdpkg`-filen til et Stride-spill | Virker, med mangler |
| [C++ Binding](cpp-projects.md) | Åpner og bygger C++-prosjekter | Åpne en `.vcxproj`-fil | Virker på Windows, med mangler. Bare Windows |

Av de ni tilleggene som er nye i `v6.0.2`, installerte utviklerne alle ni med Tilleggsadministrasjon i OpenDevelop 6.0.2 på Ubuntu (ARM64). Alle ble oppført og lastet inn. Den siste kolonnen sier hva som ble sett der. Sidene til tilleggene forteller mer.

## Merknader per tillegg {#notes-per-addin}

### HTTP Client {#http-client}

`.http`-filer får syntaksfarging. Sett markøren på en forespørsel og velg **Verktøy > HTTP Client > Send HTTP-forespørsel**, eller den samme kommandoen i hurtigmenyen. Svaret åpnes i et nytt dokument med statuslinjen, headerne og innholdet.

Alle kommandoene i dette tillegget ligger i **Verktøy > HTTP Client**.

Dette virker godt med et ASP.NET Core-prosjekt. Malen `webapi` oppretter `Api.http` med forespørselen `GET {{Api_HostAddress}}/weatherforecast/`:

1. Kjør prosjektet med **Kjør prosjektet uten feilsøking**. Vinduet Utdata viser adressen, for eksempel `Now listening on: http://localhost:5104`. `@Api_HostAddress` øverst i `Api.http` har den samme adressen.
2. Sett markøren på `GET`-linjen og send den. Svaret viser `HTTP/1.1 200 OK` og værmeldingen i JSON.

Svardokumentet åpnes uendret, så **Lagre alle** og bygginger ber deg ikke om å lagre det.

En forespørsel som mislykkes, viser et feilvindu med årsaken, for eksempel «Request failed: Connection refused (127.0.0.1:18766)». Velg **Fortsett** for å lukke det.

### Resource Editor {#resource-editor}

Den viser **Navn**, **Type**, **Innhold** og **Kommentar** for hver ressurs, med en boks for **Filter**.

### Hex Editor {#hex-editor}

En binærfil åpnes i tekstredigeringsprogrammet. Hvis du vil se den heksadesimalt, høyreklikker du på den i panelet **Prosjekter**, velger **Åpne med...** og deretter **Hex editor**.

Hex-editoren viser forskyvningen, bytene og teksten, 16 byte per rad, med kolonneoverskriftene `0` til `F`. Når redigeringsprogrammet er smalt, flytter et vannrett rullefelt bytene og teksten, og forskyvningskolonnen blir stående.

Tekstkolonnen viser ett tegn for hver byte: skrivbare ASCII-tegn slik de er, og et punktum for alle andre byte.

Dra over byte i en av kolonnene for å merke dem. Merkingen er uthevet i den kolonnen og omrammet i den andre. Et klikk på en byte setter markøren på den, og en stiplet boks markerer den samme byten i den andre kolonnen. Begge deler virker når visningen er rullet. Kopiering av byte ble ikke prøvd.

### Workflow Designer og MewUI Designer {#workflow-designer-and-mewui-designer}

Begge åpnes med en **Design**- og en kildevisning side om side, og en verktøykasse.

- **Workflow Designer:** Opprett en arbeidsflyt fra en av malene, eller åpne en `.xaml`-fil som har en. I et konsollprosjekt lister verktøykassen i `v6.0.1` opp 43 aktiviteter, og statuslinjen oppgir antall aktiviteter i arbeidsflyten.
- **MewUI Designer:** Forhåndsvisningen tegner vinduet.

Med `v6.0.1` på macOS la jeg til en arbeidsflyt fra malen i et konsollprosjekt, la til en **WriteLine**-aktivitet og kjørte den til slutt. Jeg åpnet også en `.mxaml`-fil.

**Finne en feil i en arbeidsflyt.** Merk en aktivitet og velg knappen **Stoppunkt** over designen (Ctrl+E, B), og deretter **Kjør**. Knappene ved siden av går videre:

| Knapp | Hva den gjør | Taster |
|---|---|---|
| **Fortsett** | Kjører videre til neste stoppunkt | Ctrl+E, D |
| **Trinn** | Går til neste aktivitet, også en indre | Ctrl+E, S |
| **Gå over** | Går til neste aktivitet på samme nivå og kjører de indre uten å stoppe | |
| **Gå ut** | Kjører til aktiviteten rundt denne forlates | |

Et stoppunkt stopper før aktiviteten kjører, og det følger med aktiviteten når du endrer arbeidsflyten. Trinn i et flytskjema som ikke er koblet sammen, vises også. Utviklerne prøvde et stoppunkt og **Gå over** med utgivelsen `v6.0.0-rc12` på Windows. De andre knappene og resten av dette avsnittet følger merknadene til utgivelsen og kildekoden.

Designet viser aktiviteten der en kjøring stopper.

Motoren som kjører arbeidsflyten, kommer fra [Rehosted Workflow Designer](/no/openavalon/showcase#rehosted-workflow-designer) av Andrei Oros.

### GTK Designer {#gtk-designer}

Den legger til en **Design**-fane for `.ui`-filer laget for GTK 4. Filer for GTK 3 åpnes bare i tekstredigeringsprogrammet. GTK 4 må være installert på datamaskinen din.

Et objekt du gir nytt navn i designeren, får det nye navnet i koden også, og **Angre** tar begge tilbake. Utviklerne åpnet et vindu med designeren på Windows. Jeg har ikke prøvd det.

Mens du drar en kontroll inne i en boks, viser en linje hvor den havner. Dette krever OpenDevelop 6.0.1.

### Uno- og WinUI-designeren {#uno-and-winui-designer}

Det er XAML-designeren for Uno Platform-prosjekter på Windows, macOS og Linux, og for WinUI-prosjekter på Windows, med Hot Reload. Bygg prosjektet før du åpner XAML-en i det. Forhåndsvisningen av et WinUI-prosjekt er alltid lys. Behold Surface-verten, som er standard, i **Verktøy > Alternativer**: Microsoft WinUI-verten er ikke en del av tillegget. Jeg installerte dette tillegget, men åpnet ikke et prosjekt med det.

### Rapportdesigneren {#report-designer}

Tillegget **Reporting** designer rapporter, som er `.srd`-filer. Velg **Fil > Ny > Fil** og søk etter `report` for å opprette en tom. En rapport har tre faner: designen, XML-en i **XmlView** og en forhåndsvisning i **WpfPreview**.

Du arbeider med musen:

- **Legg til et element:** Dra det fra panelet **Verktøykasse** til en seksjon, eller merk det der og tegn det. Det finnes `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` og `Image`.
- **Endre det:** Flytt det, også til en annen seksjon, eller dra i håndtakene. Tegn en ramme rundt flere elementer for å merke dem. Panelet **Egenskaper** viser hva de har felles.
- **Flere kommandoer:** Høyreklikk på et element for **Klipp ut**, **Kopier**, **Lim inn**, **Slett** og **Vis kode**. På et tomt sted i en seksjon finnes bare **Lim inn**. Selve seksjonene kan ikke slettes.

En rapport fra SharpDevelop 4 beholder det denne designeren ikke kjenner til, når du lagrer den.

**Grupper og sortering** redigeres i **Egenskaper** eller i en dialogboks. Forhåndsvisningen viser eksempelrader, ikke data fra databasen din, og den eksporterer til PDF.

Hva som kanskje ikke virker slik du venter:

- `sum()` i bunnteksten på siden legger sammen alle radene i rapporten, ikke bare radene på siden, slik som i SharpDevelop 4.
- Et element med en tekst på over 200 tegn kan være umulig å slette.
- **Fil > Åpne** med tastene, Ctrl+O, gjør ingenting mens designen har fokus. Klikk på et annet panel først.

Med `v6.0.1` på macOS åpnet jeg en rapport laget fra malen i designeren. Jeg redigerte den ikke.

Utviklerne prøvde resten på Windows med egne bygg av OpenDevelop og tillegget. Med utgivelsen `v6.0.0-rc12` flyttet de et element, lagret rapporten og åpnet hurtigmenyen. De to siste punktene i listen ble observert med den utgivelsen.

### Stride Game Studio {#stride-game-studio}

Utviklerne av OpenDevelop åpnet scener med utgivelsen `v6.0.0-rc9` på macOS. Bare ett Stride-spill kan være åpent om gangen.

Et spill laget med en eldre versjon av Stride trenger en oppgradering, for eksempel fra 4.3 til 4.4. OpenDevelop spør først og lister opp hva som endres:

- **Hopp over** endrer ingenting. Spillet åpnes ikke.
- **Oppgrader** endrer prosjektet og åpner spillet. Den opprinnelige prosjektfilen beholdes i en mappe `.stride-backup-` med tidspunktet, ved siden av spillet.

En oppgradering kan ødelegge ressurser, så sjekk inn eller kopier spillet først. Start OpenDevelop på nytt etter **Hopp over**: I utgivelsen `v6.0.0-rc9` kan ingen Stride-spill åpnes før det er gjort, selv om meldingen sier at du kan lukke filen og åpne den igjen.

Jeg prøvde begge svarene med et lite spill uten ressurser, i en testversjon av OpenDevelop 6.0.0 på macOS med Apple silicon.

### Class Diagram {#class-diagram}

Velg **Class Diagram** i hurtigmenyen til et prosjekt i panelet **Prosjekter**. Det oppretter `<project>.cd` og tegner typene i prosjektet. Statuslinjen teller typene og relasjonene mellom dem.

Egenskaper som en `record` deklarerer i primærkonstruktøren, vises ikke. Bare egenskapene i selve kroppen til posten vises.

### Profiler {#profiler}

**Analyse > Profiler > Profiler gjeldende prosjekt (CPU)** starter oppstartsprosjektet og viser et lite vindu, «Collecting samples...». Bruk programmet, og velg så **Stopp og vis rapport**. Rapporten åpnes som `cpu.nettrace`, med en tidslinje og et **Kalltre**. Filene lagres i mappen `.od/profiling` i løsningen.

For et ASP.NET Core-prosjekt var det meste av kalltreet prosessen `dotnet run` (`Microsoft.DotNet.Cli...`), ikke webprogrammet. Profileren ble ikke prøvd med et konsoll- eller skrivebordsprosjekt.

### Code Coverage {#code-coverage}

**Analyse > Test > Kjør alle tester med kodedekning** bygger testene, kjører dem med AltCover og åpner panelet **Kodedekning**.

Med et xUnit-prosjekt laget fra malen `xunit` listet panelet opp assemblyene til testrammeverket (`xunit.core`, `Microsoft.TestPlatform...`) og meldte at ingen kode i dem var besøkt. Malen har ikke noe prosjekt under test. Dekning av et separat prosjekt under test ble ikke prøvd.

### Container Manager {#container-manager}

Panelet **Beholdere** fant Apples kommandolinjeverktøy `container` og viste versjonen og et antall, for eksempel «1 containers (1 running), 8 images». Selve listen forble tom. **Verktøy > Container Manager** ble ikke prøvd.

Tillegget farger også Dockerfiler. Se [Utheving og fullføring for Dockerfile](dockerfile.md).

**Feilsøke et .NET-prosjekt i en beholder.** Jeg har ikke prøvd dette. Prosjektet må være rettet mot .NET 10 eller nyere.

- **Legg til startprofil for beholder** i hurtigmenyen til et prosjekt skriver en startprofil med `"commandName": "Docker"`. Med den profilen feilsøker F5 prosjektet i en ny Linux-beholder, og Ctrl+F5 kjører det der. Beholderen fjernes når programmet avsluttes.
- **Koble til feilsøkeren** i listen over beholdere kobler feilsøkeren til et .NET-program i en kjørende beholder.
- C# [Hot Reload](debugging.md#change-code-while-it-runs) virker i en beholder. Med F5 trengs ikke noe ekstra. Med **Koble til feilsøkeren** må beholderen være startet med `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`, og den må kjøre det samme bygget som ligger i utdatamappen til prosjektet. Hvis ikke, har utdataene for **Feilsøking** en linje som begynner med «No Hot Reload:» og oppgir årsaken, og du kan feilsøke uten det.
- Rett etter at du har åpnet et prosjekt, lastes referansene fortsatt inn. OpenDevelop kan da be deg utføre endringen på nytt om et øyeblikk.

Hot Reload ble testet med en .NET 10-konsollapp i Apples `container` på macOS med Apple silicon. Webprosjekter, Docker, Podman, Windows og Linux ble ikke testet.

### Database Explorer {#database-explorer-and-chat}

Panelet viser **Legg til tilkobling...** og en node **Databaser**. Utviklerne opprettet en tilkobling til SQLite på Linux og macOS. Jeg har ikke prøvd noen.

[Chat](chat.md) er en del av OpenDevelop og ikke et tillegg du installerer.

### Code Quality {#code-quality}

Det åpner **Code Quality Analyzer** med en fane **Avhengighetsmatrise**, knappene **Legg til assembly** og **Legg til assemblyen i gjeldende prosjekt**, og «Please select an assembly». Innlasting av en assembly ble ikke prøvd.

### Regular Expressions Toolkit {#regular-expressions-toolkit}

Det åpnes som en dokumentfane. Skriv et mønster i **Regex** og litt tekst i boksen under, og velg så **Finn**. Treffene listes opp med **Verdi**, **Indeks**, **Slutt**, **Lengde** og **Grupper**. Bare **Finn** ble prøvd.

### AddIn Scout {#addin-scout}

Fanen åpnes med listen over tillegg og banene deres til venstre og detaljene til høyre.

### Icon Editor {#addins-that-did-not-work}

Den viser bildene i et ikon i alle størrelser og fargedybder. Utviklerne prøvde den på Windows, og jeg åpnet et ikon med `v6.0.1` på macOS.

### StyleCop-regler {#stylecop}

Tillegget Source Analysis, som kontrollerte kode med StyleCop, utgis ikke lenger. Hvis du har det, fjerner du det i **Tilleggsadministrasjon**. Du trenger det ikke: [Legg til NuGet-pakken](packages.md#add-a-package) `StyleCop.Analyzers` i C#-prosjektet ditt. Når du bygger, rapporterer kompilatoren reglene som advarsler med numre som SA1300. Jeg prøvde versjon 1.2.0-beta.556 av pakken med et lite konsollprosjekt på macOS og `dotnet build`, ikke i IDE-en.

## Fjerne et tillegg {#remove-an-addin}

Merk det i **Installerte** og velg **Avinstaller** eller **Deaktiver**, og start så på nytt. Se [Tillegg](addins.md).
