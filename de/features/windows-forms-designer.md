---
title: 'Windows Forms-Designer für Windows, macOS und Linux'
description: Ein kostenloser visueller Windows Forms-Designer mit offenem Quellcode, der auch unter macOS und Linux läuft. Ziehen Sie Steuerelemente auf ein Formular und behalten Sie den Code in der Datei Designer.cs.
---

# Windows Forms-Designer für Windows, macOS und Linux

OpenDevelop hat einen visuellen Designer für Windows Forms. Er liest und schreibt die Datei `.Designer.cs` des Formulars, es gibt also kein eigenes Format.

![Ein Formular im Designer mit einer neuen ausgewählten Schaltfläche und deren Eigenschaften](../../manual/images/designer-properties.png)

## Was Sie tun können {#what-you-can-do}

- Ziehen Sie Steuerelemente aus dem Bereich **Toolbox** auf ein Formular.
- Ändern Sie sie im Bereich **Eigenschaften**; jede Änderung wird zu einer Codezeile in `InitializeComponent`.
- Fügen Sie Ereignishandler aus der Liste der Ereignisse hinzu.
- Legen Sie die Schriftart, ihre Größe und ihre Schriftschnitte an einer Stelle fest.
- Wählen Sie ein Bild aus den Ressourcen des Projekts. Das Formular zeigt es, ohne dass erstellt werden muss.
- Verschieben Sie Steuerelemente zwischen Containern und Formularen und fügen Sie sie ein.
- Legen Sie den Text fest, den ein `ToolTip` oder ein `ErrorProvider` einem Steuerelement gibt.

[Visuelle Designer](../manual/designers.md#windows-forms) im Handbuch beschreibt die Schritte und sagt, was auf welchem System ausprobiert wurde.

## Unter macOS und Linux {#on-macos-and-linux}

Microsofts Windows Forms läuft nur unter Windows. Unter macOS und Linux braucht der Designer ein Projekt, das OpenAvalon verwendet, ein Open-Source-Framework, das Windows Forms dort ausführt. Für viele Programme ist das eine Zeile in der Projektdatei. Siehe [Ein Windows Forms-Programm migrieren](../ui-framework/migrating.md#windows-forms), das auch auflistet, was mehr Arbeit braucht.

![Das Formular des Beispielprogramms in der Entwurfsansicht unter macOS](../../ui-framework/images/winforms-after.png)

## Gut zu wissen {#good-to-know}

Eine Änderung berührt nur ihre eigenen Anweisungen, in der Reihenfolge, die Visual Studio schreibt. Committen Sie Ihre Arbeit, bevor Sie es an einem vorhandenen Formular ausprobieren.

Weiter: [OpenDevelop installieren](../manual/installation.md).
