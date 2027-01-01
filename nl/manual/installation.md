---
description: Download en installeer OpenDevelop op Windows, macOS of Ubuntu, en kies de .NET-runtime en de SDK die het nodig heeft.
---

# OpenDevelop installeren

Wilt u OpenDevelop proberen zonder iets te installeren, open dan de [webversie](web.md) in Chrome of Edge. Dat is een preview, die niet zo stabiel is als de versie die u installeert.

## Wat u nodig hebt {#what-you-need}

- Een computer met Windows, macOS of Ubuntu. Zie [Ondersteunde systemen](#supported-systems). Versies voor [Android-tablets](../features/mobile-and-web.md#on-an-android-tablet) en [iPad](../features/mobile-and-web.md#on-the-ipad) komen binnenkort.
- De [.NET 11-runtime](https://dotnet.microsoft.com/download/dotnet/11.0), waarmee OpenDevelop zelf wordt uitgevoerd.
- Een .NET SDK, die uw projecten bouwt. Het installatieprogramma van de SDK bevat de bijbehorende runtime, dus de .NET 11 SDK dekt beide. Nieuwe projecten krijgen .NET 10 als doel als de runtime daarvan ook is geïnstalleerd, en anders de nieuwste versie die u hebt.
- Voor projecten die u al hebt: ze moeten [in SDK-stijl](projects.md#sdk-style) zijn. Oudere projectbestanden worden niet ondersteund.

## Ondersteunde systemen {#supported-systems}

| Systeem | Processor | Ondersteuning |
|---|---|---|
| Windows | x64, ARM64 | Officieel |
| macOS | Apple silicon | Officieel |
| Ubuntu 26.04 of nieuwer | x64, ARM64 | Officieel |
| Andere Linux-distributies | x64, ARM64 | Naar beste vermogen |

**Officieel** betekent dat we OpenDevelop voor dit systeem bouwen en testen, en werken aan de fouten die daar optreden.

**Naar beste vermogen** betekent dat OpenDevelop daar misschien werkt, maar dat we het er niet testen. De distributie heeft glibc 2.43 of nieuwer nodig. U kunt een fout melden, maar we beloven geen oplossing. Vermeld het in de melding als de fout ook op Ubuntu optreedt.

Wat deze handleiding over de IDE op Linux zegt, geldt voor Ubuntu.

## Downloaden en starten {#download-and-start}

Download het bestand voor uw systeem van de [pagina met releases](https://github.com/lextudio/OpenDevelop/releases) en lees de bekende problemen in de releaseopmerkingen.

**Windows.** Pak `OpenDevelop-win.7z` uit. Windows 11 opent `.7z`-bestanden zelf; voor oudere versies is 7-Zip nodig. Voer `OpenDevelop.exe` uit, of `OpenDevelopARM64.exe` op een ARM64-machine.

Bij de releases staat ook `OpenDevelop-setup.exe` voor Windows 11. Dit programma downloadt OpenDevelop, vraagt om een map en installeert het daar. Het neemt de nieuwste release. Voor een map in uw gebruikersprofiel zijn geen beheerdersrechten nodig. Het installatieprogramma installeert .NET niet: het waarschuwt wanneer de runtime ontbreekt. Zie [OpenDevelop starten op Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) als de IDE niet start.

**macOS.** Open `OpenDevelop-macos.dmg` en kopieer OpenDevelop naar de map Apps. De eerste keer vraagt macOS of een programma van internet mag worden geopend: kies **Open**. Vanaf versie 6.0.0 is OpenDevelop ondertekend en door Apple gecontroleerd.

Als macOS weigert een oudere versie te openen, verwijder dan de quarantainemarkering en start die opnieuw:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu en andere Linux-distributies.** Pak `OpenDevelop-linux-x64.tar.xz` of `OpenDevelop-linux-arm64.tar.xz` uit en voer het bestand `OpenDevelop` daarin uit. Start het niet, zie dan [OpenDevelop starten op Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) voor de bibliotheken die het nodig heeft.

Vanaf 6.0.1 vindt het startscript `OpenDevelop` ook een .NET SDK die niet op uw `PATH` staat, bijvoorbeeld in `~/.dotnet`. Als het geen .NET 11-runtime vindt, meldt het wat u moet installeren.

De dialoogvensters waarmee u bestanden en mappen opent of opslaat, gebruiken `zenity` of `kdialog`. Als geen van beide is geïnstalleerd, verschijnt zo’n dialoogvenster niet. Installeer er op Ubuntu een met `sudo apt install zenity`.

## De .NET SDK kiezen {#choose-the-net-sdk}

OpenDevelop compileert, debugt en test uw projecten met de SDK die is geselecteerd in **Extra > Opties > Algemeen > .NET SDK**. Standaard is dat de SDK die voor het hele systeem is geïnstalleerd.

De pagina toont de SDK’s die OpenDevelop vindt, tot en met .NET SDK 11. Wilt u een andere gebruiken, zoals een nieuwere SDK of een SDK die u in een map hebt uitgepakt, kies dan **Aangepast pad toevoegen...**.

### Buildtools op Windows {#build-tools}

Op Windows heeft dezelfde pagina de groep **Buildtools**. Die bepaalt welk programma uw .NET-projecten bouwt:

- **.NET-projecten bouwen met de .NET CLI**, de standaard.
- **.NET-projecten bouwen met de MSBuild van Visual Studio**. Herstellen, Bouwen, Opnieuw bouwen, Opschonen en Publiceren worden dan met dat programma uitgevoerd, met de SDK die u hierboven hebt gekozen. Publiceren is met deze keuze nog niet geprobeerd.

Daaronder kiest u de Visual Studio of Build Tools die u wilt gebruiken: **Automatisch**, die de nieuwste neemt, een uit de lijst of een map die u selecteert. [C++-projecten](cpp-projects.md), en projecten die ernaar verwijzen, hebben die altijd nodig, wat u hierboven ook kiest. Is de geselecteerde er niet meer, dan krijgt u een melding. OpenDevelop neemt geen andere in de plaats. Een wijziging geldt direct, zonder herstart.

Let bij MSBuild op het volgende:

- F#-projecten hebben de F#-compiler nodig, die u met de Visual Studio Installer toevoegt. Gebruik zonder die compiler de .NET CLI.
- Is de Visual Studio te oud voor de gekozen SDK, dan neemt OpenDevelop uit dezelfde map de nieuwste oudere SDK die deze Visual Studio kan gebruiken en die nieuw genoeg is voor uw projecten. Is die er niet, of legt `global.json` de SDK vast, dan meldt een bericht dat. Dit geval is niet geprobeerd.
- Een project met OpenAvalon heeft de OpenAvalon-versie nodig die bij OpenDevelop 6.0.1 hoort, of een nieuwere. Oudere versies bouwen niet met MSBuild.
- Een project met resources in een tweede taal kan stoppen met `MSB3086`. Zie [Problemen oplossen](troubleshooting.md#al-exe).

## Updates {#updates}

**Help > Controleren op updates** zoekt naar een nieuwere release. Als u wilt bijwerken, downloadt u de nieuwe versie en vervangt u de oude. Uw instellingen worden bewaard in een map van uw gebruikersaccount, niet in de programmamap.

::: tip Als u een releasekandidaat van 6.0.0 hebt
In RC9 en later biedt **Controleren op updates** de nieuwste versie aan. In RC8 en ouder wordt gemeld dat u de nieuwste versie hebt: download die dan zelf van de [pagina met releases](https://github.com/lextudio/OpenDevelop/releases).
:::

Als u OpenDevelop op Windows met `OpenDevelop-setup.exe` hebt geïnstalleerd, voer dat dan opnieuw uit om bij te werken. U kunt OpenDevelop verwijderen via **Instellingen > Apps** van Windows.

## Taal van de IDE {#language-of-the-ide}

Kies de taal van de menu’s en vensters in **Extra > Opties > Algemeen > Taal van de gebruikersinterface**. Naast het Engels zijn er 21: Chinees (vereenvoudigd en traditioneel), Duits, Fins, Frans, Hongaars, Italiaans, Japans, Koreaans, Nederlands, Noors, Pools, Portugees (Portugal en Brazilië), Roemeens, Russisch, Spaans (Spanje en Mexico), Tsjechisch, Turks en Zweeds.

Vanaf OpenDevelop 6.0.2 kunt u ook de taalknop aan het rechtereinde van de menurij gebruiken, links van **Aanmelden** of van uw GitHub-account. De knop toont de talen met hun eigen naam, met een vinkje bij de huidige, en uw keuze geldt meteen. De knop is bedoeld voor de muis. Gebruik met het toetsenbord de optiepagina.

Veel teksten zijn AI-vertalingen die nog door geen moedertaalspreker zijn gelezen. Vertel ons wat er niet klopt in de [issue van uw taal](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Volgende stap: [Uw eerste project](first-project.md).
