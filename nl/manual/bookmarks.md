# Bladwijzers

Een bladwijzer markeert een regel waarnaar u wilt terugkeren. Het venster **Bladwijzers** toont ze allemaal, en de knoppen ervan springen van de ene naar de volgende.

Deze stappen zijn op macOS uitgeprobeerd in OpenDevelop 5.9.8 met het voorbeeld TipCalculator uit [Uw eerste OpenAvalon-programma](../ui-framework/first-program.md). Waar de tekst 6.0 vermeldt, heb ik het opnieuw uitgeprobeerd in een testversie van 6.0.0.

## Een bladwijzer instellen {#set-a-bookmark}

Zet de cursor op een regel en druk op Ctrl+K, Ctrl+K, of kies **Zoeken > Bladwijzer aan/uit**. In de marge links van het regelnummer verschijnt een bladwijzerpictogram. Druk nogmaals op de twee toetsen op dezelfde regel om het te verwijderen.

![Twee bladwijzers in Tip.cs en het venster Bladwijzers](../../manual/images/bookmarks.png)

In de test zijn met Ctrl+M, de toets van 6.0.0, bladwijzers ingesteld op de regels 10 en 21 van `Tip.cs`. Het pictogram verscheen op regel 10 en het venster **Bladwijzers** toonde `Tip.cs @line 10` en `Tip.cs @line 21`.

## Het venster Bladwijzers {#the-bookmarks-pad}

Het venster wordt geopend via het item **Extra** van het menu Venster. De werkbalk heeft vijf knoppen, van links naar rechts:

| Knop | Wat deze doet |
|---|---|
| Bladwijzer op de huidige regel plaatsen/verwijderen | Hetzelfde als Ctrl+K, Ctrl+K. |
| Ga naar vorige bladwijzer | Verplaatst de cursor naar de vorige bladwijzer. |
| Ga naar volgende bladwijzer | Verplaatst de cursor naar de volgende bladwijzer. |
| Bladwijzer verwijderen | Verwijdert de geselecteerde bladwijzer. |
| Alle bladwijzers in alle buffers verwijderen | Verwijdert elke bladwijzer, in alle geopende bestanden. |

Met de cursor op regel 1 verplaatste **Ga naar volgende bladwijzer** hem naar regel 10 en daarna naar regel 21, en **Ga naar vorige bladwijzer** verplaatste hem terug naar regel 10. De statusbalk toonde de regel. **Bladwijzer verwijderen** verwijderde de geselecteerde bladwijzer en behield de andere. **Alle bladwijzers in alle buffers verwijderen** maakte de lijst leeg. De toets op een regel die al een bladwijzer had, verwijderde deze.

Toen ik in 6.0 drie regels bovenaan het bestand toevoegde, schoof het pictogram in de marge mee met zijn regel. Het venster **Bladwijzers** volgde: bladwijzers die op de regels 12 en 21 stonden, werden na de bewerking vermeld als `@line 15` en `@line 24`. In 5.9.8 behield het venster de oude regelnummers. In de test toonde het venster de latere regel eerst, `@line 21` vóór `@line 12`, en `@line 24` vóór `@line 15`. Dubbelklikken op een vermelding in het venster is na zo’n bewerking niet uitgeprobeerd.

Het menu **Zoeken** heeft dezelfde opdrachten: **Bladwijzer aan/uit**, **Vorige bladwijzer**, **Volgende bladwijzer** en **Alle bladwijzers verwijderen**. Met het standaardtoetsenschema van 6.0.1 is de vorige bladwijzer Ctrl+K, Ctrl+P en de volgende Ctrl+K, Ctrl+N. Ik heb deze twee toetsen niet uitgeprobeerd.
