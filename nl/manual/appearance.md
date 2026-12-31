# Lettertypen, kleuren en thema’s

## Thema van de IDE {#theme-of-the-ide}

Kies het thema van de vensters en menu’s in **Extra > Opties > Algemeen > IDE-thema**: Visual Studio Licht, Donker of Blauw.

Op Windows volgen de titelbalken van het venster en de dialoogvensters het thema. Op Windows 10 zijn ze alleen licht of donker. Op Linux volgen ze het waar het bureaublad het programma laat kiezen. Dit heb ik niet uitgeprobeerd.

Ook de titelbalk van een dialoogvenster op macOS is licht of donker met het thema.

Op macOS bepaalt **Extra > Opties > Algemeen > macOS-venster** of het menu in de macOS-menubalk staat en of het venster doorschijnend is.

## Vragen en waarschuwingen {#message-boxes}

De vakken met vragen en waarschuwingen volgen het thema. Druk op Y of N om een ja-of-neevraag te beantwoorden, en op Ctrl+C om de tekst te kopiëren, bijvoorbeeld voor een foutrapport. Escape annuleert, maar een vraag met alleen **Ja** en **Nee** blijft open. Dit heb ik nog niet uitgeprobeerd.

## Lettertype van de editor {#editor-font}

Kies het lettertype en de grootte in **Extra > Opties > Teksteditor > Algemeen**. Op dezelfde pagina zet u ligaturen aan. Het lettertype van de editor verandert menu’s en vensters niet.

De standaard is OpenMono, dat met OpenDevelop wordt meegeleverd en dus niet hoeft te worden geïnstalleerd. De terminal heeft een eigen lettertype, in **Extra > Opties > Algemeen > Terminal**.

Installeer een ander lettertype eerst in het besturingssysteem:

- Windows: kies **Install** in het contextmenu van het lettertypebestand.
- macOS: open het bestand in Lettertypecatalogus.
- Linux: kopieer het bestand naar `~/.local/share/fonts` en voer `fc-cache` uit.

Start OpenDevelop opnieuw als het lettertype niet in de lijst staat. Kies een niet-proportioneel lettertype, anders lijnen de kolommen van de code niet uit. Tekens die het lettertype niet heeft, zoals Chinese tekens of emoji, worden in een ander lettertype getoond.

Let op

- Op Windows gebruikt OpenDevelop ClearType.
- Op macOS gebruikt OpenDevelop Core Text voor kleine tekst in de editor, menu’s en vensters.
- Op Linux gebruikt OpenDevelop FreeType. Als de FreeType-bibliotheek van het systeem ontbreekt, gebruikt OpenDevelop de ingebouwde renderer.

## Kleuren van de code {#colors-of-the-code}

**Extra > Opties > Teksteditor > Syntaxisthema** kiest de kleuren van de code in elk bestand met kleuren, ook C#. U kiest één thema voor de lichte IDE-thema’s en één voor de donkere. De editor wisselt ertussen met de IDE, en een nieuwe keuze wordt meteen toegepast.

| Voor | Thema’s |
|---|---|
| Lichte IDE-thema’s | AtomOneLight, HighContrastLight, Light, LightPlus (de standaard), QuietLight, SolarizedLight, VisualStudioLight |
| Donker IDE-thema | Abbys, AtomOneDark, Dark, DarkPlus (de standaard), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Het thema kleurt ook de namen die de taalservice kent, zoals klassen, methoden, parameters en velden.

### Uw eigen syntaxisthema’s {#your-own-syntax-themes}

Aangepaste syntaxisthema’s zijn nieuw in 6.0.0. Ze staan op de pagina **Extra > Opties > Teksteditor > Aangepaste syntaxisthema's**. Elk thema heeft een naam en wordt bewaard totdat u het verwijdert. Het verschijnt onder **Syntaxisthema** als "*name* (custom)", aan de lichte of de donkere kant.

Om enkele kleuren van een thema dat u mooi vindt te wijzigen:

1. Kies het thema onder **Syntaxisthema**.
2. Kies op **Aangepaste syntaxisthema's** de optie **Huidige kopiëren...** en geef de kopie een naam.
3. Kies **Kleuren bewerken...**. Elk item, zoals Comment, Keyword of class name, heeft een kleur (`#RRGGBB`), een vak **Vet** en **Opnieuw instellen**. Een lege kleur behoudt de kleur van het thema.
4. Kies de kopie onder **Syntaxisthema**.

Kies op **Aangepaste syntaxisthema's** de optie **Importeren...** en geef het thema een naam om een thema uit een andere editor over te nemen. Elke import maakt een nieuw thema. De import neemt over:

| Bestand | Opmerkingen |
|---|---|
| Visual Studio `.vssettings` | De kleuren van de code. De achtergrond van Plain Text bepaalt licht of donker. Kleuren die op automatisch staan, komen uit het thema Visual Studio Licht of Donker. |
| Visual Studio `.vstheme` | Alleen de kleuren van de Text Editor. De indeling kent geen vet, dus niets is vet. |
| VS Code-kleurenthema `.json` | Het `type` bepaalt licht of donker. Een soort code die het thema zonder kleur laat, krijgt de kleur van Light+ of Dark+, niet de kleur van gewone tekst. |

Een VS Code-extensie (`.vsix`) wordt niet gelezen. Pak deze uit en importeer het `.json`-bestand uit de map `themes`. Een `.tmTheme`-bestand wordt ook niet gelezen.

**Naam wijzigen** en **Verwijderen** staan op dezelfde pagina; Verwijderen vraagt eerst om bevestiging. Als u het thema in gebruik verwijdert, gaat de editor terug naar LightPlus of DarkPlus.

Deze stappen zijn gecontroleerd in een testversie van 6.0.0 op macOS via de automatisering van de IDE, niet met de hand. Het venster **Kleuren bewerken** zelf is niet geopend.

**Extra > Opties > Teksteditor > Markering** wijzigt de kleuren rond de code: de achtergrond en normale tekst, de selectie, regelnummers, markeringen en de kolomliniaal. De importknop neemt deze kleuren over uit een Visual Studio-`.vssettings`-bestand en negeert de kleuren van de code. De import is niet uitgeprobeerd.

Deze instellingen wijzigen alleen kleuren. Voltooiing, fouten en navigatie hangen er niet van af.

## Als een bestand geen kleuren heeft {#if-a-file-has-no-colors}

De taal van een bestand wordt herkend aan de extensie, dus controleer die eerst. Een oplossing in de Beperkte modus heeft alleen eenvoudige kleuring; zie [Uw eerste project](first-project.md#open-a-project-you-already-have).
