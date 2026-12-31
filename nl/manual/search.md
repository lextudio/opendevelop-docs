# Zoeken

**Zoeken > Zoeken...** (Ctrl+Shift+F) opent het venster **Zoeken in bestanden**. Het zoekt tekst in de bestanden van uw oplossing en toont de overeenkomsten in het venster **Zoekresultaten**. Zie [Code bewerken](editor.md) voor het hernoemen van een symbool.

Deze stappen zijn op macOS uitgeprobeerd met het voorbeeld TipCalculator uit [Uw eerste OpenAvalon-programma](../ui-framework/first-program.md). Het venster en de opties zijn opnieuw uitgeprobeerd in een testversie van 6.0.0, zoals hieronder vermeld; eerdere tests zijn in 5.9.8 gedaan.

## Het venster Zoeken in bestanden {#the-find-in-files-window}

![Het venster Zoeken in bestanden](../../manual/images/find-in-files.png)

| Veld | Wat het doet |
|---|---|
| **Zoeken naar** | De tekst waarnaar wordt gezocht. De lijst onthoudt eerdere zoekopdrachten. |
| **Zoeken in** | Waar wordt gezocht: **Huidig document**, **Current Selection**, **All Open Documents**, **Whole Project** of **Whole Solution**. |
| **Bestandstypen** | Een patroon voor bestandsnamen, `*.*` bij het begin. |
| **Hoofdlettergevoelig** | Onderscheidt `Percent` van `percent`. Zonder deze optie komen beide overeen. |
| **Hele woorden** | Vindt de tekst alleen als heel woord. |
| **Reguliere expressies gebruiken** | Leest de tekst als een reguliere expressie. |

**Alles zoeken** voert de zoekopdracht uit en toont elke overeenkomst. **Volgende zoeken** is pas beschikbaar nadat u tekst hebt getypt. In 6.0 typte ik `Percent` en drukte drie keer op **Volgende zoeken**. Elke keer selecteerde de editor de volgende overeenkomst, zonder Hoofdlettergevoelig: `percent` op regel 8, `Percent` op regel 18 en `percent` op regel 20 van `Tip.cs`. Het venster bleef intussen open. Ik heb na het sluiten van het venster één keer F3 gestuurd vanuit een testhulpprogramma; de selectie bewoog niet, maar het hulpprogramma verzendt de toets mogelijk niet zoals een toetsenbord dat doet, dus F3 en **Zoeken > Volgende zoeken** zijn niet bevestigd.

De namen in **Zoeken in** komen uit de broncode van OpenDevelop; het venster toonde vijf vermeldingen en het zoeken in de hele oplossing is uitgeprobeerd. De opties zijn uitgeprobeerd met een testopdracht die dezelfde zoekopdracht op de geopende bestanden uitvoert, met een kopie van het voorbeeld met een bestand `Words.cs` waarvan de eerste regel `// Percent percent PERCENT PercentX xPercent` is:

- Zonder **Hoofdlettergevoelig** vond een zoekopdracht naar `Percent` alle schrijfwijzen, ook `PercentX` en `xPercent`. Met die optie alleen de exacte schrijfwijze.
- **Hele woorden** liet `PercentX` en `xPercent` weg. Met ook **Hoofdlettergevoelig** aan werd alleen het exacte hele woord gevonden.
- Met **Reguliere expressies gebruiken** vond `a.b` `a.b`, `a1b` en `a+b`. Zonder die optie alleen `a.b`. Een patroon met een ontbrekend haakje, `(`, gaf de fout "Invalid pattern '(' at offset 1. Not enough )'s." en geen resultaten.
- **Bestandstypen**: in 5.9.8 had dit veld in de test geen effect. In 6.0 vond dezelfde testopdracht, uitgevoerd voor de hele oplossing en voor de geopende bestanden, overeenkomsten in `.cs`- en `.xaml`-bestanden met `*.*` en met `*.cs;*.xaml`, alleen in `.cs`-bestanden met `*.cs`, alleen in `.xaml`-bestanden met `*.xaml`, en niets met `*.txt`. Daarna heb ik dezelfde patronen in het veld **Bestandstypen** van het venster zelf gezet en op **Alles zoeken** gedrukt. Het venster Zoekresultaten toonde 6 overeenkomsten voor `*.cs`, 2 voor `*.xaml`, 8 voor `*.cs;*.xaml` en geen voor `*.txt`.


## Het venster Zoekresultaten {#the-search-results-pad}

Druk op **Alles zoeken** en het venster **Zoekresultaten** wordt onderaan het venster geopend.

![Het venster Zoekresultaten met de overeenkomsten van Percent](../../manual/images/search-results.png)

De bovenste regel vermeldt waarnaar is gezocht en hoeveel overeenkomsten er in hoeveel bestanden zijn, bijvoorbeeld "Occurrences of 'Percent' (8 occurrences in 2 files)". Elke overeenkomst is een regel met de regel en kolom tussen haakjes, de tekst van de regel met de overeenkomst vet en het bestand. Zonder **Hoofdlettergevoelig** vond de zoekopdracht naar `Percent` ook `percent`.

Het item **Extra** van het menu Venster vermeldt het venster Zoekresultaten (niet uitgeprobeerd in deze versie). De twee knoppen met een pijl aan het einde van de werkbalk van het venster vouwen alle groepen uit en in. De twee knoppen met een zoekpictogram aan het begin zijn niet uitgeprobeerd.

## Vervangen {#replace}

**Zoeken > Vervangen...** (Ctrl+H) is hetzelfde venster voor het wijzigen van tekst. Ik heb de vervanging uitgeprobeerd met een testopdracht, die hetzelfde werk doet op de geopende tekst in de editor en het bestand niet opslaat:

- Een reguliere expressie met een groep, `foo\((\d+)\)` vervangen door `bar[$1]`, veranderde `foo(1)` in `bar[1]` en `foo(22)` in `bar[22]`.
- Met **Hoofdlettergevoelig** en **Hele woorden** veranderde het vervangen van `Percent` door `Q` alleen de ene losstaande `Percent`, niet `percent`, `PERCENT`, `PercentX` of `xPercent`.

Het venster zelf, met de knoppen **Vervangen** en **Alles vervangen**, is voor deze pagina niet geopend.
