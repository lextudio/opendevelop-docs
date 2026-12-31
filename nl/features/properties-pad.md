---
title: 'Eigenschappeneditors voor WPF en Windows Forms op Windows, macOS en Linux'
description: Stel lettertypen, kleuren, kleurovergangen, afmetingen en marges in met de gratis IDE OpenDevelop zonder waarden met de hand te typen, voor WPF-vensters en Windows Forms-formulieren.
---

# Eigenschappeneditors voor WPF en Windows Forms

Het venster **Eigenschappen** van OpenDevelop toont wat u kunt wijzigen aan het element dat u in een ontwerp hebt geselecteerd. Vanaf 6.0.0 hebben lettertypen, kleuren en indeling daar eigen editors. Ze zien er voor een WPF-venster en een Windows Forms-formulier hetzelfde uit.

## Wat u kunt doen {#what-you-can-do}

- **Lettertype:** kies de familie, de grootte en de stijlen [op één plaats](../manual/designers.md#font-area).
- **Kleur:** kies een kleur of typ de getallen ervan [onder de eigenschap](../manual/designers.md#brush-area). Het ontwerp toont het meteen.
- **Kleurovergang:** geef een WPF-element een penseel met meerdere kleuren en verplaats ze in een balk.
- **Grootte en positie:** typ beide getallen [op één regel](../manual/designers.md#layout-area). WPF heeft knoppen voor de uitlijning in plaats van een positie.
- **Marge en opvulling:** gebruik een vak voor elke zijde, of typ `8,4` in één vak om alle vier in te stellen.
- **Gebeurtenissen:** typ de naam van een handler naast een gebeurtenis, en de designer [schrijft de methode](../manual/designers.md#event-names).

Eén keer **Ongedaan maken** neemt één wijziging terug.

## Wat er met uw code gebeurt {#what-becomes-of-your-code}

Het venster heeft geen eigen indeling. Een wijziging in een WPF-venster is een kenmerk of een element in de XAML. Een wijziging in een formulier is een regel in `InitializeComponent`, zoals deze voor een kleur met een naam:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Goed om te weten {#good-to-know}

- Windows Forms heeft in deze editor geen kleurovergangen of afbeeldingen, omdat de kleuren effen kleuren zijn.
- Voor WPF en Windows Forms van Microsoft werkt de ontwerpweergave alleen op Windows. Op macOS en Linux heeft het project [OpenAvalon](../ui-framework/migrating.md) nodig.
- Ik heb deze editors op macOS met Apple silicon uitgeprobeerd, met een testversie van 6.0.0. De handleiding vermeldt [wat is uitgeprobeerd en wat niet](../manual/designers.md#brush-area).

Zie ook de [WPF-designer](wpf-designer.md) en de [Windows Forms-designer](windows-forms-designer.md). Volgende stap: [OpenDevelop installeren](../manual/installation.md).
