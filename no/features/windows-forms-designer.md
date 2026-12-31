---
title: 'Windows Forms-designer for Windows, macOS og Linux'
description: En gratis, visuell Windows Forms-designer med åpen kildekode, som også kjører på macOS og Linux. Dra kontroller til et skjema og behold koden i Designer.cs-filen.
---

# Windows Forms-designer for Windows, macOS og Linux

OpenDevelop har en visuell designer for Windows Forms. Den leser og skriver `.Designer.cs`-filen til skjemaet, så det finnes ikke noe eget format.

![Et skjema i designeren med en ny knapp merket, og egenskapene til den](../../manual/images/designer-properties.png)

## Hva du kan gjøre {#what-you-can-do}

- Dra kontroller fra panelet **Verktøykasse** til et skjema.
- Endre dem i panelet **Egenskaper**; hver endring blir en kodelinje i `InitializeComponent`.
- Legg til hendelsesbehandlere fra listen over hendelser.
- Angi skriften, størrelsen og stilene på ett sted.
- Velg et bilde fra ressursene i prosjektet. Skjemaet viser det uten en bygging.
- Flytt og lim inn kontroller mellom beholdere og skjemaer.
- Angi teksten som en `ToolTip` eller en `ErrorProvider` gir til en kontroll.

[Visuelle designere](../manual/designers.md#windows-forms) i brukerhåndboken har trinnene og sier hva som ble prøvd på hvilket system.

## På macOS og Linux {#on-macos-and-linux}

Microsofts Windows Forms kjører bare på Windows. På macOS og Linux trenger designeren et prosjekt som bruker OpenAvalon, et rammeverk med åpen kildekode som kjører Windows Forms der. For mange programmer er det én linje i prosjektfilen. Se [Flytte et Windows Forms-program](../ui-framework/migrating.md#windows-forms), som også lister opp hva som krever mer arbeid.

![Skjemaet i eksempelprogrammet i designvisningen på macOS](../../ui-framework/images/winforms-after.png)

## Greit å vite {#good-to-know}

En endring berører bare sine egne setninger, i den rekkefølgen Visual Studio skriver dem. Sjekk inn arbeidet ditt før du prøver det på et eksisterende skjema.

Neste: [installer OpenDevelop](../manual/installation.md).
