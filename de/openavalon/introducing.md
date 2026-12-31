---
title: OpenAvalon vorgestellt
description: Lernen Sie OpenAvalon kennen, eine quelloffene Distribution von WPF und Windows Forms, die ein vertrautes Programmiermodell auf mehr Plattformen bringt.
---

# OpenAvalon vorgestellt

**Vertrautes WPF. Mehr Möglichkeiten.**

OpenAvalon ist eine quelloffene Distribution von WPF und Windows Forms, gepflegt von LeXtudio. Es vereint die Open-Source-Projekte LibreWPF, LibreWinForms und ProGPU und fügt unsere eigene Gestaltungsarbeit und Patches hinzu. Damit können Entwickler auf ihrer XAML- und .NET-Erfahrung aufbauen, auf dem Desktop, auf Mobilgeräten und im Web.

## Ein vertrauter Ausgangspunkt {#a-familiar-place-to-start}

Verwenden Sie XAML, Steuerelemente, Layouts, Stile und Datenbindung, um eine Anwendung zu erstellen. Erkunden Sie Windows, macOS und Linux auf dem Desktop, iOS und Android auf Mobilgeräten und WebAssembly im Browser. Dieselbe Ansicht kann über Ziele hinweg geteilt werden, während sich jede Anwendung an ihre Plattform und ihren Bildschirm anpasst.

OpenDevelop verwendet OpenAvalon für seine auf WPF basierende IDE unter Windows, macOS und Linux. Sie ist eine mit OpenAvalon gebaute Anwendung; Ihre kann es ohne OpenDevelop verwenden.

## Ein Weg zu neuen Möglichkeiten {#a-path-to-new-possibilities}

Der XAML-Quellgenerator verwandelt XAML zur Buildzeit in Code und unterstützt typisierte Bindungspfade. F#-Projekte können ebenfalls generiertes XAML verwenden. NativeAOT bietet für unterstützte Anwendungen einen Weg zur vorab kompilierten nativen Veröffentlichung, während der Browserhost WebGPU verwendet.

Die OpenAvalon-Pakete sind Vorschaureleases. API-Kompatibilität, Rendering, Barrierefreiheit, Drucken und Bereitstellungsunterstützung unterscheiden sich je nach Plattform und Anwendung; testen Sie die Pfade, die Ihr Projekt braucht. Die Entwicklung für Mobilgeräte und Browser erfordert deren Plattform-Workloads und Werkzeuge.

## Offen entwickelt {#built-in-the-open}

OpenAvalon baut auf Microsofts quelloffenem WPF und Windows Forms sowie auf LibreWPF, LibreWinForms und ProGPU auf. Wir übernehmen neue Arbeit aus diesen Projekten und bieten ihnen unsere Reparaturen und Verbesserungen zurück an. Wir danken ihren Maintainern und Mitwirkenden: Ohne sie gäbe es kein OpenAvalon.

Der eigene Code von OpenAvalon steht unter der [MIT-Lizenz](https://github.com/lextudio/openavalon/blob/main/LICENSE). Die [Hinweise zu Drittanbietern](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) listen die enthaltenen Projekte und ihre Lizenzen auf.

[Die Pakete holen](/de/ui-framework/use-openavalon) · [Den Quellcode durchsehen](https://github.com/lextudio/openavalon) · [Die Beispiele erkunden](https://github.com/lextudio/openavalon/tree/main/samples)
