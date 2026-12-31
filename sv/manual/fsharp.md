---
description: F# i OpenDevelop. Komplettering, filernas ordning, C#-referenser, F# Interactive, skript, tester och felsökning, och vad som inte fungerar.
---

# F#-projekt

OpenDevelop öppnar, redigerar, bygger, kör och felsöker F#-projekt. F#-stödet följer med och kräver bara .NET SDK. Den här sidan anger vad som fungerar och vad som inte gör det.

| Del | Stöd |
|---|---|
| Projekt och [mallar](#create-a-project) | Ja |
| [Filernas ordning](#file-order) | Ja, visas och ändras i panelen **Projekt** |
| [Komplettering, fel, navigering, namnbyte](#edit-code) | Ja |
| [Referenser till C#-projekt](#use-a-csharp-project) | Ja. Redigeraren ser ändringar i C#-koden efter ett bygge |
| [Formatering](#format-code) | Med Fantomas, som du installerar |
| [F# Interactive](#interactive) | Ja |
| [Skript (`.fsx`)](#scripts) | Delvis: de redigeras som andra F#-filer och skickas till F# Interactive. F5 kör dem inte |
| [Enhetstester](#test) | Ja, med Microsoft.Testing.Platform |
| [Felsökning](#debug) | Ja. Uttryck skrivs i C#, med [tre operatorer från F#](#expressions) |
| [WPF-fönster](vb-fsharp-desktop.md#events-in-an-f-window) | Ja, med designern |
| Windows Forms-designer | Nej. Skriv formuläret i kod |
| [Analysatorer](#analyzers) från andra paket | Inte i redigeraren |
| [Typleverantörer](#type-providers) | Inte provat med en riktig |
| Hot Reload av F#-kod | Nej |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Lär dig F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Skapa ett projekt {#create-a-project}

Välj **Arkiv > Nytt > Lösning** och ställ in språkrutan på F#. Listan kommer från .NET SDK. SDK 11 har dessa mallar för F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** och testprojekten för xUnit, NUnit och MSTest. OpenAvalon lägger till en [WPF-app och en Windows Forms-app](vb-fsharp-desktop.md#templates).

Sidan **Kompilering** i projektalternativen har F#-kompilatorns inställningar, se [Bygga](building.md#project-options).

## Filernas ordning {#file-order}

F# kompilerar filerna i ett projekt i projektfilens ordning. En fil kan bara använda det som finns i filerna ovanför.

- Panelen **Projekt** listar filerna i den ordningen.
- För att ändra den högerklickar du på en fil och väljer **Flytta upp** eller **Flytta ned**. En fil flyttas förbi sin granne, och förbi en hel mapp om grannen är en sådan. En fil i en mapp stannar kvar i den.
- För att skapa en fil högerklickar du på projektet och väljer **Lägg till > Nytt objekt**, sedan **F# Source File (.fs)** eller **F# Script (.fsx)**.
- En ny fil hamnar ovanför de andra filerna i sin mapp. Flytta ned den om den behöver någon av dem.

Om ett namn från en annan fil ”inte är definierat”, titta först på ordningen. Redigeraren följer den nya ordningen utan omstart.

## Redigera kod {#edit-code}

| Fungerar | Anmärkningar |
|---|---|
| Komplettering och parameterhjälp | Även för typer från C#-projekt och paket. I en lista som öppnats av sig själv tar Blanksteg och Retur ingenting förrän du skriver en bokstav; det gör däremot Tab |
| Fel och varningar medan du skriver | |
| Information vid hovring | Typ, dokumentation och sammansättning för ett namn |
| Gå till definitionen, typen eller implementeringen | Även in i FSharp.Core |
| Hitta referenser, markera, byta namn | I alla filer i F#-projektet |
| Anropare av en funktion | |
| Typer i raden, till exempel `: float` efter ett namn | [Infogade tips](editor.md#hints-while-you-read) |
| Vikning, och nedtonad kod som `#if` utelämnar | |
| Oanvända `open`-rader och oanvända namn i grått | |
| Glödlampan | Lägger till raden `open` för ett okänt namn, till exempel `open System.Text` för `StringBuilder`, eller ersätter namnet med ett liknande. Lägger till de saknade fallen i en `match`, de saknade fälten i en post och medlemmarna i ett gränssnitt. Tar bort onödiga parenteser |
| Retur | Efter en rad som slutar med `=`, `->`, `then`, `do` eller en inledande parentes börjar nästa rad ett steg längre till höger |

**Hitta bassymboler** och **Hitta härledda symboler** fungerar inte.

Redigerarens kunskap om F# kommer från en språkserver, FsAutoComplete, som ingår i OpenDevelop. Den startar inte så länge mappen är i [Begränsat läge](workspace-trust.md).

## Använd ett C#-projekt {#use-a-csharp-project}

Ett F#-projekt kan referera till ett C#-projekt. I en F#-fil känner komplettering, information vid hovring, parameterhjälp och fel till C#-typerna. **Gå till definition** på en sådan typ eller medlem öppnar C#-filen i din lösning, och detsamma gäller för ett Visual Basic-projekt. **Stega in** går också från F# in i C#-filen.

**Bygg när du har ändrat C#-koden.** Redigeraren läser det byggda biblioteket för C#-projektet. En ny C#-metod är ”inte definierad” i F#-filen tills du bygger.

## Formatera kod {#format-code}

**Redigera > Format > Formatera om** (Ctrl+K, Ctrl+D) kräver [Fantomas](https://fsprojects.github.io/fantomas/), formateraren för F#. Utan det ändras ingenting, och ett meddelande erbjuder att installera det. Du kan också installera det själv för en lösning, i lösningens mapp:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Vill du ha det i alla lösningar använder du `dotnet tool install --global fantomas` i stället. Jag provade det första sättet, men inte det andra, och inte meddelandets knappar.

## F# Interactive {#interactive}

**Visa > F# Interactive** öppnar `dotnet fsi` i panelen **Terminal**. Markera kod i en F#-fil och tryck på Alt+Enter för att köra den där. [C# och F# Interactive](interactive.md) har detaljerna.

F# Interactive känner inte till ditt projekt. Läs först in det du behöver:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Skript {#scripts}

En `.fsx`-fil har komplettering, information vid hovring och felmarkeringar, även utanför ett projekt, och Alt+Enter skickar dess rader till F# Interactive. F5 startar den inte: panelen **Fellista** säger att enskilda filer inte stöds. För att köra hela skriptet använder du panelen **Terminal**:

```bash
dotnet fsi script.fsx
```

Du kan inte stanna vid en brytpunkt i ett skript. Vill du det lägger du koden i ett konsolprojekt. C# har mer här: se [filbaserade C#-appar](projects.md#file-based-apps).

## Testa {#test}

Panelen **Enhetstester** fungerar med F# precis som med C#, om testprojektet använder [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). För ett nytt projekt väljer du **xUnit Test Project** och i dess alternativ xUnit **v3**. Tester är funktioner i en modul eller medlemmar i en klass, och panelen visar namn som det här så som du skrev dem:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Ge modulen ett annat namn än projektet. Med xUnit v3 stoppar en modul `Tests` i ett projekt `Tests` bygget med felet FS0247.

## Felsök {#debug}

[Felsökningen](debugging.md) fungerar som i C#: brytpunkter, funktionsbrytpunkter, loggmeddelanden, steg, anropsstacken, att ändra en variabel och undantag. Lokala variabler visar F#-värden så som F# skriver dem, till exempel:

| Värde | Visas som |
|---|---|
| En post | `{ Name = "Ada" Age = 36 }`, med dess fält nedanför |
| Ett fall i en union | `Circle 1.0` |
| En option | `Some(Circle 1.0)` |
| En lista | `Length = 2` |

Efter att du har stegat ut ur en funktion ser du även värdet som den returnerade.

### Skriv uttryck i C# {#expressions}

**Bevakning**, **Snabbövervakning**, **Konsol** och villkoren för brytpunkter läser C#, inte F#. Tre operatorer är F#:s medan programmet är pausat i F#-kod:

| Operator | Betydelse |
|---|---|
| `n = 2` | Jämför, som i F#. `n == 2` fungerar också |
| `n <> 2` | Inte lika med. `n != 2` fungerar också |
| `n <- 2` | Ger `n` värdet 2 |

Skriv allt annat i C#:

| I stället för F# | Skriv |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` eller <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Andra begränsningar {#debug-limits}

- I ett `async`-block ser du bara de värden som resten av blocket fortfarande använder. I ett `task`-block tittar du under `this` i **Lokala variabler**, eller anger namnet i **Bevakning**.
- Värdena i slutet av varje rad, som C# har medan programmet är pausat, saknas i F#.

## Analysatorer {#analyzers}

Redigeraren markerar onödiga parenteser och kod som `#if` utelämnar. Den läser inte in F#-analysatorer från paket, till exempel sådana som gjorts med FSharp.Analyzers SDK, och har inget alternativ för att slå på fler egna kontroller. Du kan ändå köra verktyget `fsharp-analyzers` i panelen **Terminal** eller i ditt bygge; det har jag inte provat.

## Typleverantörer {#type-providers}

Både kompilatorn och språkservern läser in en typleverantör som ett projekt refererar till. Jag har inte provat en riktig, till exempel FSharp.Data, så jag kan inte säga hur väl kompletteringen fungerar med den. En typleverantör kör kod från paketet medan du redigerar. Öppna ett sådant projekt bara om du [litar på det](workspace-trust.md).

## Vad som har provats {#what-was-tried}

På macOS med Apple silicon och .NET SDK 11, med språkservern och felsökaren från en testversion av 6.0.0, men utanför utvecklingsmiljöns fönster: alla delarna om redigering, C#-projekt, formatering, felsökning och uttryck på den här sidan, med en konsolapp med tre filer och ett C#-bibliotek, och en körning av ett xUnit v3-testprojekt. Projektets egna tester täcker filernas ordning, testernas namn, vägen från F# till C#- och Visual Basic-filer, tangenterna som tar en post i kompletteringslistan och att skicka kod till F# Interactive med .NET 10 och 11.

I utvecklingsmiljöns fönster på Ubuntu, med tangentbord och mus: komplettering, information vid hovring, tips och felmarkeringar i ett projekt och i ett skript, raden `open` från glödlampan, **Gå till definition** i F# och in i en C#-fil, hitta referenser, byta namn, flytta en fil, meddelandet om Fantomas, att skicka en rad till F# Interactive, en brytpunkt, lokala variabler, jämförelserna i **Bevakning**, att stega in i C# och en körning av xUnit v3-tester, även med felsökaren. De andra posterna från glödlampan, filerna från **Lägg till > Nytt objekt**, de grå namnen, det extra steget efter Retur och `<-` är nyare än körningen på macOS och har inte provats i fönstret. Tester täcker de två sista.
