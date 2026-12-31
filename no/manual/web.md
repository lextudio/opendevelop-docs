---
description: Bruk den gratis IDE-en OpenDevelop i Chrome eller Edge uten å installere den. Hva som virker, hva som ikke gjør det, hvor nettleseren oppbevarer filene dine, og hvordan du unngår å miste dem.
---

# OpenDevelop i nettleseren

Nettversjonen er IDE-en på en nettside: [ide.opendevelop.net](https://ide.opendevelop.net/). Det er ingenting å installere, ikke engang .NET. Redigeringsprogrammet, kompilatoren og programmene dine kjører i nettleseren, på datamaskinen din. [Lag et nytt prosjekt](#make-a-project) når du vil prøve en idé. Du kan også [åpne et repositorium på GitHub](#open-a-repository) med adressen.

::: warning Dette er en forhåndsversjon
Det er et utviklingsbygg. Det kan være nyere enn den siste utgivelsen, og det er ikke like stabilt som skrivebordsversjonen. Oppbevar prosjekter som betyr noe, i [en mappe på datamaskinen din](#where-your-files-are), eller push dem til GitHub. Til daglig arbeid [installerer du OpenDevelop](installation.md).
:::

## Når du bør bruke skrivebordsversjonen {#desktop-version}

Nettversjonen er god til å prøve en idé i et nytt prosjekt når som helst, til å se inn i et repositorium og til små programmer. [Installer skrivebordsversjonen](installation.md) når du vil:

- kjøre ASP.NET Core-programmer eller kjøre enhetstester
- endre kode mens programmet kjører, med Hot Reload
- publisere et program
- arbeide med kodeagenter i panelet **Chat** eller installere tillegg
- bruke en annen Git-server enn GitHub

[Denne tabellen](../features/mobile-and-web.md#at-a-glance) sammenligner alle versjonene, og [listen nedenfor](#what-does-not-work) har detaljene.

## Åpen kildekode, uten noen skjult server {#open-source}

- **Alle kan få tak i koden.** OpenDevelop har åpen kildekode under MIT-lisensen, nettversjonen inkludert: her er [kildekoden](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), og her er [det ferdige nettstedet](https://github.com/lextudio/opendevelop-web). Du kan lese den, bygge den, endre den og [legge den på din egen server](web-server.md). Historikken til repositoriet for nettstedet navngir OpenDevelop-commiten hver oppdatering ble bygget fra.
- **Hele arbeidet med et program, på én side.** Opprett et prosjekt eller klon et, rediger det, utform vinduene, bygg, kjør og feilsøk det, og push endringene dine. [Tabellen nedenfor](#project-types) sier hva som virker for hvilket prosjekt.
- **Alt kjører i sandkassen til nettleseren.** IDE-en, kompilatorene og programmene dine er WebAssembly i Chrome eller Edge. Det finnes ingen konto hos oss.
- **Serveren gjør to ting.** Den sender filene til nettstedet. Og når du bruker Git med GitHub, sender den Gits forespørsler videre, fordi GitHub ikke svarer sider fra andre nettsteder. Det du kloner eller pusher, går da gjennom den, men den har ingen kode som lagrer det. [Personvernsiden](../privacy.md#opendevelop-in-the-browser) sier hva Cloudflare kan logge. Du kan også lese [programmet](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Du trenger ikke å ta vårt ord for det. Åpne utviklerverktøyene i nettleseren og se på fanen **Network**. Bortsett fra selve nettstedet kontakter IDE-en nuget.org og pakkekildene du har lagt til, når du søker etter eller gjenoppretter pakker. Gits forespørsler går til nettstedet, til adresser som begynner med `/github/`. Et program du kjører, kan selv kontakte andre servere. Se [personvernsiden](../privacy.md#opendevelop-in-the-browser).

## Hva du trenger {#what-you-need}

- En oppdatert Chrome eller Edge på en datamaskin, med grafikkakselerasjon på. Firefox, Safari og telefoner virker ikke.
- En skjerm på 1440 × 900 eller mer. For designerne er 1920 × 1080 bedre. Dette er størrelsene etter skaleringen i systemet ditt: En skjerm på 2880 × 1800 med 200 % regnes som 1440 × 900. Siden starter ikke på en skjerm der den korteste siden er under 500.
- En god tilkobling for det første besøket: omtrent 90 MB før vinduet vises, og omtrent 130 MB til når du åpner det første prosjektet, for .NET SDK, byggingen og C#-tjenesten. Disse tallene er beregnet ut fra filene til nettstedet. Nettleseren beholder filene, så senere besøk starter raskere.

På en mindre skjerm lager du plass til designeren: Slå på [automatisk skjuling](windows.md) for paneler som **Utdata** og **Git-endringer**, eller lukk dem.

Hvis nettleseren eller skjermen ikke kan kjøre OpenDevelop, sier siden hva som mangler, før den store nedlastingen starter, og lenker til skrivebordsversjonen.

## Prøve en idé i et nytt prosjekt {#make-a-project}

Når du vil prøve noe, lager du et nytt prosjekt. Det krever ingen pålogging, ingen installasjon og ingen mappe på datamaskinen din. Velg malen som passer:

| For å prøve | Mal |
|---|---|
| En kodebit, en algoritme eller en NuGet-pakke | **Console App** |
| Et vindu med XAML | **OpenAvalon WPF Application** |
| Et skjema med kontroller | **OpenAvalon Windows Forms App** |
| Kode flere programmer deler | **Class Library** |

Hver av dem finnes for C#, Visual Basic og F#. [Denne tabellen](#project-types) sier hva som virker for hvilket.

For et konsollprogram er dette trinnene. De skiller seg fra [trinnene i skrivebordsversjonen](first-project.md).

1. Velg **Fil > Ny > Løsning**, merk **Console App** og velg **Neste**. Hvis listen er kort, har den bare malene du har brukt før: velg **Alle prosjekttyper**.
2. Skriv inn navnet `HelloWorld`. Behold plasseringen `/home/OpenDevelop Projects`, som er i nettleseren, eller skriv inn en mappe på datamaskinen din under `/folders`: se [nedenfor](#open-a-folder-of-your-computer).
3. La **Lag katalog for løsning** være avmerket, og velg **Opprett**. Et prosjekt som ligger direkte i `/home` eller `/folders`, bygger ikke.
4. Med det første prosjektet laster siden ned .NET SDK og sier **Loading the .NET SDK…**. Vent til prosjektet er i panelet **Prosjekter**. Da åpnes hovedkildefilen.
5. Trykk på Ctrl+F5. Programmet bygges og kjører i panelet **Terminal**, siden det ikke finnes noe konsollvindu.
6. Trykk på F5 for å feilsøke det. Feilsøkeren er en som er laget for nettleseren, og den [kan mindre](#what-does-not-work) enn den i skrivebordsversjonen.

Chrome og Edge holder på noen hurtigtaster selv, for eksempel Ctrl+N, Ctrl+T og Ctrl+W. Bruk menyene for disse kommandoene.

Et WPF- eller Windows Forms-prosjekt starter på samme måte. Vinduet eller skjemaet åpnes i designeren, unntatt et skjema i F#, og [programmet kjører i en egen fane](#run-a-wpf-program).

For å prøve en pakke velger du **Prosjekt > Administrer pakker**. For å beholde prosjektet [kopierer du det til disken din eller pusher det](#where-your-files-are).

### Hvis du lærer C# {#learn-csharp}

Du kan skrive og kjøre ditt første program uten å sette opp en datamaskin til det. Du trenger verken Visual Studio, Visual Studio Code, .NET SDK eller en konto: Åpne siden, lag en **Console App** og trykk på Ctrl+F5. Fullføring, feilmerker og en feilsøker med stoppunkter er der fra starten. Dette hjelper også på en datamaskin der du kanskje ikke har lov til å installere programmer, hvis den har Chrome eller Edge.

Visual Studio Code har også en nettversjon, men den er laget for lesing og redigering. [Dokumentasjonen](https://code.visualstudio.com/docs/setup/vscode-web) sier at terminalen og feilsøkeren ikke er tilgjengelige der, og anbefaler skrivebordsprogrammet, GitHub Codespaces eller en tunnel til en annen datamaskin for å kjøre kode. OpenDevelop bygger, kjører og feilsøker programmet ditt på selve siden, uten noen datamaskin bak.

Før du begynner, bør du vite dette: Det første besøket er [en stor nedlasting](#what-you-need), og programmene dine er bare i denne nettleseren til du [lagrer dem et annet sted](#where-your-files-are).

## Prøve et eksempel {#try-a-sample}

1. Velg **Fil > Åpne > Prosjekt/løsning**. Vinduet starter i mappen `samples`.
2. Åpne `Menu` og velg `Menu.csproj`. OpenDevelop spør om du stoler på mappen; velg **Stol på mappen**.
3. Trykk på Ctrl+F5. Programmet bygges og kjører i panelet **Terminal**, der det spør om navnet ditt.
4. For å feilsøke det setter du et stoppunkt i `Program.cs` og trykker på F5. Se [Feilsøking](debugging.md).

De andre eksemplene er `FSharp`, `VisualBasic` og `Mouse`.

## Åpne et repositorium på GitHub {#open-a-repository}

### Fra IDE-en {#from-the-ide}

1. Velg **Fil > Åpne GitHub-repositorium**, eller knappen på startsiden.
2. [Logg på](#github-sign-in). Vinduet lister da opp repositoriene dine.
3. Velg ett, eller skriv inn `owner/name` eller en adresse på github.com i **Repositorium**. Du kan velge en annen gren.
4. Velg **Klon**. OpenDevelop kloner repositoriet med undermodulene og åpner det.

### Med en adresse {#by-an-address}

Sett eieren og navnet på repositoriet etter `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Åpne den adressen i Chrome eller Edge. Mens IDE-en laster inn, ber siden deg logge på hos GitHub. Velg **Logg på**, og tillat appen **OpenDevelop Web** i vinduet som åpnes. Se [Logge på hos GitHub](#github-sign-in).
2. Repositoriet klones med undermodulene, og siden viser fremdriften. **Avbryt** stopper det.
3. OpenDevelop spør om du stoler på mappen. Deretter åpner det løsningen. Hvis det ikke finnes noen, åpner det et prosjekt eller README-filen.

Klonen ligger i `/home/repos/<owner>/<repository>`, i nettleseren. Hvis du åpner den samme adressen igjen, åpner OpenDevelop den klonen med endringene dine og laster den ikke ned på nytt. For å hente nye commits bruker du `git pull`.

### Lenke til ditt eget repositorium {#link-to-your-repository}

Med en slik adresse i README-filen kan andre åpne prosjektet ditt uten å installere noe. Kopier denne linjen, og sett inn eieren og navnet på repositoriet ditt:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Besøkende trenger Chrome eller Edge på en datamaskin og må logge på hos GitHub, også for et offentlig repositorium. Skriv det ved siden av lenken.
- Åpne lenken selv først, og bygg prosjektet der. [Ikke alle prosjekter virker](#project-types).

## Bruke Git {#git}

[Git-endringer og Git Workbench](git.md) virker som i skrivebordsversjonen: stage, commit, sammenlign filer og se på historikken der. Du kan også skrive `git`-kommandoer i panelet **Terminal**. Det er [Git selv](https://github.com/lextudio/web-git), versjon 2.98, på siden. Før din første commit forteller du Git hvem du er, og bruker navnet og adressen commitene skal vise:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Deretter, i mappen til repositoriet:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Grener, `merge`, `rebase`, `stash`, `tag`, `submodule` og kloner med `--depth` virker også. Det som krever et annet program, gjør ikke det: hooks, SSH, Git LFS, en sidevisning (pager) og et redigeringsprogram. Så oppgi meldingen til en commit med `-m`.

Når både du og noen andre har laget commits, spør `git pull` hvordan de skal slås sammen. Bruk `git pull --rebase` eller `git pull --no-rebase`.

For å bruke Git i et nytt prosjekt skriver du `git init` i mappen. Nye prosjekter har ingen `.gitignore`, så lag en med linjene `bin/`, `obj/` og `.od/` før den første `git add .`.

- Bare repositorier på github.com virker, over HTTPS. En SSH-adresse til GitHub brukes som en HTTPS-adresse.
- Det finnes ikke noe Git i [en mappe på datamaskinen din](#open-a-folder-of-your-computer), fordi `.git` i den holdes utenfor siden. Bruk Git på datamaskinen din der.
- Hele repositoriet må få plass i minnet til nettleseren, og en push kan høyst ha omtrent 100 MB.
- Et repositorium som åpnes, kan likevel la være å bygge. Med et Uno Platform-prosjekt gikk gjenopprettingen av pakkene tom for minne.

### Logge på hos GitHub {#github-sign-in}

Alt som går til GitHub, krever pålogging: kloning, også av et offentlig repositorium, `git pull` og `git push`. Siden ber om det når det trengs, og du logger på på GitHubs egen side. Du kan også logge på selv: Velg **Logg på** helt til høyre på menyraden. En tabell viser hva som virker uten pålogging og med. Etterpå vises bildet og navnet ditt der, med en meny for å administrere tilgangen og logge av.

**OpenDevelop Web** er en GitHub App, og nettstedet har ingen konto og intet passord. Påloggingen finnes bare i minnet til siden. Den opphører når du lukker eller laster siden inn på nytt, og etter høyst åtte timer.

| For å gjøre dette | Du trenger |
|---|---|
| Klone et offentlig repositorium | Påloggingen |
| Klone et privat repositorium | Påloggingen og appen installert for det repositoriet |
| Pushe | Påloggingen, appen installert for det repositoriet og retten til å skrive til det |

Når appen ikke er installert for et repositorium, velger du **Administrer tilgang til repositorier** i menyen under navnet ditt. Feilmeldingen fra `git` har adressen også. GitHub lar deg velge hvilke repositorier appen kan bruke. For å endre noen andres repositorium lager du først en fork av det hos GitHub og åpner forken din.

Du trenger ingen pålogging for nye prosjekter, for mapper på datamaskinen din, for commits eller for å redigere, bygge, kjøre og feilsøke.

Utviklerne testet **Logg på** og **Åpne GitHub-repositorium** med et program som står inn for GitHub, ennå ikke med GitHub selv.

## Hvilke prosjekter som virker {#project-types}

**Fil > Ny > Løsning** tilbyr alle typene i denne tabellen unntatt de to siste. Et nytt konsollprogram eller bibliotek er for .NET 11, og et nytt WPF-program for .NET 10 med mindre du velger et annet **Framework**. Begge slag kjører.

| Prosjekt | Redigere | Bygge | Utforme | Kjøre | Feilsøke |
|---|---|---|---|---|---|
| **Console App** i C#, Visual Basic eller F# | Ja | Ja | | Ja, i panelet **Terminal** | Ja |
| **Class Library** i C#, Visual Basic eller F# | Ja | Ja | | Fra et program som bruker det | Fra et konsollprogram som bruker det |
| **OpenAvalon WPF Application** i C# eller Visual Basic | Ja | Ja | Ja | Ja, i [en egen fane](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** i F# | Ja | Ja | Ikke prøvd | Ja, i [en egen fane](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** i C# eller Visual Basic | Ja | Ja | [Ja](#design-a-form) | Ja, i [en egen fane](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** i F# | Ja | Ja | Nei, skriv skjemaet i kode | Ja, i [en egen fane](#run-a-wpf-program) | [Ja](#debug-a-wpf-program) |
| Testprosjekter (xUnit, NUnit, MSTest) | Ja | Ja | | Nei | Nei |
| ASP.NET Core og Node.js | Som tekst | Nei | | Nei | Nei |

Du kan åpne eksisterende prosjekter av de to siste typene, men bruk [skrivebordsversjonen](installation.md) for å kjøre dem.

## Utforme et Windows Forms-skjema {#design-a-form}

Et nytt Windows Forms-prosjekt åpner skjemaet i [designeren](designers.md#windows-forms-programs), med kildekoden under. Dra kontroller fra panelet **Verktøykasse** til skjemaet, endre dem i panelet **Egenskaper**, og dobbeltklikk på en knapp for å skrive klikkbehandleren.

- **Bygg et nytt prosjekt én gang.** Fram til da kan en linje under skjemaet si at typen `System.ComponentModel.Container` ikke ble funnet. Byggingen fjerner den.
- Kontroller fra ditt eget prosjekt vises også i skjemaet etter en bygging.

## Kjøre et WPF- eller Windows Forms-program {#run-a-wpf-program}

Trykk på Ctrl+F5, eller velg **Feilsøking > Kjør uten feilsøker**. Programmet åpnes i en ny fane i nettleseren.

- Hvis ingen fane åpnes, har nettleseren blokkert den. Klikk på lenken **Show** med navnet på programmet, som da vises på siden til IDE-en.
- Alle vinduene i programmet er i den ene fanen. Programmet avsluttes når du lukker det siste vinduet eller fanen.
- Filer programmet har endret, kommer tilbake til IDE-en når det avsluttes på den måten. Hvis du stopper det fra IDE-en, går de endringene tapt.
- En fane i bakgrunnen står stille, så et program du ikke feilsøker, venter mens du ser på IDE-en.
- Sidens egen versjon av OpenAvalon tegner vinduene, ikke den versjonen prosjektet ditt navngir.
- For Windows Forms er fanen skjermen: Hvert skjema har en tittellinje i den, og du kan flytte, endre størrelsen på, maksimere og minimere skjemaet der, men ikke flytte det ut. Dra og slipp virker innenfor programmet, ikke fra eller til andre vinduer.

### Feilsøke et WPF- eller Windows Forms-program {#debug-a-wpf-program}

Trykk på F5. Programmet åpnes i et eget nettleservindu, så du kan plassere det ved siden av IDE-en. Stoppunkter, lokale variabler og trinn virker som i et konsollprogram, og vinduet til programmet tar ikke imot inndata mens programmet er stoppet. Shift+F5 avslutter programmet og lukker vinduet.

**Feilsøking > Pause** stopper et slikt program bare når noe skjer i vinduet, for eksempel når du klikker på en knapp.

I et F#-prosjekt for WPF står en feil i XAML-koden bare i utdataene fra byggingen. Panelet **Feilliste** sier bare at byggingen mislyktes.

## Åpne en mappe på datamaskinen din {#open-a-folder-of-your-computer}

1. Velg **Fil > Åpne > Prosjekt/løsning**, og deretter **Open a folder of this computer...**. Du kan også slippe mappen på siden.
2. Nettleseren spør om siden kan se og endre filene. Tillat det.
3. Mappen er nå i `/folders`, under sitt eget navn. Åpne prosjektet ditt der.

Det du lagrer, går til disken din, og det andre programmer endrer der, kommer til siden. Hvis en fil ble endret på begge sider, spør OpenDevelop hvilken som skal beholdes. Hvis du sletter mer enn ti filer, spør det før det sletter dem på disken.

- `bin`, `obj`, `.git` og `node_modules` utveksles ikke. Så det finnes [ikke noe Git](#git) i en slik mappe.
- En mappe kan ha opptil 20 000 filer og 1 GB. Filer på mer enn 100 MB utelates.
- Ved neste besøk kan nettleseren spørre om tillatelsen igjen.

## Hvor filene dine er {#where-your-files-are}

| Filer | Hvor | Når de blir borte |
|---|---|---|
| En mappe på datamaskinen din som du åpnet | På disken din | Som med et hvilket som helst annet program |
| Alt annet: nye prosjekter, kloner av repositorier, pakker, innstillinger | I denne nettleseren, på denne datamaskinen, for denne adressen | Når du sletter nettleserens data for `ide.opendevelop.net`, eller lukker et privat vindu |

**Å slette dataene for nettstedet sletter prosjektene og klonene dine, med alle commits du ikke har pushet.** Ingenting lagres på en server hos oss, så ingen kan få dem tilbake, og en annen nettleser eller datamaskin viser dem ikke. Push commitene dine med `git push`, eller kopier prosjektet til disken din i tide. For å flytte et prosjekt fra nettleseren til disken din åpner du en mappe på datamaskinen og kopierer prosjektet i panelet **Terminal**, for eksempel med `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Bruk én fane. En annen sier at OpenDevelop er åpent i en annen fane, og beholder ikke endringene dine.

## Hva som virker {#what-works}

- Redigere C# og Visual Basic med fullføring og feilmerker. F# har bare farger.
- Bygge, kjøre og feilsøke konsollprogrammer i C#, Visual Basic og F#, med betingede stoppunkter, trinn, kallstakken, variabler og unntak.
- Utforme WPF-vinduer i prosjekter som bruker [OpenAvalon](../ui-framework/use-openavalon.md), og [kjøre og feilsøke disse programmene](#run-a-wpf-program) i C#, Visual Basic og F#. Designeren ble ikke prøvd med F#-prosjekter.
- [Utforme Windows Forms-skjemaer](#design-a-form) i C# og Visual Basic, og [kjøre og feilsøke programmene](#run-a-wpf-program) i C#, Visual Basic og F#, i prosjekter som bruker OpenAvalon.
- [Klone et repositorium på GitHub](#open-a-repository), og [bruke Git](#git) i IDE-en og i panelet **Terminal**.
- Gjenopprette NuGet-pakker fra nuget.org. En annen pakkekilde virker bare hvis den lar nettsider lese den (CORS).
- Se inn i assemblyer med [dekompilatoren](assemblies.md). For å få koden høyreklikker du på mappen **Source** i assemblyen og velger **Last ned kildekode (.zip)**. Filen har alle C#-filene, men ingen prosjektfil og ingen ressurser, så du kan ikke bygge den slik den er.
- Bruke panelet **Terminal** med et lite sett kommandoer, deriblant `dotnet build` og `dotnet run`. Skriv `help` for å se de andre.

## Hva skrivebordsversjonen har og denne mangler {#what-does-not-work}

- **Programmet ditt:** ASP.NET Core-programmer kjører ikke. Et program kan ikke starte andre eller åpne nettverkssocketer. Det finnes ikke noe `dotnet publish`: For å publisere et program bruker du skrivebordsversjonen. C#-filer uten et prosjekt kjører ikke.
- **Feilsøker:** ingen Hot Reload, ingen tilkobling til prosesser, ingen minnedumper, ingen **Set Next Statement**, ingen lambda-uttrykk i overvåkinger og ingen trinnvis inngang i kode uten symboler, som .NET selv.
- **Tester:** panelet **Enhetstester** kjører dem ikke.
- **Git:** den eneste serveren er [GitHub](#git), og det finnes ingen hooks, ingen SSH og ingen Git LFS.
- **Verktøy:** ingen Chat, C# og F# Interactive, verktøy for Android og iOS eller språkservere for andre språk. Du kan ikke installere tillegg.
- **SDK:** siden har én .NET 11 SDK. Du kan ikke velge en annen.

## Prosjektfiler som spør systemet {#msbuild}

Et prosjekt kan ha betingelser for operativsystemet og trinn som starter andre programmer. I nettversjonen ser MSBuild dette:

| Uttrykk | Verdi |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, også med `'Linux'` eller `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Katalogskilletegnet er `/`. Ikke stol på `$(NETCoreSdkRuntimeIdentifier)` her: Verdien sier ingenting om nettleseren og kan endres.

En betingelse som `'$(OS)' != 'Windows_NT'` er altså sann, men det finnes intet skall og ingen systemkommando. En `Exec`-oppgave, eller en annen oppgave som starter et program som Git eller npm, mislykkes med feilen MSB6003, som sier at `sh` ikke kunne kjøres. Med `ContinueOnError="true"` er det en advarsel, og byggingen fortsetter.

For å utelate et slikt trinn bare i nettversjonen spør du etter nettleseren:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

På skrivebordet kjører trinnet som før. Jeg kontrollerte verdiene ovenfor, denne betingelsen og feilen på det offentlige nettstedet 26. desember 2026, med .NET SDK 11.0.101, og betingelsen også på macOS, der trinnet kjører.

## Kjør bare kode du stoler på {#only-run-code-that-you-trust}

Et program får bare filene i den åpne løsningen. Men det kjører på samme adresse som IDE-en, og kode i det som bruker nettleserens egne funksjoner, kan lese og endre alt nettleseren oppbevarer for den adressen: de andre prosjektene dine der og innstillingene. Så se på et prosjekt fra noen andre før du kjører det, slik du ville gjort på skrivebordet. Se [Hvorfor OpenDevelop spør om du stoler på en mappe](workspace-trust.md).

## Hvis det stopper {#if-it-stops}

- Når OpenDevelop stopper på grunn av en feil, starter siden på nytt av seg selv. Hvis det skjer to ganger innen tre minutter, tilbyr den **Start again** og **Start with nothing open**.
- Lagrede filer beholdes. Tekst du ikke hadde lagret, kommer også tilbake, selv etter at du lukket fanen. Tekst som ikke kunne hentes tilbake, ligger i en mappe `/home/unsaved-` med tidspunktet i navnet.
- Når det finnes en ny versjon av nettstedet, sier siden det. **Load it now** beholder filene dine.

## Bruke din egen server {#use-your-own-server}

Du kan [legge nettversjonen på din egen server](web-server.md), for eksempel for å bestemme selv når den endres.

## Lisenser og personvern {#licenses-and-privacy}

Se [lisensene](https://ide.opendevelop.net/licenses/) for alt siden sender. Git har en egen lisens, GPL 2, og [kildekoden er offentlig](https://github.com/lextudio/web-git) den også. Se også [personvernsiden](../privacy.md#opendevelop-in-the-browser).

## Hva som ble prøvd {#what-was-tried}

23. desember 2026 prøvde jeg et utviklingsbygg i Chrome på macOS: eksemplet, bygging, kjøring og stoppunkter i de tre språkene, en mappe på datamaskinen, dekompilatoren, en pakkeoppdatering, lagrede filer etter en ny innlasting og den andre fanen. 26. desember 2026 prøvde jeg det offentlige nettstedet på macOS, i en nettleser basert på Chromium som er del av et annet program: C#-eksemplet med et stoppunkt og trinn, et nytt konsollprosjekt, kommandoer i panelet **Terminal** og et nytt WPF-prosjekt i C#. Jeg endret vinduet i XAML-koden, så endringen i designeren, kjørte programmet og feilsøkte det med et stoppunkt i klikkbehandleren til en knapp. Filene var der fortsatt etter en ny innlasting. Den nettleseren kan ikke åpne mapper på datamaskinen og åpnet ikke fanen til programmet av seg selv, så jeg prøvde ikke disse to på det offentlige nettstedet.

Utviklerne kjørte og feilsøkte også et WPF-program i C# på det offentlige nettstedet, i Ardia, en annen nettleser basert på Chromium. I F# kjørte og feilsøkte de et slikt program på det ferdige nettstedet før det ble publisert. De feilsøkte ikke et WPF-program i Visual Basic. Resten av denne siden kommer fra kildekoden til nettversjonen og fra utviklerne, hvis automatiske tester også dekker WPF-designeren og kjøring av et WPF-program. Edge, Windows og Linux ble ikke prøvd. 27. desember 2026 prøvde jeg den neste versjonen på det offentlige nettstedet i den samme nettleseren: et offentlig repositorium åpnet med adressen, `git status`, `git log` og `git pull`, som ikke krevde pålogging på det tidspunktet, `dotnet build` og `dotnet run`, og et nytt Windows Forms-prosjekt i C#, som bygget og viste skjemaet. Senere samme dag ble påloggingen hos GitHub slått på, og jeg så siden be om den. Jeg logget ikke på.

Om kvelden samme dag prøvde jeg versjonen med Windows Forms-designeren og med Git selv på det offentlige nettstedet: et nytt Windows Forms-prosjekt i C# og ett i Visual Basic, med en knapp dratt fra panelet **Verktøykasse**, og i Visual Basic klikkbehandleren. I et nytt repositorium i nettleseren prøvde jeg commits, en tag, `git stash` og `git rebase` i panelet **Terminal**, en commit i **Git-endringer** og **Git Workbench**. Jeg har ikke prøvd `git push`, undermoduler, bilder i et skjema, kontroller fra prosjektet i et skjema, feilsøking av et Windows Forms-program, nedlasting av dekompilert kode eller en fullstendig pålogging: Disse delene følger kildekoden og utviklernes tester. De prøvde påloggingen og push bare med et simulert GitHub.

Skjermstørrelsene kommer fra en test utviklerne gjorde 28. desember 2026: et nytt WPF-prosjekt med alle paneler åpne, på det offentlige nettstedet i Ardia. Windows Forms-designeren og en C#-fil alene ble ikke testet i forskjellige størrelser.
