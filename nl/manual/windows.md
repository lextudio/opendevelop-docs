# Vensters, hulpvensters en indelingen

Het IDE-venster bestaat uit **vensters** rond de editor. Het venster Projecten, het venster Eigenschappen en het venster Uitvoer zijn vensters van dit soort. Een **indeling** is een rangschikking ervan.

Delen van deze pagina komen uit het lezen van de broncode van OpenDevelop en zijn niet in de IDE uitgeprobeerd. Die delen vermelden dat.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [OpenDevelop leren kennen](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Een venster weergeven en verbergen {#show-and-hide-a-pad}

Het menu **Weergave** toont de vensters: Werkset, Overzicht, Fouten, Takenlijst, Uitvoer, Eigenschappen (F4), Projecten, Pakketbeheerconsole en Miniatuurweergave van WPF-designer. Het item **Extra** eronder bevat er meer: Zoekresultaten, Bladwijzers, Definitieweergave, Unittests en XPath-query. Het item **Foutopsporing** bevat de vensters voor foutopsporing: Onderbrekingspunten, Aanroepstack, Console, Geladen modules, Lokale variabelen, Threads en Controle. **Terminal**, [C# Interactive en F# Interactive](interactive.md) staan ook in het menu Weergave.

Een venster dat niet open is, wordt niet in het IDE-venster getoond. Kies het item in het menu Weergave om het te tonen. De sluitknop in de titelbalk van een venster verbergt het weer. Een venster dat u hebt verborgen, opent weer aan zijn eigen kant, zoals de Terminal onderaan. In een nieuw IDE-venster is het venster Overzicht aan de linkerkant verborgen en zijn de vensters Zoekresultaten, Bladwijzers en Definitieweergave onderaan verborgen.

Volgens de broncode heeft de titelbalk van een venster drie knoppen:

- De pijl opent een menu met de opdrachten Zwevend, Losmaken naar venster, Koppelen, Automatisch verbergen en Verbergen. Controleer de exacte namen op het scherm.
- De speld schakelt automatisch verbergen in en uit. Een venster dat automatisch wordt verborgen, klapt in tegen de rand van het IDE-venster.
- Het kruisje sluit het venster.

Sleep een venster naar een andere kant van het IDE-venster of laat het zweven. De dockingbibliotheek ondersteunt dit en niets in OpenDevelop schakelt het uit; het is niet uitgeprobeerd. Er is geen opdracht die één venster terugzet.

Op macOS en Linux kunt u ook een venster of document naar een zwevend venster slepen, dat venster aan zijn enige tabblad verplaatsen en het weer koppelen, ook in een ander zwevend venster. Met Wayland op Linux kan een programma niet kiezen waar zijn vensters staan. Een zwevend venster gaat daarom weer open op een plek die het systeem kiest; de grootte, de koppeling en automatisch verbergen blijven behouden.

Wanneer u het laatste tabblad van een groep of venster sluit, wordt het document dat u daarvoor gebruikte actief, zodat de opdrachten van het menu **Venster** beschikbaar blijven.

## Indelingen {#layouts}

Een indeling is de rangschikking van de vensters, onder een naam opgeslagen. De indelingen staan in het menu **Venster** van OpenDevelop 6.0:

| Menu-item | Wat het doet |
|---|---|
| **Vensterindeling opslaan...** | Slaat de huidige rangschikking op onder een naam die u typt. |
| **Vensterindeling toepassen** | Een submenu. Het bevat **Standaardindeling**, **Decompilerindeling** en **Alleen documenten**, en daarna de indelingen die u hebt opgeslagen. |
| **Vensterindelingen beheren...** | Opent een venster voor uw opgeslagen indelingen. |
| **Vensterindeling terugzetten** | Gaat terug naar de standaardrangschikking. |

Vanaf 6.0.1 kiest u de aangevinkte indeling opnieuw om na **Alleen documenten** of een opgeslagen indeling uw eigen schikking terug te krijgen. Wijzigingen die u intussen in de vensters hebt aangebracht, gaan verloren.

De oudere werkbalklijst die **Standaardindeling** vermeldde en de vermelding **&lt;Edit&gt;** met het venster **Edit layouts** zitten niet in deze versie.

Deze stappen zijn uitgeprobeerd met een testversie van 6.0.0 op macOS via de automatisering van de IDE, die doet wat de menu-items doen zonder hun vensters. Ik heb **Vensterindeling opslaan...**, **Vensterindelingen beheren...** of het submenu **Vensterindeling toepassen** niet met de muis geopend; de namen in het submenu komen uit de menulijst van de automatisering:

- Met de vensters Projecten, Eigenschappen en Takenlijst open sloeg ik de indeling op als `Mine`. Daarna verborg ik elk venster. Het IDE-venster toonde alleen de werkbalken en het editorgebied. `Mine` toepassen bracht de drie vensters terug waar ze waren.
- **Alleen documenten** verborg elk venster op dezelfde manier.
- Een indeling een andere naam geven en verwijderen werkte, en de opgeslagen lijst volgde. Het toepassen van een naam die niet bestaat, meldde een fout en veranderde niets.
- **Vensterindeling terugzetten** zette de tabbladen Projecten, Unittests en Werkset weer links, het venster Eigenschappen rechts en hield de Takenlijst onderaan, zoals in de Standaardindeling. Het geopende venster Takenlijst bleef open.

Meer uit dezelfde versie:

- Een indeling die ik had opgeslagen, stond nog in de lijst nadat ik de IDE had gesloten en met dezelfde instellingenmap opnieuw had gestart, en het toepassen ervan meldde succes.
- Overschakelen naar de **Decompilerindeling** zette de tabbladen Projecten, Werkset en Unittests links, het venster Zoeken boven de editor, de tabbladen Eigenschappen en Chat rechts en de vensters Analyseren, Foutenlijst, Uitvoer en Takenlijst onderaan.
- Ik debugde een klein consoleprogramma tot een onderbrekingspunt. Tijdens de sessie heette de actieve indeling Debug, en nadat ik de sessie had gestopt was het weer Default.

Wat ik niet heb uitgeprobeerd: **Vensterindeling opslaan...** en **Vensterindelingen beheren...** met de muis openen. Toen ik die opdrachten vanuit de automatisering van de IDE uitvoerde, verscheen er geen venster, dus ik kon niet zien hoe ze eruitzien. De menu’s zelf zijn pop-upvensters waarop mijn testhulpprogramma niet kan klikken.

## Volledig scherm {#full-screen}

**Weergave > Volledig scherm** laat het IDE-venster het hele primaire scherm bedekken zonder kader. Kies het opnieuw om eruit te gaan. Er is geen sneltoets. Dit komt uit de broncode; hoe het er op macOS uitziet, is niet gecontroleerd.

## Waar indelingen worden bewaard {#where-layouts-are-stored}

De opgeslagen indelingen zijn bestanden in de map `layouts/saved` van de instellingenmap. Eén bestand, `Index.xml`, somt ze op, en elke indeling is een bestand met een gegenereerde naam, zoals `27bb7569974c484eadfeae97ace0019a.xml`. De ingebouwde rangschikking is `layouts/Default.xml`.

| Systeem | Instellingenmap |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Ik heb de bestanden alleen bekeken in de instellingenmap van een testuitvoering op macOS; de mappen voor Windows en Linux komen uit de broncode. De startoptie `-configdir:<folder>` verplaatst de hele instellingenmap.
