---
title: 'Windows Forms-designer voor Windows, macOS en Linux'
description: Een gratis, open-source visuele Windows Forms-designer die ook op macOS en Linux draait. Sleep besturingselementen naar een formulier en bewaar de code in het Designer.cs-bestand.
---

# Windows Forms-designer voor Windows, macOS en Linux

OpenDevelop heeft een visuele designer voor Windows Forms. Deze leest en schrijft het `.Designer.cs`-bestand van het formulier, zodat er geen eigen indeling is.

![Een formulier in de designer met een nieuwe knop geselecteerd en de eigenschappen ervan](../../manual/images/designer-properties.png)

## Wat u kunt doen {#what-you-can-do}

- Sleep besturingselementen uit het venster **Werkset** naar een formulier.
- Wijzig ze in het venster **Eigenschappen**; elke wijziging wordt een regel code in `InitializeComponent`.
- Voeg gebeurtenis-handlers toe vanuit de lijst met gebeurtenissen.
- Stel het lettertype, de grootte en de stijlen op één plaats in.
- Kies een afbeelding uit de resources van het project. Het formulier toont haar zonder build.
- Verplaats en plak besturingselementen tussen containers en formulieren.
- Stel de tekst in die een `ToolTip` of een `ErrorProvider` aan een besturingselement geeft.

[Visuele designers](../manual/designers.md#windows-forms) in de handleiding bevat de stappen en vermeldt wat op welk systeem is uitgeprobeerd.

## Op macOS en Linux {#on-macos-and-linux}

Windows Forms van Microsoft draait alleen op Windows. Op macOS en Linux heeft de designer een project nodig dat OpenAvalon gebruikt, een open-source framework dat Windows Forms daar uitvoert. Voor veel programma’s is dat één regel in het projectbestand. Zie [Een Windows Forms-programma migreren](../ui-framework/migrating.md#windows-forms), waar ook staat wat meer werk vraagt.

![Het formulier van het voorbeeldprogramma in de ontwerpweergave op macOS](../../ui-framework/images/winforms-after.png)

## Goed om te weten {#good-to-know}

Een wijziging raakt alleen de eigen instructies aan, in de volgorde die Visual Studio schrijft. Commit uw werk voordat u het op een bestaand formulier probeert.

Volgende stap: [OpenDevelop installeren](../manual/installation.md).
