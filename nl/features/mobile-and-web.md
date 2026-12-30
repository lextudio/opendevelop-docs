---
title: 'OpenDevelop in de browser, op Android-tablets en iPad'
description: Probeer de gratis IDE OpenDevelop in Chrome of Edge, zonder iets te installeren. Versies voor Android-tablets en iPad komen binnenkort. Wat elke versie kan en wat er ontbreekt.
---

# In de browser, op Android-tablets en iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop werkt ook **in een webpagina**: op [ide.opendevelop.net](https://ide.opendevelop.net/) staat een preview van de volgende versie. Versies voor **Android-tablets** en voor de **iPad** komen binnenkort. Ze zijn allemaal de echte IDE en geen kleinere kopie: dezelfde werkomgeving, editor en C#-service als op de desktop, getekend door [OpenAvalon](/openavalon/).

::: info De versies voor Android en iPad zijn nog niet beschikbaar
Ze kunnen nu nog niet worden gedownload en er is nog geen datum. Deze pagina beschrijft wat de ontwikkelversies doen. Dat kan vóór de eerste release nog veranderen.
:::

## In één oogopslag {#at-a-glance}

| | Desktop | Browser | Android-tablet | iPad |
|---|---|---|---|---|
| Status | Uitgebracht: [installeren](../manual/installation.md) | Preview: [openen](https://ide.opendevelop.net/) | Binnenkort | Binnenkort |
| Vereist | Windows, macOS op Apple silicon of Ubuntu, met .NET 11 | Chrome of Edge op een computer | Een ARM64-tablet met Android 11 of nieuwer | iPadOS 17 of nieuwer |
| C# bewerken met voltooiing en foutmarkeringen | Ja, ook Visual Basic | Ja, ook Visual Basic | Ja | Ja |
| Bouwen en NuGet-pakketten herstellen | Ja | Ja | Ja | Ja |
| WPF-designer | Ja | Ja | Ja | Nee |
| Windows Forms-designer | Ja | Ja | Nee | Nee |
| Console-, WPF- en Windows Forms-programma’s uitvoeren en debuggen | Ja | Ja | Ja | Ja |
| ASP.NET Core-programma’s uitvoeren en debuggen | [Ja](../../manual/web-projects.md) | Nee | Ja | Ja |
| Hot Reload | [Ja](../manual/debugging.md#change-code-while-it-runs) | Nee | Nee | Nee |
| Unittests | [Ja](../../manual/unit-testing.md) | Nee | xUnit.net v3 en MSTest | Nee |
| Een programma publiceren | [Ja](../../manual/publishing.md) | Nee | Niet geprobeerd | Niet geprobeerd |
| Git | Ja, met de Git van uw computer en elke server | Ja, Git zelf, met opslagplaatsen van GitHub | Ja, Git zelf | Ja, een Git die deel uitmaakt van de app |
| Chat met codeeragents | [Ja](../../manual/chat.md) | Nee | Nee | Nee |
| Terminal | Ja, met de shell van uw systeem | Ja, met een kleine set opdrachten | Ja, met de shell van Android | Ja, met een kleine set opdrachten |

## In de browser {#in-the-browser}

Open [ide.opendevelop.net](https://ide.opendevelop.net/) en de IDE is er. U hoeft niets te installeren, zelfs .NET niet: bij de pagina hoort een .NET SDK.

- **Probeer op elk moment een idee uit** in een nieuw project: een consoleprogramma, een WPF-venster, een Windows Forms-formulier of een bibliotheek, in C#, Visual Basic of F#. U hebt daarvoor [geen aanmelding en geen voorbereiding](../../manual/web.md#make-a-project) nodig.
- **Leer C# zonder een computer in te richten.** Beginners kunnen [een eerste programma schrijven, uitvoeren en debuggen](../../manual/web.md#learn-csharp) zonder Visual Studio, zonder Visual Studio Code en zonder .NET SDK.
- **Het is open source,** net als heel OpenDevelop, onder de MIT-licentie. Iedereen kan [de code](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) ophalen, wijzigen en een eigen kopie uitvoeren.
- **Het werkt in de pagina, niet op een server.** De IDE, de compilers en uw programma zijn WebAssembly in de sandbox van Chrome of Edge. De server verstuurt bestanden en geeft de verzoeken van Git door aan GitHub wanneer u Git gebruikt. De server [slaat niets op](../../manual/web.md#open-source). NuGet-pakketten komen rechtstreeks van nuget.org.
- **Het is gemaakt voor al het werk aan een programma:** maken, bewerken, ontwerpen, bouwen, uitvoeren en debuggen.
- **Open een opslagplaats van GitHub via het adres:** `https://ide.opendevelop.net/open/<owner>/<repository>` kloont de opslagplaats en opent de oplossing. U kunt uw wijzigingen met Git committen en pushen. Voor Git moet u zich [aanmelden bij GitHub](../../manual/web.md#github-sign-in); al het andere werkt zonder aanmelding.
- **Bouw, voer uit en debug consoleprogramma’s** in C#, Visual Basic en F#. Onderbrekingspunten met voorwaarden, stappen, de aanroepstack, variabelen en uitzonderingen werken.
- **Open een map van uw computer.** Wijzigingen gaan in beide richtingen. Bestanden die u niet in zo’n map bewaart, blijven in de browser, ook nadat u de pagina hebt gesloten, totdat u de gegevens van de site wist.
- **Ontwerp WPF-vensters en Windows Forms** van projecten die [OpenAvalon](/openavalon/) gebruiken, en voer het programma uit en debug het in een eigen tabblad of venster.

Wat ontbreekt: Chat, Hot Reload, `dotnet publish` en het uitvoeren van ASP.NET Core-programma’s. F#-bestanden hebben kleuren, maar geen voltooiing. Firefox en Safari worden niet ondersteund. Het eerste bezoek is een grote download en de SDK volgt wanneer u een project opent; de browser bewaart beide voor het volgende bezoek.

In de handleiding leest u bij [OpenDevelop in de browser](../../manual/web.md) hoe u begint, welke projecten kunnen worden uitgevoerd en waar uw bestanden staan. Wilt u zelf bepalen wanneer de webversie verandert, [zet deze dan op uw eigen server](../../manual/web-server.md).

## Op een Android-tablet {#on-an-android-tablet}

- **Bewerk en bouw** C#-projecten op de tablet zelf, met NuGet-pakketten. Voor het bouwen is geen computer en geen server nodig.
- **Ontwerp WPF-vensters** met aanraking: sleep een besturingselement uit de werkset, verplaats het en wijzig de eigenschappen.
- **Voer programma’s uit en debug ze**: console-, WPF-, Windows Forms- en ASP.NET Core-programma’s, en unittests van xUnit.net v3 en MSTest. Een programma met vensters bedekt de IDE zolang het wordt uitgevoerd.
- **Gebruik Git zelf**, in de IDE en in de terminal.
- **Gebruik de terminal**, met een rij toetsen zoals Esc, Tab en Ctrl die op het schermtoetsenbord ontbreken.

Wat ontbreekt: de Windows Forms-designer, F#-projecten, Hot Reload, Chat, en C# en F# Interactive.

Dit gaat over de IDE op een tablet. Wilt u met de desktop-IDE apps **voor** Android maken, zie dan [Android- en iOS-apps](../../features/mobile.md).

## Op de iPad {#on-the-ipad}

- **Bewerk, bouw en voer uit**: console-, WPF-, Windows Forms- en ASP.NET Core-programma’s op de iPad zelf. NuGet-pakketten werken en voor het bouwen is geen computer en geen server nodig.
- **Debug ze** met onderbrekingspunten, stappen, de aanroepstack en variabelen. Een programma met vensters wordt in een eigen venster naast de IDE geopend.
- **Gebruik Git** in de IDE en in de terminal. Het is een onderdeel van de app.
- **Open mappen van de app Bestanden** en wijzig de bestanden daar.
- **Bewerk XAML** met voltooiing.

Op een iPad moet alles in één app worden uitgevoerd. Daarom zijn er geen designers, geen F#-projecten, geen unittests, geen Hot Reload en geen Chat, en kunt u geen invoegtoepassingen installeren.

## Wat is geprobeerd {#what-was-tried}

De ontwikkelversies voor Android zijn uitgevoerd op een emulator, nog niet op een echte tablet, en die voor de iPad op één iPad met iPadOS 17. Dit zijn de resultaten van de ontwikkelaars; ik heb de twee versies voor deze pagina niet gebruikt. De openbare site van de webversie heb ik geprobeerd op een Mac met Apple silicon, in een browser op basis van Chromium: ik heb console- en WPF-programma’s in C# gebouwd, uitgevoerd en gedebugd, en een formulier in C# en een in Visual Basic ontworpen.
