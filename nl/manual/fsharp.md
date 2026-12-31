---
description: F# in OpenDevelop. Voltooiing, de volgorde van bestanden, C#-verwijzingen, F# Interactive, scripts, tests en foutopsporing, en wat niet werkt.
---

# F#-projecten

OpenDevelop opent, bewerkt, bouwt, voert uit en debugt F#-projecten. De F#-ondersteuning wordt meegeleverd en heeft alleen de .NET SDK nodig. Deze pagina vertelt wat werkt en wat niet.

| Onderdeel | Ondersteuning |
|---|---|
| Projecten en [sjablonen](#create-a-project) | Ja |
| [Volgorde van de bestanden](#file-order) | Ja, getoond en gewijzigd in het venster **Projecten** |
| [Voltooiing, fouten, navigatie, naam wijzigen](#edit-code) | Ja |
| [Verwijzingen naar C#-projecten](#use-a-csharp-project) | Ja. De editor ziet wijzigingen in de C#-code na een build |
| [Opmaken](#format-code) | Met Fantomas, dat u zelf installeert |
| [F# Interactive](#interactive) | Ja |
| [Scripts (`.fsx`)](#scripts) | Gedeeltelijk: ze worden bewerkt als andere F#-bestanden en naar F# Interactive gestuurd. F5 voert ze niet uit |
| [Unittests](#test) | Ja, met Microsoft.Testing.Platform |
| [Foutopsporing](#debug) | Ja. Expressies worden in C# geschreven, met [drie operatoren van F#](#expressions) |
| [WPF-vensters](vb-fsharp-desktop.md#events-in-an-f-window) | Ja, met de designer |
| Windows Forms-designer | Nee. Schrijf het formulier in code |
| [Analyzers](#analyzers) van andere pakketten | Niet in de editor |
| [Typeproviders](#type-providers) | Niet met een echte uitgeprobeerd |
| Hot Reload van F#-code | Nee |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [F# leren](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Een project maken {#create-a-project}

Kies **Bestand > Nieuw > Oplossing** en zet het taalvak op F#. De lijst komt van de .NET SDK. SDK 11 heeft deze sjablonen voor F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** en de testprojecten van xUnit, NUnit en MSTest. OpenAvalon voegt een [WPF- en een Windows Forms-app](vb-fsharp-desktop.md#templates) toe.

De pagina **Compileren** van de projectopties bevat de instellingen van de F#-compiler, zie [Bouwen](building.md#project-options).

## De volgorde van de bestanden {#file-order}

F# compileert de bestanden van een project in de volgorde van het projectbestand. Een bestand kan alleen gebruiken wat in de bestanden erboven staat.

- Het venster **Projecten** toont de bestanden in deze volgorde.
- Klik met de rechtermuisknop op een bestand en kies **Omhoog** of **Omlaag** om dit te wijzigen. Een bestand gaat voorbij zijn buur, en voorbij een hele map als de buur een map is. Een bestand in een map blijft erin.
- Klik met de rechtermuisknop op het project en kies **Toevoegen > Nieuw item** om een bestand te maken, en daarna **F# Source File (.fs)** of **F# Script (.fsx)**.
- Een nieuw bestand komt boven de andere bestanden van zijn map. Verplaats het omlaag als het een ervan nodig heeft.

Als een naam uit een ander bestand "not defined" is, kijk dan eerst naar de volgorde. De editor volgt de nieuwe volgorde zonder herstart.

## Code bewerken {#edit-code}

| Werkt | Opmerkingen |
|---|---|
| Voltooiing en parameterhulp | Ook voor typen uit C#-projecten en pakketten. In een lijst die vanzelf is geopend, nemen Spatie en Enter niets over totdat u een letter typt; Tab wel |
| Fouten en waarschuwingen tijdens het typen | |
| Knopinfo bij aanwijzen | Type, documentatie en assembly van een naam |
| Naar de definitie, het type of de implementatie gaan | Ook in FSharp.Core |
| Verwijzingen zoeken, markeren, naam wijzigen | In alle bestanden van het F#-project |
| Aanroepers van een functie | |
| Typen in de regel, zoals `: float` na een naam | [Inlayhints](editor.md#hints-while-you-read) |
| Vouwen en vervaagde code die door `#if` wordt weggelaten | |
| Ongebruikte `open`-regels en ongebruikte namen in grijs | |
| Gloeilamp | Voegt de `open`-regel voor een onbekende naam toe, zoals `open System.Text` voor `StringBuilder`, of vervangt de naam door een vergelijkbare. Voegt de ontbrekende gevallen van een `match`, de ontbrekende velden van een record en de leden van een interface toe. Verwijdert onnodige haakjes |
| Enter | Na een regel die eindigt op `=`, `->`, `then`, `do` of een openingshaakje begint de volgende regel één stap verder naar rechts |

**Basissymbolen zoeken** en **Afgeleide symbolen zoeken** werken niet.

De kennis van de editor over F# komt van een taalserver, FsAutoComplete, die OpenDevelop bevat. Hij start niet zolang de map in de [Beperkte modus](workspace-trust.md) is.

## Een C#-project gebruiken {#use-a-csharp-project}

Een F#-project kan naar een C#-project verwijzen. In een F#-bestand kennen voltooiing, knopinfo, parameterhulp en foutmeldingen de C#-typen. **Ga naar definitie** op zo’n type of lid opent het C#-bestand van uw oplossing, en hetzelfde werkt voor een Visual Basic-project. Ook **Stap in** gaat van F# naar het C#-bestand.

**Bouw nadat u de C#-code hebt gewijzigd.** De editor leest de gebouwde bibliotheek van het C#-project. Een nieuwe C#-methode is in het F#-bestand "not defined" totdat u bouwt.

## Code opmaken {#format-code}

**Bewerken > Indeling > Opnieuw opmaken** (Ctrl+K, Ctrl+D) heeft [Fantomas](https://fsprojects.github.io/fantomas/) nodig, de formatter van F#. Zonder deze verandert er niets, en een bericht biedt aan om haar te installeren. U kunt haar ook zelf voor een oplossing installeren, in de map van de oplossing:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Gebruik `dotnet tool install --global fantomas` als u haar in elke oplossing wilt hebben. Ik heb de eerste manier uitgeprobeerd, maar niet de tweede en ook niet de knoppen van het bericht.

## F# Interactive {#interactive}

**Weergave > F# Interactive** opent `dotnet fsi` in het venster **Terminal**. Selecteer code in een F#-bestand en druk op Alt+Enter om die daar uit te voeren. [C# en F# Interactive](interactive.md) bevat de details.

F# Interactive kent uw project niet. Laad eerst wat u nodig hebt:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Scripts {#scripts}

Een `.fsx`-bestand heeft voltooiing, knopinfo en foutmarkeringen, ook buiten een project, en Alt+Enter stuurt de regels ervan naar F# Interactive. F5 start het niet: het venster **Foutenlijst** zegt dat losse bestanden niet worden ondersteund. Gebruik het venster **Terminal** om het hele script uit te voeren:

```bash
dotnet fsi script.fsx
```

In een script kunt u niet op een onderbrekingspunt stoppen. Zet de code daarvoor in een consoleproject. C# heeft hier meer: zie [op C#-bestanden gebaseerde apps](projects.md#file-based-apps).

## Testen {#test}

Het venster **Unittests** werkt met F# zoals met C#, als het testproject [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform) gebruikt. Kies voor een nieuw project **xUnit Test Project**, en in de opties daarvan xUnit **v3**. Tests zijn functies van een module of leden van een klasse, en het venster toont namen zoals deze zoals u ze hebt geschreven:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Geef de module een andere naam dan het project. Met xUnit v3 stopt een module `Tests` in een project `Tests` de build met fout FS0247.

## Foutopsporing {#debug}

[Foutopsporing](debugging.md) werkt zoals in C#: onderbrekingspunten, functieonderbrekingspunten, logboekberichten, stappen, de aanroepstack, een variabele wijzigen en uitzonderingen. Lokale variabelen tonen F#-waarden zoals F# ze schrijft, bijvoorbeeld:

| Waarde | Getoond als |
|---|---|
| Een record | `{ Name = "Ada" Age = 36 }`, met de velden eronder |
| Een geval van een union | `Circle 1.0` |
| Een option | `Some(Circle 1.0)` |
| Een lijst | `Length = 2` |

Na een stap uit een functie ziet u ook de waarde die ze teruggaf.

### Expressies in C# schrijven {#expressions}

**Controle**, **Snel controleren**, **Console** en de voorwaarden van onderbrekingspunten lezen C#, niet F#. Drie operatoren zijn die van F# terwijl het programma in F#-code is gepauzeerd:

| Operator | Betekenis |
|---|---|
| `n = 2` | Vergelijkt, zoals in F#. `n == 2` werkt ook |
| `n <> 2` | Niet gelijk. `n != 2` werkt ook |
| `n <- 2` | Geeft `n` de waarde 2 |

Schrijf al het andere in C#:

| In plaats van F# | Schrijf |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` of <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Andere beperkingen {#debug-limits}

- In een `async`-blok ziet u alleen de waarden die de rest van het blok nog gebruikt. Kijk in een `task`-blok onder `this` in **Lokale variabelen**, of voer de naam in bij **Controle**.
- De waarden aan het einde van elke regel, die C# heeft terwijl het programma is gepauzeerd, ontbreken in F#.

## Analyzers {#analyzers}

De editor markeert onnodige haakjes en code die door `#if` wordt weggelaten. Hij laadt geen F#-analyzers uit pakketten, zoals die welke met de FSharp.Analyzers SDK zijn gemaakt, en heeft geen optie om meer eigen controles aan te zetten. U kunt het hulpprogramma `fsharp-analyzers` nog wel in het venster **Terminal** of in uw build uitvoeren; dat heb ik niet uitgeprobeerd.

## Typeproviders {#type-providers}

Zowel de compiler als de taalserver laadt een typeprovider waarnaar een project verwijst. Ik heb geen echte uitgeprobeerd, zoals FSharp.Data, dus ik kan niet zeggen hoe goed voltooiing daarmee werkt. Een typeprovider voert tijdens het bewerken code van het pakket uit. Open zo’n project alleen als u het [vertrouwt](workspace-trust.md).

## Wat is uitgeprobeerd {#what-was-tried}

Op macOS met Apple silicon en .NET SDK 11, met de taalserver en de debugger van een testversie van 6.0.0, maar buiten het venster van de IDE: alle onderdelen voor bewerken, C#-project, opmaken, foutopsporing en expressies van deze pagina, met een console-app van drie bestanden en een C#-bibliotheek, en een uitvoering van een xUnit v3-testproject. De eigen tests van het project dekken de volgorde van de bestanden, de namen van tests, de weg van F# naar C#- en Visual Basic-bestanden, de toetsen die een vermelding uit de voltooiingslijst overnemen en het verzenden van code naar F# Interactive met .NET 10 en 11.

In het venster van de IDE op Ubuntu, met toetsenbord en muis: voltooiing, knopinfo, hints en foutmarkeringen in een project en in een script, de `open`-regel uit de gloeilamp, **Ga naar definitie** in F# en naar een C#-bestand, verwijzingen zoeken, naam wijzigen, een bestand verplaatsen, het bericht over Fantomas, een regel naar F# Interactive sturen, een onderbrekingspunt, lokale variabelen, de vergelijkingen in **Controle**, in C# stappen en een uitvoering van xUnit v3-tests, ook met de debugger. De andere vermeldingen van de gloeilamp, de bestanden uit **Toevoegen > Nieuw item**, de grijze namen, de extra stap na Enter en `<-` zijn nieuwer dan de uitvoering op macOS en zijn niet in het venster uitgeprobeerd. Tests dekken de laatste twee.
