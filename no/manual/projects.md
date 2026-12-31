# Prosjekter og løsninger

En **løsning** samler prosjektene som hører sammen, og et **prosjekt** bygger ett program eller bibliotek. Panelet **Prosjekter** viser begge deler som et tre: løsningen, prosjektene i den, og filene og avhengighetene til hvert prosjekt. Hvis panelet ikke er synlig, åpner du det fra menyen **Vis**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Åpne et prosjekt du allerede har](walkthroughs/open-existing-project.md), [Arbeid med flere prosjekter](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Åpne en løsning {#open-a-solution}

Velg **Fil > Åpne > Prosjekt/løsning** (Ctrl+Shift+O) og velg en løsningsfil (`.sln` eller `.slnx`) eller en prosjektfil. En prosjektfil åpnes i en egen løsning. Se [Ditt første prosjekt](first-project.md) hvis du vil opprette en ny.

### Når OpenDevelop allerede er åpent {#choose-a-window}

Fra 6.0.1: hvis du starter OpenDevelop en gang til med filer som skal åpnes, for eksempel fra en filbehandler eller på kommandolinjen, spør det **I hvilket vindu** de skal åpnes. Velg et av de åpne vinduene eller **Nytt vindu**, og klikk på **OK**. **Avbryt** åpner ingenting. En løsning, et prosjekt eller en mappe åpnes alltid i et eget vindu.

## Prosjekter må være i SDK-stil {#sdk-style}

OpenDevelop støtter bare prosjekter i SDK-stil. Filen til et slikt prosjekt oppgir en SDK, vanligvis på den første linjen:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

En gammel prosjektfil har en `ToolsVersion`, importerer selv filer som `Microsoft.CSharp.targets` og lister opp hver kildefil. Ofte ligger det en `packages.config` ved siden av den. Et slikt prosjekt støttes ikke, heller ikke når noe av det ser ut til å virke. Konverter det først:

- **Med et verktøy:** I Visual Studio på Windows ber du moderniseringsagenten i GitHub Copilot om å konvertere prosjektene dine til SDK-stil. Den flytter også `packages.config` til pakkereferanser. Se [Konvertering til SDK-stil](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) i dokumentasjonen fra Microsoft. Den eldre .NET Upgrade Assistant er foreldet.
- **For hånd:** Opprett et nytt prosjekt av samme type, og legg til kildefilene, pakkene og referansene dine i det. Microsoft beskriver [prosjektfilen](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Jeg har ikke prøvd verktøyet.

C++-prosjekter (`.vcxproj`) er unntaket. De trenger et tillegg og virker bare på Windows: Se [C++-prosjekter](cpp-projects.md).

## Åpne en mappe {#open-a-folder}

**Fil > Åpne > Åpne mappe** åpner en mappe som ikke trenger noen løsning. Panelet **Prosjekter** viser da en **Mappevisning** av filene i den, uten `node_modules`, og det står i tittelen på panelet. Knappen **Bytt mellom løsninger og tilgjengelige visninger** i panelet bytter mellom mappen og løsningene som finnes i den.

Mappevisningen følger filer og mapper som andre programmer oppretter, gir nytt navn eller sletter, så du trenger ikke **Oppdater**. Jeg kontrollerte dette på macOS med Apple silicon, ikke på Windows eller Linux.

## Filbaserte apper i C# {#file-based-apps}

En enkelt `.cs`-fil med `#:`-direktiver, som `dotnet run` kjører uten et prosjekt, virker i utviklingsmiljøet. Åpne mappen og deretter filen: Redigeringsprogrammet analyserer den som et slikt program. **Bygg > Bygg filbasert app** bygger den, og **Bygg > Konverter filbasert app til prosjekt** skriver et prosjekt i en mappe ved siden av filen og beholder filen.

Filen trenger ikke noe direktiv: En `.cs`-fil som har setninger på øverste nivå eller en statisk `Main`-metode, virker også, med mindre mappen eller en mappe over den har et C#-prosjekt (`.csproj` eller `.shproj`). Da hører filen til det prosjektet.

| For å gjøre dette | Kommando |
|---|---|
| Feilsøke filen, med stoppunkter | F5, eller **Feilsøk filbasert app** på høyreklikkmenyen i redigeringsprogrammet |
| Kjøre den i panelet **Terminal** | Ctrl+F5 (Alt+F5 på macOS), eller **Kjør filbasert app** på høyreklikkmenyen i redigeringsprogrammet |

De to kommandoene på høyreklikkmenyen virker også uten en åpen mappe, eller mens en løsning er åpen. Når en løsning er åpen, starter F5 løsningen.

I en åpen mappe starter F5 og Ctrl+F5 filen i det aktive redigeringsvinduet. Hvis den filen ikke kan kjøres alene, leter de etter et annet program i mappen, for eksempel den eneste `.cs`-filen av denne typen på øverste nivå. Hvis det er flere, ber OpenDevelop deg om å åpne den som skal kjøres.

Hvis du vil gi programmet argumenter eller miljøvariabler, velger du **Feilsøking > Startinnstillinger for filbasert app**. Da åpnes en fil ved siden av programmet, for eksempel `hello.run.json` for `hello.cs`. Angi `commandLineArgs` der. F5 og Ctrl+F5 bruker filen.

Jeg prøvde dette med et lite program i en testversjon av 6.0.0 på macOS med Apple silicon: Stoppunkt, variabler og utdata virket. Jeg prøvde argumentene gjennom automatiseringen i utviklingsmiljøet. Jeg prøvde ikke Windows og Linux.

## Node-prosjekter {#node-projects}

OpenDevelop har også Node-prosjekter (`.nodeproj`). I en mappe med en `package.json` tilbyr **Bytt mellom løsninger og tilgjengelige visninger** å opprette et.

Et nytt prosjekt lastes inn på macOS. Jeg kontrollerte ikke Windows og Linux.

## Legge til i et prosjekt {#add-to-a-project}

Menyen **Prosjekt** og høyreklikkmenyen i panelet **Prosjekter** har de samme kommandoene under **Legg til**:

| For å gjøre dette | Kommando |
|---|---|
| Opprette et prosjekt i løsningen | **Legg til > Nytt prosjekt** |
| Opprette en fil fra en mal, for eksempel en klasse | **Legg til > Nytt element** |
| Opprette en tom fil eller mappe | **Legg til > Ny fil**, **Legg til > Ny mappe** |
| Bruke en fil eller mappe som allerede finnes | **Legg til > Legg til eksisterende fil**, **Legg til > Legg til eksisterende mappe** |

Noen kommandoer vises bare der de gir mening. **Legg til > Nytt prosjekt** tilbys for eksempel for en løsning.

Fra 6.0.1 har **Legg til > Nytt element** maler for **WPF-vindu**, **WPF-brukerkontroll**, **WPF-side** og **WPF-ressursordliste**, og for **Windows-skjema** og **Windows Forms-brukerkontroll**, i C# og Visual Basic. De står øverst i listen, og bare i et prosjekt som bruker WPF eller Windows Forms (`UseWPF` eller `UseWindowsForms`). En ny C#-fil får prosjektets rotnavneområde, etterfulgt av navnene på mappene.

En ny mappe vises i panelet med en gang, og du skriver navnet i raden, slik du gjør når du [gir noe nytt navn](#rename).

### Slippe, kopiere og flytte filer {#drop-and-paste}

Du kan hente filer inn i et prosjekt med musen eller utklippstavlen:

- **Fra Utforsker eller Finder:** Slipp filer eller mapper på et prosjekt, en mappe eller en fil i panelet **Prosjekter**, eller kopier dem der de er, og lim dem inn i panelet. OpenDevelop kopierer dem til prosjektet.
- **Inne i panelet:** Dra en fil til en annen mappe for å flytte den. Hold nede Ctrl for å kopiere den. En fil som du drar til et annet prosjekt, kopieres.
- **Med tastaturet:** Ctrl+X, Ctrl+C og Ctrl+V virker i panelet.

Når du slipper en fil på en annen fil i prosjektet, spør OpenDevelop hvor den skal. **Under den filen** gjør at den hører til den filen, slik `Form1.Designer.cs` hører til `Form1.cs`. **I mappen dens** legger den ved siden av filen.

En fil med samme navn erstattes bare etter et spørsmål. Når du flytter, gir nytt navn til, kopierer, utelater, tar med eller sletter et skjema eller et vindu, følger designer- og ressursfilene med.

Panelet viser også alle andre filer i et prosjekt, for eksempel Razor-sider, stilark og bilder.

Denne delen bygger på kildekoden og produktmerknadene. Jeg har ikke prøvd det.

Panelet følger filer som et annet program oppretter eller sletter i en prosjektmappe. Du kan også høyreklikke i panelet og velge **Oppdater** for å laste treet inn fra disken på nytt.

### Angi hvordan en fil bygges {#file-properties}

Merk en fil i panelet **Prosjekter**. Panelet **Egenskaper** har disse innstillingene for filen:

- **Bygghandling** angir hva byggingen gjør med filen, for eksempel `Compile`, `Content`, `Resource` eller `None`. Listen inneholder handlingene i prosjektet.
- **Kopier til utdatakatalog** angir om filen kopieres til mappen med programmet.
- **Egendefinert verktøy** og **Navneområde for egendefinert verktøy** angir verktøyet som lager kode av filen, som for [tekstmaler](text-templates.md).

En endring skrives til prosjektfilen med en gang. Dette gjelder ikke for C++-prosjekter. Jeg har ikke prøvd det ennå.

## Se typene og medlemmene i en fil {#types-in-a-file}

Du kan utvide en C#-fil i et prosjekt i panelet **Prosjekter**. Under den er typene, og under en type er medlemmene.

- Dobbeltklikk på en type eller et medlem for å åpne filen på den linjen. Ett klikk merker bare elementet.
- Dobbeltklikk på selve filen for å åpne den, som før.
- Enter åpner også den merkede filen. Jeg har ikke prøvd denne tasten ennå.

Listen følger redigeringsprogrammet: Når du endrer koden, er den oppdatert et øyeblikk etter at du slutter å skrive. Du trenger ikke å lagre filen.

Kode som `#if` utelater i den gjeldende konfigurasjonen av prosjektet, er ikke i listen. En fil med bare setninger på øverste nivå har ingen typer å vise. Filer som hører sammen, for eksempel `Form1.Designer.cs`, blir værende under hovedfilen, over typene.

Jeg prøvde dette med klasser, poster (records), enumer og grensesnitt i en testversjon av 6.0.0 på macOS med Apple silicon, gjennom automatiseringen i utviklingsmiljøet. Utviklerne av OpenDevelop prøvde det på Windows. For en kompilert assembly kan du se [Finne en type eller et medlem](assemblies.md#find-a-type).

## Slette filer {#delete}

Høyreklikk på en fil eller mappe i panelet **Prosjekter** og velg **Slett**. Første gang spør OpenDevelop også hvor slettede filer skal: **Flytt til papirkurven** eller **Slett permanent**. **Avbryt** sletter ingenting, og spørsmålet kommer igjen neste gang. På macOS og Linux er papirkurven systemets papirkurv (Trash).

OpenDevelop husker svaret ditt. Du endrer det med **Send slettede filer til papirkurven** i **Verktøy > Alternativer > Generelt > Åpne/lagre**. Hvis papirkurven ikke tar imot en fil, blir filen liggende der den er.

I mappevisningen virker **Gi nytt navn** og **Slett** for filer. Menyen for en mappe har dem ikke.

Delete-tasten gjør det samme med det du har merket, også med flere filer samtidig. På en Mac er dette tasten merket «delete». En mappe blir værende i panelet når den siste filen i den slettes.

**Vis alle filer** på verktøylinjen i panelet viser også filene som ikke hører til prosjektet. Hvis du vil legge til en av dem, høyreklikker du på den og velger **Ta med i prosjektet**. Jeg prøvde knappen, og kommandoen bak Delete-tasten med den siste filen i en mappe, i en testversjon av 6.0.0 på macOS gjennom automatiseringen i utviklingsmiljøet. Jeg prøvde ikke selve tasten, flere filer eller **Ta med i prosjektet**.

Jeg prøvde **Slett** på menyen på macOS med Apple silicon, ikke på Windows eller Linux.

## Fjerne en fil som mangler {#missing-files}

Et prosjekt kan oppgi en fil som ikke lenger er på disken. Hvis du vil ta den ut av prosjektet, høyreklikker du på den i panelet **Prosjekter** og velger **Fjern** eller **Fjern fra prosjektet**. Jeg prøvde **Fjern** på macOS.

## Referanser og pakker {#references-and-packages}

**Prosjekt > Legg til referanse** legger til et annet prosjekt eller en assembly i det valgte prosjektet. **Prosjekt > Administrer pakker** installerer NuGet-pakker; se [Bygging](building.md#packages).

## Oppstartsprosjektet {#the-startup-project}

Kjøring og feilsøking starter **oppstartsprosjektet**. Høyreklikk på et prosjekt og velg **Sett som oppstartsprosjekt** for å endre det. Når en løsning har mer enn ett program, høyreklikker du på løsningen og velger **Konfigurer oppstartsprosjekter**.

F5 (feilsøke) og Ctrl+F5 (kjøre uten feilsøkeren) starter alltid oppstartsprosjektet, uansett hva som er merket i panelet **Prosjekter**.

På Windows holder Ctrl+F5 vinduet til et konsollprogram åpent til du trykker på en tast. Jeg har ikke prøvd dette. På macOS og Linux kjører programmet i panelet **Terminal**, med mindre du slår av **Kjør konsollprogrammer i Terminal-vinduet, som tar imot inndataene deres** i **Verktøy > Alternativer > Feilsøking**.

F5 feilsøker hvert prosjekt som er satt til **Start**, ikke bare det første. **Stopp** avslutter alle, og **Start på nytt** bygger og starter alle igjen. Se [Feilsøke flere programmer](debugging.md#debug-several-programs). Bare én nettside og én Android-app feilsøkes i en kjøring; de andre sidene åpnes i den vanlige nettleseren din, og en annen Android-app kjører uten feilsøkeren. Feilsøkingsutdataene oppgir siden som ikke feilsøkes.

Jeg prøvde F5 og **Stopp** med to konsollprosjekter på macOS med Apple silicon, og F5 og Ctrl+F5 med en fil eller løsningen merket på Windows, med testversjoner av 6.0.0. Jeg prøvde ikke **Start på nytt**, nettsider eller Android-apper.

Kommandoene **Kjør prosjekt** og **Kjør prosjekt uten feilsøker** på samme meny starter ett prosjekt, uansett hvilket som er oppstartsprosjektet.

## Dockerfile og Containerfile {#dockerfile-and-containerfile}

En fil med navnet `Dockerfile` eller `Containerfile` er en av filene i et prosjekt. Andre filer uten filtype, for eksempel `README` og `Makefile`, er ikke det.

En `Dockerfile` som jeg skrev i mappen til et konsollprosjekt utenfor utviklingsmiljøet, dukket opp av seg selv.

## Delte prosjekter {#shared-projects}

Et delt prosjekt (`.shproj`) inneholder kildefiler som andre prosjekter kompilerer som sine egne. Det har ikke noe eget resultat. OpenDevelop laster det inn: Det vises i panelet **Prosjekter** med filene sine, og et prosjekt som importerer `.projitems`-filen, bygger dem. Jeg prøvde dette med et konsollprosjekt på macOS; filene var skrevet for hånd, ikke opprettet i utviklingsmiljøet.

## Redigere prosjektfilen {#edit-the-project-file}

Høyreklikk på et prosjekt og velg **Rediger prosjektfil** for å endre `.csproj`-filen i redigeringsprogrammet. **Prosjekt > Prosjektalternativer** har innstillingene for prosjektet i et vindu; se [Alternativer for et prosjekt](building.md#project-options). Velg **Egenskaper** for å se egenskapene til det merkede elementet.

Når du endrer en fil som et prosjekt importerer, for eksempel `Directory.Build.props`, `Directory.Build.targets` eller `Directory.Packages.props`, trer endringen i kraft uten omstart fra 6.0.1. Dette virker også for en ny fil med et av disse navnene, og for en endring gjort av Git eller et annet redigeringsprogram. OpenDevelop ser på disse filene når du går tilbake til vinduet, når du lagrer en av dem, og etter en Git-kommando i IDE-en. For endringer utenfra må **Overvåk eksterne endringer av filer** i **Verktøy > Alternativer > Generelt > Åpne/lagre** være slått på, slik det er som standard.

## Finne filene på disken {#find-the-files-on-disk}

Høyreklikk på et prosjekt eller en fil for å få disse kommandoene:

- **Åpne mappe i Utforsker** viser mappen i filbehandleren. Fra 6.0.1 heter den **Åpne mappe i Finder** på macOS og **Åpne mappe i filbehandleren** på Linux.
- **Åpne utdatamappe** viser hvor byggingen skriver programmet.
- **Åpne i terminal** starter en terminal i den mappen.

De to første kommandoene bruker filbehandleren i systemet ditt. Jeg har ikke prøvd dem på macOS og Linux.

## Endre navn {#rename}

Høyreklikk på en fil, en mappe, et prosjekt eller en løsningsmappe i panelet **Prosjekter** og velg **Gi nytt navn**. F2 gjør det samme for det merkede elementet, og du kan også gi løsningen nytt navn. Da får også innstillingsfilen til løsningen det nye navnet.

Du skriver det nye navnet i raden i treet:

- Det gjeldende navnet er merket, for en fil bare delen før det første punktumet.
- Enter godtar det nye navnet, og det gjør også et klikk et annet sted. Escape beholder det gamle.
- Et navn som ikke er mulig, markeres mens du skriver, med årsaken under. Enter gjør da ingenting. Hvis du forlater raden, beholdes det gamle navnet, og statuslinjen oppgir hvorfor.

Jeg har ikke prøvd å skrive der ennå.

En fil som er åpen i redigeringsprogrammet, blir værende åpen med det nye navnet, med endringene som du ikke har lagret. Et nytt navn som en annen fil allerede har, endrer ingenting.

Bare filen får det nye navnet. Hvis du vil gi en klasse nytt navn i alle filene som bruker den, kan du se [redigeringsprogrammet](editor.md#rename).

Med testversjoner av 6.0.0 ga jeg nytt navn til en løsning, en fil, en åpen fil med ulagrede endringer og en mappe på macOS med Apple silicon, gjennom automatiseringen i utviklingsmiljøet. Jeg prøvde ikke Linux.
