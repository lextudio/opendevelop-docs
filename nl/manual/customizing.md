# Menu’s en werkbalken

U kunt de werkbalken tonen en verbergen, eigen werkbalken maken en wijzigen wat er in de menu’s, op de werkbalken en in de contextmenu’s staat. Dit is nieuw in OpenDevelop 6.0.1. Het geldt voor de desktopversie; de web-, Android- en iPad-versies hebben het niet.

## Het venster Aanpassen openen {#open}

Er zijn drie manieren:

- Kies **Extra > Aanpassen...**.
- Klik met de rechtermuisknop op een werkbalk of op de menurij en kies **Aanpassen...**.
- Klik op de pijl aan het einde van een werkbalk van het hoofdvenster, kies **Knoppen toevoegen of verwijderen** en daarna **Aanpassen...**.

Druk met het toetsenbord op Alt om naar de menubalk te gaan en daarna op Shift+F10 of de contextmenutoets. Hiermee opent u de lijst met werkbalken.

Een wijziging wordt meteen doorgevoerd, dus is er geen **Annuleren**. Sluit het venster met **Sluiten**.

## Werkbalken tonen, verbergen en toevoegen {#toolbars}

Het tabblad **Werkbalken** toont de werkbalken. Het selectievakje van een werkbalk toont of verbergt deze.

- **Nieuw...** maakt een eigen werkbalk.
- **Naam wijzigen...** en **Verwijderen** zijn voor uw eigen werkbalken.
- **Opnieuw instellen** herstelt een werkbalk van de IDE die u hebt gewijzigd. Het vraagt eerst om bevestiging.

De werkbalken in de vensters staan niet in deze lijst en u kunt ze niet wijzigen.

## Menu’s en werkbalken wijzigen {#commands}

Kies op het tabblad **Opdrachten** wat u wilt wijzigen: **Menubalk** met de menubalk of een van de submenu’s, **Werkbalk** met een werkbalk, of **Contextmenu** met een contextmenu. De lijst toont wat erin zit.

| Knop | Wat deze doet |
|---|---|
| **Opdracht toevoegen...** | Zet een opdracht vóór de geselecteerde vermelding. Kies deze uit een categorie of zoek ernaar. |
| **Verwijderen** | Haalt de geselecteerde vermelding weg. |
| **Omhoog**, **Omlaag** | Verplaatst de geselecteerde vermelding. |
| **Een groep beginnen** | Zet een scheidingslijn vóór de geselecteerde vermelding, of haalt deze weg. |
| **Selectie wijzigen** | Wijzigt de naam of het uiterlijk van de geselecteerde vermelding. Zie [hieronder](#modify). |
| **Alles opnieuw instellen** | Herstelt alle menu’s en werkbalken en verwijdert uw eigen werkbalken. Het vraagt eerst om bevestiging. |

De toets Delete haalt de geselecteerde vermelding ook weg, en Alt met de pijltoets omhoog of omlaag verplaatst haar.

U kunt de opdrachten van het hoofdmenu, van de werkbalken van het hoofdvenster en van de hulpvensters toevoegen. Een opdracht die alleen in een contextmenu bestaat, kan alleen aan dat menu worden toegevoegd.

Een submenu of een lijst die u weghaalt, komt alleen terug met **Alles opnieuw instellen**.

Een opdracht die u uit een menu of werkbalk haalt, behoudt de sneltoets. Kies **Toetsenbord...** om sneltoetsen te wijzigen; dit opent **Extra > Opties > Toetsenbord**. Zie [Sneltoetsen](shortcuts.md).

### Contextmenu’s {#context-menus}

De lijst met contextmenu’s bevat die van de teksteditor, van de tabbladen van de documenten, van de soorten vermeldingen in het venster **Projecten**, van het venster **Uitvoer**, de **Foutenlijst** en andere vensters, met hun submenu’s. U kunt vermeldingen toevoegen, verwijderen, verplaatsen en groeperen zoals in de menubalk. De contextmenu’s van het venster **Threads**, van de knopinfo van het foutopsporingsprogramma en van de Windows Forms-ontwerpfunctie staan niet in de lijst.

Een ander venster van de IDE dat open is, toont een wijziging na opnieuw opstarten, of nadat u daar de volgende keer iets wijzigt.

### Namen en uiterlijk {#modify}

Selecteer een vermelding en druk op **Selectie wijzigen**:

- **Naam...** geeft de vermelding een andere naam. Een `&` in de naam markeert de letter die de toegangstoets is.
- **Standaardstijl**, **Alleen tekst (altijd)**, **Alleen tekst (in menu's)** en **Afbeelding en tekst** bepalen wat wordt getoond. Een menu heeft alleen een naam.
- **Opnieuw instellen** herstelt de naam en het uiterlijk.

U kunt de afbeelding van een vermelding niet wijzigen.

## Knoppen van één werkbalk {#add-or-remove-buttons}

Klik op de pijl aan het einde van een werkbalk en kies **Knoppen toevoegen of verwijderen** om snel één werkbalk te wijzigen. Een vinkje toont wat op de werkbalk staat. De lijst blijft open, zodat u meerdere knoppen kunt wijzigen.

## Een werkbalk verplaatsen {#move}

Sleep een werkbalk aan de greep aan de linkerkant. U kunt hem overal in een rij plaatsen, ook vooraan, of in een eigen rij.

## Als alles verborgen is {#get-back}

Klik met de rechtermuisknop op de rij van de menubalk en kies **Aanpassen...**. Dit werkt ook wanneer alle werkbalken verborgen zijn en alle menu’s leeg zijn.

## Waar de wijzigingen worden bewaard {#where}

Uw wijzigingen staan in het bestand `CommandBars.xml` in de [instellingenmap](windows.md#where-layouts-are-stored). Het bevat alleen wat afwijkt van de IDE zoals ze is, zodat een latere versie eigen opdrachten kan toevoegen.
