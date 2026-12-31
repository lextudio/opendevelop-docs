---
title: 'WPF-Designer für Windows, macOS und Linux'
description: Ein kostenloser visueller WPF-Designer mit offenem Quellcode, der auch unter macOS und Linux läuft. Ziehen Sie Steuerelemente, legen Sie Eigenschaften und Ereignisse fest und behalten Sie sauberes XAML.
---

# WPF-Designer für Windows, macOS und Linux

OpenDevelop hat einen visuellen Designer für WPF-Fenster. Bild und XAML stehen nebeneinander, und eine Änderung im Designer ist eine Änderung in der XAML-Datei.

![Ein WPF-Fenster im Designer, daneben der Bereich „Toolbox“](../../manual/images/designer-tools.png)

## Was Sie tun können {#what-you-can-do}

- Ziehen Sie Steuerelemente aus dem Bereich **Toolbox** auf das Fenster.
- Tippen Sie XAML und sehen Sie, wie der Entwurf [beim Tippen folgt](../manual/designers.md#live-design).
- Wählen Sie ein Element im Bild oder in der **Gliederung** aus und ändern Sie es im Bereich **Eigenschaften**.
- Fügen Sie einen Ereignishandler hinzu: Der Designer schreibt das Attribut in das XAML und die leere Methode in den Code. Das funktioniert in C#, Visual Basic und F#.
- Sehen Sie eine Änderung in einem laufenden Programm mit XAML Hot Reload.

[Visuelle Designer](../manual/designers.md) im Handbuch beschreibt die Schritte.

## Welche Projekte wo funktionieren {#which-projects-work-where}

| Ihr Projekt verwendet | Windows | macOS und Linux |
|---|---|---|
| Microsoft WPF | Wird von Microsoft WPF selbst gezeichnet | Wird nicht gezeichnet: Microsoft WPF läuft nur unter Windows |
| [OpenAvalon](../ui-framework/README.md) | Ja | Ja |

OpenAvalon ist ein Open-Source-Framework, das WPF-Programme auf allen drei Systemen ausführt. Für viele Programme betrifft die Änderung nur die erste Zeile der Projektdatei, und die XAML- und C#-Dateien bleiben gleich. [Ein WPF-Programm migrieren](../ui-framework/migrating.md) zeigt das an einem Beispiel und listet auf, was mehr Arbeit braucht.

![Dasselbe Fenster in der Entwurfsansicht unter macOS nach der Änderung](../../ui-framework/images/wpf-after.png)

## Fragen {#questions}

### Ist der Designer kostenlos? {#is-the-designer-free}

Ja. OpenDevelop steht unter der MIT-Lizenz, auch für kommerzielle Arbeit.

### Kann ich ein WPF-Fenster auf einem Mac entwerfen? {#can-i-design-a-wpf-window-on-a-mac}

Ja, wenn das Projekt OpenAvalon verwendet. [Ihr erstes OpenAvalon-Programm](../ui-framework/first-program.md) beginnt bei null.

Weiter: [OpenDevelop installieren](../manual/installation.md).
