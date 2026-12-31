---
title: 'WPF-designer för Windows, macOS och Linux'
description: En kostnadsfri visuell WPF-designer med öppen källkod som även körs på macOS och Linux. Dra kontroller, ange egenskaper och händelser och behåll ren XAML.
---

# WPF-designer för Windows, macOS och Linux

OpenDevelop har en visuell designer för WPF-fönster. Bilden och XAML-koden visas sida vid sida, och en ändring i designern är en ändring i XAML-filen.

![Ett WPF-fönster i designern, med panelen Verktygslåda bredvid](../../manual/images/designer-tools.png)

## Vad du kan göra {#what-you-can-do}

- Dra kontroller från panelen **Verktygslåda** till fönstret.
- Skriv XAML och se designen [följa med medan du skriver](../manual/designers.md#live-design).
- Markera ett element i bilden eller i **Disposition**, och ändra det i panelen **Egenskaper**.
- Lägg till en händelsehanterare: designern skriver attributet i XAML-koden och den tomma metoden i koden. Det fungerar i C#, Visual Basic och F#.
- Se en ändring i ett program som körs med XAML Hot Reload.

[Visuella designers](../manual/designers.md) i handboken beskriver stegen.

## Vilka projekt som fungerar var {#which-projects-work-where}

| Ditt projekt använder | Windows | macOS och Linux |
|---|---|---|
| Microsoft WPF | Ritas av Microsoft WPF självt | Ritas inte: Microsoft WPF körs endast i Windows |
| [OpenAvalon](../ui-framework/README.md) | Ja | Ja |

OpenAvalon är ett ramverk med öppen källkod som kör WPF-program på alla tre systemen. För många program gäller ändringen första raden i projektfilen, och XAML- och C#-filerna förblir desamma. [Migrera ett WPF-program](../ui-framework/migrating.md) visar det med ett exempel och listar vad som kräver mer arbete.

![Samma fönster i designvyn på macOS efter ändringen](../../ui-framework/images/wpf-after.png)

## Frågor {#questions}

### Är designern kostnadsfri? {#is-the-designer-free}

Ja. OpenDevelop har MIT-licensen, även för kommersiellt arbete.

### Kan jag designa ett WPF-fönster på en Mac? {#can-i-design-a-wpf-window-on-a-mac}

Ja, om projektet använder OpenAvalon. [Ditt första OpenAvalon-program](../ui-framework/first-program.md) börjar från ingenting.

Härnäst: [installera OpenDevelop](../manual/installation.md).
