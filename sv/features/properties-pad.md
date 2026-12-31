---
title: 'Egenskapsredigerare för WPF och Windows Forms på Windows, macOS och Linux'
description: Ställ in teckensnitt, färger, toningar, storlekar och marginaler i den kostnadsfria utvecklingsmiljön OpenDevelop utan att skriva värden för hand, för WPF-fönster och Windows Forms-formulär.
---

# Egenskapsredigerare för WPF och Windows Forms

Panelen **Egenskaper** i OpenDevelop visar vad du kan ändra på det element som du har markerat i en design. Från och med 6.0.0 har teckensnitt, färger och layout egna redigerare där. De ser likadana ut för ett WPF-fönster och för ett Windows Forms-formulär.

## Vad du kan göra {#what-you-can-do}

- **Teckensnitt:** välj familj, storlek och stilar [på ett ställe](../manual/designers.md#font-area).
- **Färg:** välj en färg, eller skriv dess tal, [under egenskapen](../manual/designers.md#brush-area). Designen visar den direkt.
- **Toning:** ge ett WPF-element en pensel med flera färger, och flytta dem i en stapel.
- **Storlek och position:** skriv båda talen [på en rad](../manual/designers.md#layout-area). WPF har knappar för justeringen i stället för en position.
- **Marginal och utfyllnad:** använd en ruta för varje sida, eller skriv `8,4` i en ruta för att ange alla fyra.
- **Händelser:** skriv namnet på en hanterare bredvid en händelse, så [skriver designern metoden](../manual/designers.md#event-names).

Ett **Ångra** tar tillbaka en ändring.

## Vad som händer med din kod {#what-becomes-of-your-code}

Panelen har inget eget format. En ändring i ett WPF-fönster är ett attribut eller ett element i XAML-koden. En ändring i ett formulär är en rad i `InitializeComponent`, till exempel den här för en färg med ett namn:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Bra att veta {#good-to-know}

- Windows Forms har inga toningar eller bilder i den här redigeraren, eftersom dess färger är enfärgade.
- För Microsofts WPF och Windows Forms fungerar designvyn endast i Windows. På macOS och Linux behöver projektet [OpenAvalon](../ui-framework/migrating.md).
- Jag har provat de här redigerarna på macOS med Apple silicon, med en testversion av 6.0.0. Handboken anger [vad som har provats och vad som inte har provats](../manual/designers.md#brush-area).

Se även [WPF-designern](wpf-designer.md) och [Windows Forms-designern](windows-forms-designer.md). Härnäst: [installera OpenDevelop](../manual/installation.md).
