# .NET MAUI-designer

De .NET MAUI-designer toont een MAUI-pagina als een afbeelding die u kunt wijzigen, op macOS, Windows en Linux.

> **Nieuw en preview.** De invoegtoepassing is onderdeel van release `v6.0.2` van [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) en werkt met OpenDevelop 6.0.0 en later. Installeer haar via **Beheer van invoegtoepassingen**, zoals [Extra invoegtoepassingen](extra-addins.md) beschrijft. De programma's die de pagina's tekenen, zijn aparte programma's onder de GPL 3.0; het pakket noemt hun broncode.

## Wat u nodig hebt {#what-you-need}

- **macOS:** niets meer.
- **Windows:** de [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 of later.

Zonder de Windows App Runtime of GTK kunt u de XAML van een pagina bewerken, maar ze wordt niet getekend.

## Een pagina ontwerpen {#design-a-page}

Open het `.xaml`-bestand van een MAUI-pagina en kies de weergave **Ontwerp**.

- Klik op een element om het te selecteren. Het paneel **Eigenschappen** en het **Document Outline** volgen mee.
- Sleep een element uit de **Werkset** naar de pagina.
- Sleep een element om het te verplaatsen. Sleep een greep om de grootte te wijzigen. In een stapelindeling verandert verplaatsen de volgorde.
- Verwijderen, knippen, kopiëren, plakken en ongedaan maken werken met de toetsen en het contextmenu.
- Dubbelklik op een tekst om deze ter plaatse te wijzigen.
- In de lijst boven de afbeelding staan de formaten van een telefoon, een tablet en een desktop, en het lichte en donkere thema.

Elke wijziging wordt naar de XAML van de pagina geschreven.

## Bekende problemen {#known-issues}

- Met de afbeelding en de XAML naast elkaar toont de XAML een wijziging pas nadat u erin klikt. De wijziging gaat niet verloren.
- MAUI-XAML heeft geen codeaanvulling.
- Voorbeelden in de Android-emulator en de iOS Simulator zijn niet inbegrepen.
- Op twee schermen met verschillende schaal kan de afbeelding op een ervan wazig lijken.

## Wat is geprobeerd {#what-was-tried}

De ontwikkelaars hebben de invoegtoepassing met Beheer van invoegtoepassingen geïnstalleerd in OpenDevelop 6.0.2 onder Ubuntu (ARM64). De pagina werd met GTK getekend, een knop werd geselecteerd, de tekst ervan gewijzigd en het bestand opgeslagen. Onder Windows hebben ze met de muis een knop geselecteerd, verplaatst en van grootte veranderd en een wijziging ongedaan gemaakt, met een build van vlak vóór de release. Onder macOS hebben ze een eerdere build in OpenDevelop 6.0.1 geprobeerd. Ik heb deze invoegtoepassing niet geprobeerd.
