---
title: 'Windows Forms-designer för Windows, macOS och Linux'
description: En kostnadsfri visuell Windows Forms-designer med öppen källkod som även körs på macOS och Linux. Dra kontroller till ett formulär och behåll koden i filen Designer.cs.
---

# Windows Forms-designer för Windows, macOS och Linux

OpenDevelop har en visuell designer för Windows Forms. Den läser och skriver formulärets `.Designer.cs`-fil, så det finns inget eget format.

![Ett formulär i designern med en ny knapp markerad och dess egenskaper](../../manual/images/designer-properties.png)

## Vad du kan göra {#what-you-can-do}

- Dra kontroller från panelen **Verktygslåda** till ett formulär.
- Ändra dem i panelen **Egenskaper**; varje ändring blir en kodrad i `InitializeComponent`.
- Lägg till händelsehanterare från listan med händelser.
- Ange teckensnittet, dess storlek och dess stilar på ett ställe.
- Välj en bild bland projektets resurser. Formuläret visar den utan att du behöver bygga.
- Flytta och klistra in kontroller mellan behållare och formulär.
- Ange den text som en `ToolTip` eller en `ErrorProvider` ger en kontroll.

[Visuella designers](../manual/designers.md#windows-forms) i handboken beskriver stegen och anger vad som har provats på vilket system.

## På macOS och Linux {#on-macos-and-linux}

Microsofts Windows Forms körs endast i Windows. På macOS och Linux behöver designern ett projekt som använder OpenAvalon, ett ramverk med öppen källkod som kör Windows Forms där. För många program är det en rad i projektfilen. Se [Migrera ett Windows Forms-program](../ui-framework/migrating.md#windows-forms), som också listar vad som kräver mer arbete.

![Exempelprogrammets formulär i designvyn på macOS](../../ui-framework/images/winforms-after.png)

## Bra att veta {#good-to-know}

En ändring rör bara sina egna instruktioner, i den ordning som Visual Studio skriver dem. Committa ditt arbete innan du provar det på ett befintligt formulär.

Härnäst: [installera OpenDevelop](../manual/installation.md).
