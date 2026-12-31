---
description: F# i OpenDevelop. Fullføring, rekkefølgen på filene, C#-referanser, F# Interactive, skript, tester og feilsøking, og hva som ikke virker.
---

# F#-prosjekter

OpenDevelop åpner, redigerer, bygger, kjører og feilsøker F#-prosjekter. F#-støtten følger med og trenger bare .NET SDK. Denne siden sier hva som virker, og hva som ikke gjør det.

| Del | Støtte |
|---|---|
| Prosjekter og [maler](#create-a-project) | Ja |
| [Rekkefølgen på filene](#file-order) | Ja, vises og endres i panelet **Prosjekter** |
| [Fullføring, feil, navigering, nytt navn](#edit-code) | Ja |
| [Referanser til C#-prosjekter](#use-a-csharp-project) | Ja. Redigeringsprogrammet ser endringer i C#-koden etter en bygging |
| [Formatering](#format-code) | Med Fantomas, som du installerer |
| [F# Interactive](#interactive) | Ja |
| [Skript (`.fsx`)](#scripts) | Delvis: De redigeres som andre F#-filer og sendes til F# Interactive. F5 kjører dem ikke |
| [Enhetstester](#test) | Ja, med Microsoft.Testing.Platform |
| [Feilsøking](#debug) | Ja. Uttrykk skrives i C#, med [tre operatorer fra F#](#expressions) |
| [WPF-vinduer](vb-fsharp-desktop.md#events-in-an-f-window) | Ja, med designeren |
| Windows Forms-designer | Nei. Skriv skjemaet i kode |
| [Analyser](#analyzers) fra andre pakker | Ikke i redigeringsprogrammet |
| [Typeleverandører](#type-providers) | Ikke prøvd med en virkelig |
| Hot Reload av F#-kode | Nei |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Learn F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Opprette et prosjekt {#create-a-project}

Velg **Fil > Ny > Løsning** og sett språkboksen til F#. Listen kommer fra .NET SDK. SDK 11 har disse malene for F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** og testprosjektene til xUnit, NUnit og MSTest. OpenAvalon legger til en [WPF- og en Windows Forms-app](vb-fsharp-desktop.md#templates).

Siden **Kompilering** i prosjektalternativene har innstillingene til F#-kompilatoren, se [Bygging](building.md#project-options).

## Rekkefølgen på filene {#file-order}

F# kompilerer filene i et prosjekt i rekkefølgen i prosjektfilen. En fil kan bare bruke det som finnes i filene over den.

- Panelet **Prosjekter** lister opp filene i denne rekkefølgen.
- For å endre den høyreklikker du på en fil og velger **Flytt opp** eller **Flytt ned**. En fil flyttes forbi naboen sin, og forbi en hel mappe hvis naboen er en. En fil i en mappe blir værende i den.
- For å lage en fil høyreklikker du på prosjektet og velger **Legg til > Nytt element**, og deretter **F# Source File (.fs)** eller **F# Script (.fsx)**.
- En ny fil legges over de andre filene i mappen. Flytt den ned hvis den trenger en av dem.

Hvis et navn fra en annen fil er «not defined», må du se på rekkefølgen først. Redigeringsprogrammet følger den nye rekkefølgen uten omstart.

## Redigere kode {#edit-code}

| Virker | Merknader |
|---|---|
| Fullføring og parameterhjelp | Også for typer fra C#-prosjekter og pakker. I en liste som åpnet seg av seg selv, tar ikke mellomrom og Enter noe før du skriver en bokstav; det gjør Tab |
| Feil og advarsler mens du skriver | |
| Informasjon ved pekeren | Type, dokumentasjon og assembly for et navn |
| Gå til definisjonen, typen eller implementasjonen | Også inn i FSharp.Core |
| Finn referanser, utheving, nytt navn | I alle filene i F#-prosjektet |
| Kallere av en funksjon | |
| Typer i linjen, for eksempel `: float` etter et navn | [Innebygde hint](editor.md#hints-while-you-read) |
| Sammenfolding, og nedtonet kode som `#if` utelater | |
| Ubrukte `open`-linjer og ubrukte navn i grått | |
| Lyspære | Legger til `open`-linjen for et ukjent navn, for eksempel `open System.Text` for `StringBuilder`, eller bytter ut navnet med et lignende. Legger til de manglende tilfellene i en `match`, de manglende feltene i en post og medlemmene i et grensesnitt. Fjerner unødvendige parenteser |
| Enter | Etter en linje som slutter på `=`, `->`, `then`, `do` eller en startparentes, begynner neste linje ett hakk lenger til høyre |

**Finn basissymboler** og **Finn avledede symboler** virker ikke.

Redigeringsprogrammets kunnskap om F# kommer fra en språkserver, FsAutoComplete, som OpenDevelop inkluderer. Den starter ikke så lenge mappen er i [begrenset modus](workspace-trust.md).

## Bruke et C#-prosjekt {#use-a-csharp-project}

Et F#-prosjekt kan referere til et C#-prosjekt. I en F#-fil kjenner fullføring, informasjon ved pekeren, parameterhjelp og feil til C#-typene. **Gå til definisjon** på en slik type eller et slikt medlem åpner C#-filen i løsningen din, og det samme virker for et Visual Basic-prosjekt. **Gå inn** går fra F# inn i C#-filen også.

**Bygg etter at du har endret C#-koden.** Redigeringsprogrammet leser det bygde biblioteket til C#-prosjektet. En ny C#-metode er «not defined» i F#-filen til du bygger.

## Formatere kode {#format-code}

**Rediger > Format > Formater på nytt** (Ctrl+Shift+I) trenger [Fantomas](https://fsprojects.github.io/fantomas/), formatereren for F#. Uten den endres ingenting, og en melding tilbyr å installere den. Du kan også installere den selv for en løsning, i mappen til løsningen:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

For å ha den i alle løsninger bruker du `dotnet tool install --global fantomas` i stedet. Jeg prøvde den første måten, men ikke den andre, og ikke knappene i meldingen.

## F# Interactive {#interactive}

**Vis > F# Interactive** åpner `dotnet fsi` i panelet **Terminal**. Merk kode i en F#-fil og trykk på Alt+Enter for å kjøre den der. [C# og F# Interactive](interactive.md) har detaljene.

F# Interactive kjenner ikke prosjektet ditt. Last inn det du trenger først:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Skript {#scripts}

En `.fsx`-fil har fullføring, informasjon ved pekeren og feilmarkeringer, også utenfor et prosjekt, og Alt+Enter sender linjene til F# Interactive. F5 starter den ikke: Panelet **Feilliste** sier at enkeltfiler ikke støttes. For å kjøre hele skriptet bruker du panelet **Terminal**:

```bash
dotnet fsi script.fsx
```

Du kan ikke stoppe ved et stoppunkt i et skript. Legg da koden i et konsollprosjekt. C# har mer her: Se [filbaserte C#-apper](projects.md#file-based-apps).

## Teste {#test}

Panelet **Enhetstester** virker med F# som med C#, hvis testprosjektet bruker [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). For et nytt prosjekt velger du **xUnit Test Project**, og i alternativene xUnit **v3**. Tester er funksjoner i en modul eller medlemmer i en klasse, og panelet viser navn som dette slik du skrev dem:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Gi modulen et annet navn enn prosjektet. Med xUnit v3 stopper en modul `Tests` i et prosjekt `Tests` byggingen med feil FS0247.

## Feilsøke {#debug}

[Feilsøking](debugging.md) virker som i C#: stoppunkter, funksjonsstoppunkter, loggmeldinger, trinn, kallstakken, endring av en variabel og unntak. Lokale variabler viser F#-verdier slik F# skriver dem, for eksempel:

| Verdi | Vises som |
|---|---|
| En post | `{ Name = "Ada" Age = 36 }`, med feltene under |
| Et tilfelle av en union | `Circle 1.0` |
| En option | `Some(Circle 1.0)` |
| En liste | `Length = 2` |

Etter at du har gått ut av en funksjon, ser du også verdien den returnerte.

### Skrive uttrykk i C# {#expressions}

**Overvåking**, **Hurtigovervåking**, **Konsoll** og betingelsene for stoppunkter leser C#, ikke F#. Tre operatorer er de fra F# mens programmet står på pause i F#-kode:

| Operator | Betydning |
|---|---|
| `n = 2` | Sammenligner, som i F#. `n == 2` virker også |
| `n <> 2` | Ikke lik. `n != 2` virker også |
| `n <- 2` | Gir `n` verdien 2 |

Skriv alt annet i C#:

| I stedet for F# | Skriv |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` eller <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Andre begrensninger {#debug-limits}

- I en `async`-blokk ser du bare verdiene resten av blokken fortsatt bruker. I en `task`-blokk må du se under `this` i **Lokale variabler**, eller skrive navnet i **Overvåking**.
- Verdiene i enden av hver linje, som C# har mens programmet står på pause, mangler i F#.

## Analyser {#analyzers}

Redigeringsprogrammet markerer unødvendige parenteser og kode som `#if` utelater. Det laster ikke inn F#-analyser fra pakker, for eksempel de som er laget med FSharp.Analyzers SDK, og har ikke noe alternativ for å slå på flere egne kontroller. Du kan fortsatt kjøre verktøyet `fsharp-analyzers` i panelet **Terminal** eller i byggingen din; jeg prøvde det ikke.

## Typeleverandører {#type-providers}

Både kompilatoren og språkserveren laster inn en typeleverandør som et prosjekt refererer til. Jeg prøvde ikke en virkelig, for eksempel FSharp.Data, så jeg kan ikke si hvor godt fullføringen virker med den. En typeleverandør kjører kode fra pakken mens du redigerer. Åpne et slikt prosjekt bare hvis du [klarerer det](workspace-trust.md).

## Hva som ble prøvd {#what-was-tried}

På macOS med Apple silicon og .NET SDK 11, med språkserveren og feilsøkeren fra en testversjon av 6.0.0, men utenfor vinduet til IDE-en: alt om redigering, C#-prosjekt, formatering, feilsøking og uttrykk på denne siden, med en konsollapp på tre filer og et C#-bibliotek, og en kjøring av et testprosjekt med xUnit v3. Prosjektets egne tester dekker rekkefølgen på filene, navnene på testene, veien fra F# til C#- og Visual Basic-filer, tastene som tar en oppføring fra fullføringslisten, og sending av kode til F# Interactive med .NET 10 og 11.

I vinduet til IDE-en på Ubuntu, med tastatur og mus: fullføring, informasjon ved pekeren, hint og feilmarkeringer i et prosjekt og i et skript, `open`-linjen fra lyspæren, **Gå til definisjon** i F# og inn i en C#-fil, finn referanser, nytt navn, flytting av en fil, meldingen om Fantomas, sending av en linje til F# Interactive, et stoppunkt, lokale variabler, sammenligningene i **Overvåking**, å gå inn i C# og en kjøring av xUnit v3-tester, også med feilsøkeren. De andre oppføringene i lyspæren, filene fra **Legg til > Nytt element**, de grå navnene, det ekstra hakket etter Enter og `<-` er nyere enn kjøringen på macOS og ble ikke prøvd i vinduet. Tester dekker de to siste.
