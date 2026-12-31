# Bladwijzers

Een bladwijzer markeert een regel waarnaar u wilt terugkeren. Het venster **Bladwijzers** toont ze allemaal, en de knoppen ervan springen van de ene naar de volgende.

Deze stappen zijn op macOS uitgeprobeerd in OpenDevelop 5.9.8 met het voorbeeld TipCalculator uit [Uw eerste OpenAvalon-programma](../ui-framework/first-program.md). Waar de tekst 6.0 vermeldt, heb ik het opnieuw uitgeprobeerd in een testversie van 6.0.0.

## Een bladwijzer instellen {#set-a-bookmark}

Zet de cursor op een regel en druk op Ctrl+M, of kies **Zoeken > Bladwijzer aan/uit**. In de marge links van het regelnummer verschijnt een bladwijzerpictogram. Druk nogmaals op Ctrl+M op dezelfde regel om het te verwijderen.

![Twee bladwijzers in Tip.cs en het venster Bladwijzers](../../manual/images/bookmarks.png)

In de test zijn met Ctrl+M bladwijzers ingesteld op de regels 10 en 21 van `Tip.cs`. Het pictogram verscheen op regel 10 en het venster **Bladwijzers** toonde `Tip.cs @line 10` en `Tip.cs @line 21`.

## Het venster Bladwijzers {#the-bookmarks-pad}

Het venster wordt geopend via het item **Extra** van het menu Venster. De werkbalk heeft vijf knoppen, van links naar rechts:

| Knop | Wat deze doet |
|---|---|
| Bladwijzer op de huidige regel plaatsen/verwijderen | Hetzelfde als Ctrl+M. |
| Ga naar vorige bladwijzer | Verplaatst de cursor naar de vorige bladwijzer. |
| Ga naar volgende bladwijzer | Verplaatst de cursor naar de volgende bladwijzer. |
| Bladwijzer verwijderen | Verwijdert de geselecteerde bladwijzer. |
| Delete all bookmarks in all buffers | Verwijdert elke bladwijzer, in alle geopende bestanden. |

Met de cursor op regel 1 verplaatste **Ga naar volgende bladwijzer** hem naar regel 10 en daarna naar regel 21, en **Ga naar vorige bladwijzer** verplaatste hem terug naar regel 10. De statusbalk toonde de regel. **Bladwijzer verwijderen** verwijderde de geselecteerde bladwijzer en behield de andere. **Delete all bookmarks in all buffers** maakte de lijst leeg. Ctrl+M op een regel die al een bladwijzer had, verwijderde deze.

Toen ik in 6.0 drie regels bovenaan het bestand toevoegde, schoof het pictogram in de marge mee met zijn regel. Het venster **Bladwijzers** volgde: bladwijzers die op de regels 12 en 21 stonden, werden na de bewerking vermeld als `@line 15` en `@line 24`. In 5.9.8 behield het venster de oude regelnummers. In de test toonde het venster de latere regel eerst, `@line 21` vóór `@line 12`, en `@line 24` vóór `@line 15`. Dubbelklikken op een vermelding in het venster is na zo’n bewerking niet uitgeprobeerd.

Het menu **Zoeken** heeft dezelfde opdrachten: **Bladwijzer aan/uit**, **Vorige bladwijzer**, **Volgende bladwijzer** en **Alle bladwijzers verwijderen**. Het menu toont Ctrl+komma en Ctrl+punt voor de vorige en de volgende bladwijzer. In 6.0 heb ik Ctrl+punt twee keer en Ctrl+komma één keer als toetsaanslagen vanuit een testprogramma verzonden, met de cursor op een regel met een bladwijzer en een andere bladwijzer daaronder. De cursor ging niet naar de andere bladwijzer; de tekens `.` en `,` werden in het bestand getypt. Ik kan niet zeggen of de toetsen op een echt toetsenbord werken, omdat het testprogramma ze mogelijk niet op dezelfde manier verzendt als een toetsenbord.
