---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon: vertrautes WPF, mehr Möglichkeiten'
titleTemplate: false
description: Erstellen Sie .NET-Anwendungen mit einem vertrauten WPF-Programmiermodell für Desktop, Mobilgeräte und das Web.
hero:
  name: OpenAvalon
  text: Vertrautes WPF. Mehr Möglichkeiten.
  tagline: Ein vertrautes Programmiermodell für Desktop, Mobilgeräte und das Web. Eine quelloffene Distribution von WPF und Windows Forms, gepflegt von LeXtudio.
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalon-Logo
  actions:
    - theme: brand
      text: Die Pakete holen
      link: /de/ui-framework/use-openavalon
    - theme: alt
      text: Den Quellcode erkunden
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: OpenAvalon kennenlernen
      link: /de/openavalon/introducing
features:
  - title: Vertrautes WPF
    details: Arbeiten Sie mit XAML, Steuerelementen, Layouts, Stilen und Datenbindung in einem vertrauten .NET-Anwendungsmodell.
  - title: Über Plattformen hinweg
    details: Erkunden Sie Windows, macOS, Linux, iOS, Android und WebAssembly mit einem abgestimmten Satz von Paketen.
  - title: XAML zur Buildzeit
    details: Der XAML-Quellgenerator erzeugt Code zur Buildzeit und bietet typisierte Bindungspfade.
  - title: NativeAOT
    details: Kompilieren Sie unterstützte Anwendungspfade im Voraus und erkunden Sie die native Bereitstellung.
  - title: Für echte Anwendungen gebaut
    details: OpenDevelop verwendet OpenAvalon, um seine auf WPF basierende IDE nach Windows, macOS und Linux zu bringen.
    link: /de/openavalon/showcase
    linkText: Die Beispiele ansehen
  - title: Offene Entwicklung
    details: OpenAvalon baut auf Microsofts quelloffenem WPF und Windows Forms sowie auf LibreWPF, LibreWinForms und ProGPU auf. LeXtudio pflegt es und fügt eigene Gestaltungsarbeit und Patches hinzu.
---

## Beispiele {#showcase}

**OpenDevelop** ist eine komplette IDE für C# und .NET mit visuellen Designern, einem Debugger und einem Terminal. Sie ist aus SharpDevelop hervorgegangen, das nur unter Windows lief. Mit OpenAvalon läuft sie unter Windows, macOS und Linux.

[![OpenDevelop mit seinem WPF-Designer](../../manual/images/designer.png)](/de/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer**, ein WPF-Programm von 2014 für das .NET Framework, läuft jetzt auch unter Linux und macOS.

[![Rehosted Workflow Designer, an einem Haltepunkt in einem Flussdiagramm angehalten](/openavalon/showcase/rehosted-workflow-designer.png)](/de/openavalon/showcase#rehosted-workflow-designer)

*Bild: Andrei Oros.*

[Mehr über diese Anwendungen](/de/openavalon/showcase)

## Erkunden Sie OpenAvalon {#start-exploring}

Die OpenAvalon-Pakete sind Vorschaureleases auf nuget.org. Funktionsumfang und Anwendungskompatibilität unterscheiden sich je nach Plattform. Beginnen Sie mit der [Paketanleitung](/de/ui-framework/use-openavalon), lesen Sie die [Einführung](/de/openavalon/introducing), stöbern Sie in den [Beispielen](https://github.com/lextudio/openavalon/tree/main/samples) und sehen Sie sich die [Plattformdetails](/de/ui-framework/openavalon) an, bevor Sie ein Bereitstellungsziel wählen.

## Eine Ansicht, viele Orte {#one-view-many-places}

OpenAvalon trägt das WPF-Anwendungsmodell über einen einzelnen Desktop hinaus. Sein SDK bringt Framework, native Plattformhosts und Grafikkomponenten in einem abgestimmten Release zusammen. [Erkunden Sie die Beispielanwendungen](https://github.com/lextudio/openavalon/tree/main/samples).

![OpenAvalon-Wellness-Showcase auf macOS, iOS, Android und im Web](/openavalon/poster-preview184.png)

Dies sind Aufnahmen desselben Wellness-Showcases aus einer früheren OpenAvalon-Vorschau. Das Browserbild verwendet WebGPU. Das Dashboard verwendet Demonstrationsdaten und gibt keine medizinischen Ratschläge. Es ist aus dem plattformübergreifenden XsgApp-Beispiel adaptiert.

OpenAvalon ist weder mit Microsoft verbunden noch von Microsoft unterstützt.
