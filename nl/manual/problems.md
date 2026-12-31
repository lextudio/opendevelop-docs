# Fouten en taken

Twee vensters tonen de problemen en het openstaande werk in uw code: **Foutenlijst** voor wat de compiler heeft gevonden en **Takenlijst** voor commentaar zoals `TODO`. Zie [Bouwen](building.md) voor de build zelf.

Deze stappen zijn op macOS uitgeprobeerd in OpenDevelop 5.9.8 met het voorbeeld TipCalculator uit [Uw eerste OpenAvalon-programma](../ui-framework/first-program.md). Waar de tekst 6.0 vermeldt, heb ik het opnieuw uitgeprobeerd in een testversie van 6.0.0.

## Foutenlijst {#error-list}

![Het venster Foutenlijst met de drie knoppen](../../manual/images/error-list-pad.png)

Het venster heeft bovenaan drie knoppen. Elk toont hoeveel vermeldingen er zijn: **Fouten**, **Waarschuwingen** en **Berichten**. De tabel eronder heeft de kolommen `!` (het soort vermelding), **Regel**, **Beschrijving**, **Bestand** en **Pad**.

Twee vervolgkeuzelijsten beperken de lijst:

| Vervolgkeuzelijst | Keuzes |
|---|---|
| **Bereik** | Hele oplossing, Geopende documenten, Huidig project, Huidig document |
| **Bron** | Build + live-analyse, Alleen build, Alleen live-analyse |

Build-vermeldingen komen van de laatste build. Vermeldingen van live-analyse komen van de taalservice terwijl u typt. Een fout die beide melden, staat er één keer. In 6.0 heb ik het filter via de automatisering van de IDE gecontroleerd met één bouwfout, niet door uit de vervolgkeuzelijsten te kiezen.

Ik heb een foute regel in `Tip.cs` gezet:

```csharp
int broken = "text";
```

De editor onderstreept hem rood terwijl u typt. Na een build toonde het venster in 6.0 "1 Errors, 0 Warnings, 0 Messages" en één rij: "Cannot implicitly convert type 'string' to 'int' (CS0029)" met de regel en kolom. In 5.9.8 werd dezelfde fout twee keer vermeld, omdat `dotnet build` elke diagnose opnieuw in de slotsamenvatting afdrukt en de IDE beide regels las; 6.0 vermeldt hem één keer. De eerste poging gebruikte een project dat op macOS op Windows is gericht; daar stopte de build vroeg met een waarschuwing NETSDK1100, en ik heb `<EnableWindowsTargeting>true</EnableWindowsTargeting>` aan het project toegevoegd om bij de compiler te komen.

Open het venster met **Weergave > Foutenlijst**. Dubbelklikken op een vermelding gaat naar de code, zoals in [Bouwen](building.md#errors-and-output). In 6.0 opende dubbelklikken op de fout hierboven `Tip.cs` met de cursor op regel 7, kolom 18; de eerste klik selecteerde alleen de rij. In de Takenlijst werkte het ook, zoals hieronder te zien is.

## Takenlijst {#task-list}

![Het venster Takenlijst met een TODO en een HACK](../../manual/images/task-list.png)

Het venster **Takenlijst** verzamelt commentaar dat met een tag begint. Ik heb deze twee regels in `Tip.cs` gezet:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Het venster toonde beide met hun regel (7 en 8), de tekst en het bestand. De kolommen zijn `!`, **Regel**, **Beschrijving**, **Bestand** en **Pad**. Dubbelklikken op de rij `TODO` zette de cursor op regel 7, kolom 5, in de editor.

### Tags {#tags}

Bovenaan het venster is er één knop voor elke tag: `TODO`, `HACK`, `FIXME`, `UNDONE` en `NOTE`. Een ingedrukte knop toont het commentaar met die tag. Met `TODO` uitgeschakeld bevatte de lijst alleen de vermelding `HACK`. **Extra > Opties** heeft een pagina **Takenlijst** voor de tags zelf; zie [Opties](options.md). Die pagina toont de vijf tags in de **Lijst met tokens**, met het vak **Naam** en de knoppen **Toevoegen**, **Aanpassen** en **Verwijderen**. Typ een eigen tag in het vak en druk op **Toevoegen** om er een toe te voegen. In 6.0 heb ik `MYTAG` toegevoegd, en een commentaar `// MYTAG: three` verscheen in het venster. Ik heb hem via de automatisering van de IDE toegevoegd en de IDE niet opnieuw gestart om te zien dat hij blijft.

### Welk commentaar wordt gevonden {#which-comments-are-found}

In 6.0 heb ik dit commentaar uitgeprobeerd in een C#-bestand, in een bestand met de extensie `.vb`, in een bestand met de extensie `.txt` en in een XAML-bestand. Het venster was ingesteld op het huidige bestand:

| Commentaar | Vermeld |
|---|---|
| `// TODO: text` en `//TODO no space` | Ja |
| `int a; // TODO: text` na code | Ja |
| `//   TODO: text` met meerdere spaties | Ja |
| `// TODO` zonder tekst | Ja, met de tekst `TODO` |
| `var u = "http://x"; // TODO: y` | Ja |
| `// todo: text` in kleine letters | Nee |
| `/* TODO: text */` | Nee |
| `/// <summary>TODO: text</summary>` | Nee |
| `// not a TODO: text`, met de tag in het midden | Nee |
| `"TODO: text"` in een tekenreeks | Nee |
| `<!-- TODO: text -->` in XAML | Nee |
| `' TODO: text` en `REM TODO: text` in Visual Basic | Ja |
| `' HACK: text` in Visual Basic | Ja |
| `// TODO: text` in een `.txt`-bestand | Ja |

De tag moet dus het commentaar beginnen, in hoofdletters. In 5.9.8 werd het Visual Basic-commentaar niet gevonden en werd een regel met `//` in een tekenreeks vóór het commentaar niet vermeld; beide werken in 6.0. Een tab vóór de tag is niet opnieuw uitgeprobeerd.

### De lijst volgt niet elke bewerking {#the-list-does-not-follow-every-edit}

Toen ik `// TODO: live` en een laatste Enter in een bestand typte, verscheen de vermelding meteen. Toen ik daarna het typen ongedaan maakte, bleef de vermelding in de lijst staan en was de tekst verkeerd: ze toonde `TODO: liveusing System.ComponentModel;`, wat het oude commentaar aan de regel erna plakt. Ze verdween toen de bestanden opnieuw werden gescand, wat ik met een testopdracht deed. In 5.9.8 werd een bestand opnieuw gescand wanneer u het opende, er op Enter drukte en in enkele andere gevallen; ik heb niet gecontroleerd welke andere gevallen in 6.0 nog tellen. Het opslaan van het bestand is deze keer niet uitgeprobeerd. Open het bestand opnieuw als een vermelding verouderd is. In 5.9.8 werkte ook op Enter drukken in het bestand.

### Bereik {#scope}

Het vak links van de knoppen vermeldt waar het venster kijkt. Het toonde **Solution**. Het venster kent deze bereiken: oplossing, project, alle geopende bestanden, het huidige bestand, de naamruimte en de huidige klasse. Door het bereik op het huidige bestand te zetten, bleven beide vermeldingen staan, omdat beide commentaren in het geopende bestand staan. Ik heb het met een testopdracht ingesteld. De lijst met een klik openen en een vermelding kiezen veranderde in mijn test het bereik niet, dus ik kan niet zeggen hoe het zich met de muis gedraagt.
