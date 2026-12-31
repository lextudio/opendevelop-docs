---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon: välbekant WPF, fler möjligheter'
titleTemplate: false
description: Bygg .NET-program med en välbekant WPF-programmeringsmodell för skrivbord, mobiler och webben.
hero:
  name: OpenAvalon
  text: Välbekant WPF. Fler möjligheter.
  tagline: En välbekant programmeringsmodell för skrivbord, mobiler och webben. En distribution med öppen källkod av WPF och Windows Forms, som underhålls av LeXtudio.
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalons märke
  actions:
    - theme: brand
      text: Hämta paketen
      link: /sv/ui-framework/use-openavalon
    - theme: alt
      text: Utforska källkoden
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: Möt OpenAvalon
      link: /sv/openavalon/introducing
features:
  - title: Välbekant WPF
    details: Arbeta med XAML, kontroller, layouter, stilar och databindning i en välbekant .NET-programmodell.
  - title: Över plattformar
    details: Utforska Windows, macOS, Linux, iOS, Android och WebAssembly med en samordnad uppsättning paket.
  - title: XAML vid byggtid
    details: XAML-källgeneratorn skapar kod vid byggtid och erbjuder typade bindningssökvägar.
  - title: NativeAOT
    details: Kompilera programsökvägar som stöds i förväg och utforska inbyggd distribution.
  - title: Byggt för riktiga program
    details: OpenDevelop använder OpenAvalon för att ta sin WPF-baserade utvecklingsmiljö till Windows, macOS och Linux.
    link: /sv/openavalon/showcase
    linkText: Se exemplen
  - title: Öppen utveckling
    details: OpenAvalon bygger på Microsofts WPF och Windows Forms med öppen källkod, och på LibreWPF, LibreWinForms och ProGPU. LeXtudio underhåller det och tillför eget designarbete och egna patchar.
---

## Exempelgalleri {#showcase}

**OpenDevelop** är en hel utvecklingsmiljö för C# och .NET, med visuella designers, en felsökare och en terminal. Den växte fram ur SharpDevelop, som bara kördes på Windows. Med OpenAvalon körs den på Windows, macOS och Linux.

[![OpenDevelop med dess WPF-designer](../../manual/images/designer.png)](/sv/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer**, ett WPF-program från 2014 för .NET Framework, körs nu även på Linux och macOS.

[![Rehosted Workflow Designer, stoppad vid en brytpunkt i ett flödesschema](/openavalon/showcase/rehosted-workflow-designer.png)](/sv/openavalon/showcase#rehosted-workflow-designer)

*Bild: Andrei Oros.*

[Mer om dessa program](/sv/openavalon/showcase)

## Börja utforska {#start-exploring}

OpenAvalon-paketen är förhandsversioner på nuget.org. Funktioner och programkompatibilitet varierar mellan plattformar. Börja med [paketguiden](/sv/ui-framework/use-openavalon), läs [introduktionen](/sv/openavalon/introducing), bläddra bland [exemplen](https://github.com/lextudio/openavalon/tree/main/samples) och se [plattformsdetaljerna](/sv/ui-framework/openavalon) innan du väljer ett distributionsmål.

## En vy, många platser {#one-view-many-places}

OpenAvalon för WPF:s programmodell bortom ett enda skrivbord. Dess SDK samlar ramverket, de inbyggda plattformsvärdarna och grafikkomponenterna i en samordnad utgåva. [Utforska exempelprogrammen](https://github.com/lextudio/openavalon/tree/main/samples).

![OpenAvalons hälsoexempel körs på macOS, iOS, Android och webben](/openavalon/poster-preview184.png)

Detta är skärmbilder av samma hälsoexempel från en tidigare förhandsversion av OpenAvalon. Webbläsarbilden använder WebGPU. Instrumentpanelen använder demonstrationsdata och ger ingen medicinsk rådgivning. Den är anpassad från det plattformsoberoende exemplet XsgApp.

OpenAvalon är inte anslutet till eller godkänt av Microsoft.
