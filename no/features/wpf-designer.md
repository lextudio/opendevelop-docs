---
title: 'WPF-designer for Windows, macOS og Linux'
description: En gratis, visuell WPF-designer med åpen kildekode, som også kjører på macOS og Linux. Dra kontroller, angi egenskaper og hendelser, og behold ryddig XAML.
---

# WPF-designer for Windows, macOS og Linux

OpenDevelop har en visuell designer for WPF-vinduer. Bildet og XAML-koden står side om side, og en endring i designeren er en endring i XAML-filen.

![Et WPF-vindu i designeren, med panelet Verktøykasse ved siden av](../../manual/images/designer-tools.png)

## Hva du kan gjøre {#what-you-can-do}

- Dra kontroller fra panelet **Verktøykasse** til vinduet.
- Skriv XAML, og se designen [følge med mens du skriver](../manual/designers.md#live-design).
- Merk et element i bildet eller i **Disposisjon**, og endre det i panelet **Egenskaper**.
- Legg til en hendelsesbehandler: Designeren skriver attributtet i XAML-koden og den tomme metoden i koden. Dette virker i C#, Visual Basic og F#.
- Se en endring i et kjørende program med XAML Hot Reload.

[Visuelle designere](../manual/designers.md) i brukerhåndboken har trinnene.

## Hvilke prosjekter virker hvor {#which-projects-work-where}

| Prosjektet ditt bruker | Windows | macOS og Linux |
|---|---|---|
| Microsoft WPF | Tegnes av selve Microsoft WPF | Tegnes ikke: Microsoft WPF kjører bare på Windows |
| [OpenAvalon](../ui-framework/README.md) | Ja | Ja |

OpenAvalon er et rammeverk med åpen kildekode som kjører WPF-programmer på alle tre systemene. For mange programmer er endringen den første linjen i prosjektfilen, og XAML- og C#-filene forblir de samme. [Flytte et WPF-program](../ui-framework/migrating.md) viser det med et eksempel og lister opp hva som krever mer arbeid.

![Det samme vinduet i designvisningen på macOS etter endringen](../../ui-framework/images/wpf-after.png)

## Spørsmål {#questions}

### Er designeren gratis? {#is-the-designer-free}

Ja. OpenDevelop har MIT-lisensen, også for kommersielt arbeid.

### Kan jeg designe et WPF-vindu på en Mac? {#can-i-design-a-wpf-window-on-a-mac}

Ja, hvis prosjektet bruker OpenAvalon. [Ditt første OpenAvalon-program](../ui-framework/first-program.md) starter fra ingenting.

Neste: [installer OpenDevelop](../manual/installation.md).
