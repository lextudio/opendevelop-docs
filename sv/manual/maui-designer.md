# .NET MAUI-designern

.NET MAUI-designern visar en MAUI-sida som en bild som du kan ändra, på macOS, Windows och Linux.

> **Nytt och i förhandsversion.** Tillägget ingår i utgåva `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) och fungerar med OpenDevelop 6.0.0 och senare. Installera det från **Tilläggshanteraren**, enligt beskrivningen i [Extra tillägg](extra-addins.md). Programmen som ritar sidorna är separata program under GPL 3.0; paketet anger deras källkod.

## Det här behöver du {#what-you-need}

- **macOS:** inget mer.
- **Windows:** [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 eller senare.

Utan Windows App Runtime eller GTK kan du redigera en sidas XAML, men den ritas inte.

## Designa en sida {#design-a-page}

Öppna `.xaml`-filen för en MAUI-sida och välj vyn **Design**.

- Klicka på ett element för att markera det. Panelen **Egenskaper** och **Document Outline** följer med.
- Dra ett element från **Verktygslåda** till sidan.
- Dra ett element för att flytta det. Dra ett handtag för att ändra storleken. I en stacklayout ändrar en flytt ordningen.
- Ta bort, klipp ut, kopiera, klistra in och ångra fungerar med tangenterna och snabbmenyn.
- Dubbelklicka på en text för att ändra den på plats.
- Listan ovanför bilden har storlekarna för en telefon, en surfplatta och en dator, samt det ljusa och det mörka temat.

Varje ändring skrivs till sidans XAML.

## Kända problem {#known-issues}

- Med bilden och XAML sida vid sida visar XAML en ändring först när du klickar i den. Ändringen går inte förlorad.
- MAUI XAML har ingen komplettering.
- Förhandsgranskningar i Android-emulatorn och iOS Simulator ingår inte.
- På två skärmar med olika skalning kan bilden se suddig ut på en av dem.

## Vad som har provats {#what-was-tried}

Utvecklarna installerade tillägget med Tilläggshanteraren i OpenDevelop 6.0.2 på Ubuntu (ARM64). Sidan ritades med GTK, en knapp markerades, dess text ändrades och filen sparades. På Windows använde de musen för att markera, flytta och ändra storlek på en knapp och för att ångra, med ett bygge från strax före utgåvan. På macOS provade de ett tidigare bygge i OpenDevelop 6.0.1. Jag har inte provat det här tillägget.
