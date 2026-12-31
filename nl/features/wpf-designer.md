---
title: 'WPF-designer voor Windows, macOS en Linux'
description: Een gratis, open-source visuele WPF-designer die ook op macOS en Linux draait. Sleep besturingselementen, stel eigenschappen en gebeurtenissen in en houd de XAML schoon.
---

# WPF-designer voor Windows, macOS en Linux

OpenDevelop heeft een visuele designer voor WPF-vensters. De afbeelding en de XAML staan naast elkaar, en een wijziging in de designer is een wijziging in het XAML-bestand.

![Een WPF-venster in de designer, met het venster Werkset ernaast](../../manual/images/designer-tools.png)

## Wat u kunt doen {#what-you-can-do}

- Sleep besturingselementen uit het venster **Werkset** naar het venster.
- Typ XAML en zie het ontwerp [meegaan terwijl u typt](../manual/designers.md#live-design).
- Selecteer een element in de afbeelding of in het **Overzicht** en wijzig het in het venster **Eigenschappen**.
- Voeg een gebeurtenis-handler toe: de designer schrijft het kenmerk in de XAML en de lege methode in de code. Dit werkt in C#, Visual Basic en F#.
- Zie een wijziging in een actief programma met XAML Hot Reload.

[Visuele designers](../manual/designers.md) in de handleiding bevat de stappen.

## Welke projecten waar werken {#which-projects-work-where}

| Uw project gebruikt | Windows | macOS en Linux |
|---|---|---|
| Microsoft WPF | Getekend door Microsoft WPF zelf | Niet getekend: Microsoft WPF draait alleen op Windows |
| [OpenAvalon](../ui-framework/README.md) | Ja | Ja |

OpenAvalon is een open-source framework dat WPF-programma’s op alle drie de systemen uitvoert. Voor veel programma’s is de wijziging de eerste regel van het projectbestand, en de XAML- en C#-bestanden blijven gelijk. [Een WPF-programma migreren](../ui-framework/migrating.md) laat het zien met een voorbeeld en noemt wat meer werk vraagt.

![Hetzelfde venster in de ontwerpweergave op macOS na de wijziging](../../ui-framework/images/wpf-after.png)

## Vragen {#questions}

### Is de designer gratis? {#is-the-designer-free}

Ja. OpenDevelop heeft de MIT-licentie, ook voor commercieel werk.

### Kan ik een WPF-venster op een Mac ontwerpen? {#can-i-design-a-wpf-window-on-a-mac}

Ja, als het project OpenAvalon gebruikt. [Uw eerste OpenAvalon-programma](../ui-framework/first-program.md) begint vanaf nul.

Volgende stap: [OpenDevelop installeren](../manual/installation.md).
