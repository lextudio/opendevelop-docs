---
description: Last ned og installer OpenDevelop på Windows, macOS eller Ubuntu, og velg .NET-kjøretiden og SDK-en som det trenger.
---

# Installere OpenDevelop

Hvis du vil prøve OpenDevelop uten å installere noe, åpner du [nettversjonen](web.md) i Chrome eller Edge. Den er en forhåndsversjon og ikke så stabil som versjonen du installerer.

## Hva du trenger {#what-you-need}

- En datamaskin med Windows, macOS eller Ubuntu. Se [Støttede systemer](#supported-systems). Versjoner for [Android-nettbrett](../features/mobile-and-web.md#on-an-android-tablet) og [iPad](../features/mobile-and-web.md#on-the-ipad) kommer snart.
- [.NET 11-kjøretiden](https://dotnet.microsoft.com/download/dotnet/11.0), som kjører selve OpenDevelop.
- En .NET SDK, som bygger prosjektene dine. Installasjonsprogrammet for SDK-en inneholder den tilhørende kjøretiden, så .NET 11 SDK dekker begge deler. Nye prosjekter har .NET 10 som mål hvis den kjøretiden også er installert, og ellers den nyeste versjonen du har.
- For prosjekter som du allerede har: De må være i [SDK-stil](projects.md#sdk-style). Eldre prosjektfiler støttes ikke.

## Støttede systemer {#supported-systems}

| System | Prosessor | Støtte |
|---|---|---|
| Windows | x64, ARM64 | Offisiell |
| macOS | Apple silicon | Offisiell |
| Ubuntu 26.04 eller nyere | x64, ARM64 | Offisiell |
| Andre Linux-distribusjoner | x64, ARM64 | Etter beste evne |

**Offisiell** betyr at vi bygger og tester OpenDevelop for dette systemet, og arbeider med feilene som oppstår der.

**Etter beste evne** betyr at OpenDevelop kanskje kjører der, men at vi ikke tester det. Distribusjonen trenger glibc 2.43 eller nyere. Du kan rapportere en feil, men vi lover ikke å rette den. Hvis feilen også oppstår på Ubuntu, må du skrive det i rapporten.

Det som denne håndboken sier om utviklingsmiljøet på Linux, gjelder for Ubuntu.

## Laste ned og starte {#download-and-start}

Last ned filen for systemet ditt fra [siden med utgivelser](https://github.com/lextudio/OpenDevelop/releases), og les de kjente problemene i produktmerknadene.

**Windows.** Pakk ut `OpenDevelop-win.7z`. Windows 11 åpner selv `.7z`-filer; eldre versjoner trenger 7-Zip. Kjør `OpenDevelop.exe`, eller `OpenDevelopARM64.exe` på en ARM64-maskin.

Utgivelsene har også `OpenDevelop-setup.exe` for Windows 11. Programmet laster ned OpenDevelop, ber om en mappe og installerer det der. Det tar den nyeste utgivelsen. En mappe i brukerprofilen din krever ikke administratorrettigheter. Installasjonsprogrammet installerer ikke .NET: Det advarer når kjøretiden mangler. Se [Starte OpenDevelop på Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) hvis utviklingsmiljøet ikke starter.

**macOS.** Åpne `OpenDevelop-macos.dmg` og kopier OpenDevelop til Programmer-mappen. Første gang spør macOS om et program fra internett skal åpnes: velg **Åpne**. Fra og med versjon 6.0.0 er OpenDevelop signert og kontrollert av Apple.

Hvis macOS nekter å åpne en eldre versjon, fjerner du karantenemerket og starter den på nytt:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu og andre Linux-distribusjoner.** Pakk ut `OpenDevelop-linux-x64.tar.xz` eller `OpenDevelop-linux-arm64.tar.xz` og kjør filen `OpenDevelop` i den. Hvis det ikke starter, kan du se [Starte OpenDevelop på Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) for å finne bibliotekene som trengs.

Fra 6.0.1 finner startskriptet `OpenDevelop` også en .NET SDK som ikke ligger i `PATH`, for eksempel i `~/.dotnet`. Hvis det ikke finner noen .NET 11-kjøretid, sier det hva du må installere.

Dialogboksene som åpner eller lagrer filer og mapper, bruker `zenity` eller `kdialog`. Hvis ingen av dem er installert, vises ingen slik dialogboks. På Ubuntu installerer du en av dem med `sudo apt install zenity`.

## Velge .NET SDK {#choose-the-net-sdk}

OpenDevelop kompilerer, feilsøker og tester prosjektene dine med SDK-en som er valgt i **Verktøy > Alternativer > Generelt > .NET SDK**. Standard er SDK-en som er installert for hele systemet.

Siden viser SDK-ene som OpenDevelop finner, til og med .NET SDK 11. Hvis du vil bruke en annen, for eksempel en nyere SDK eller en som du har pakket ut til en mappe, velger du **Legg til egendefinert bane...**.

### Byggeverktøy på Windows {#build-tools}

På Windows har den samme siden gruppen **Byggeverktøy**. Den angir hvilket program som bygger .NET-prosjektene dine:

- **Bygg .NET-prosjekter med .NET CLI**, standardvalget.
- **Bygg .NET-prosjekter med MSBuild fra Visual Studio**. Gjenoppretting, bygging, ombygging, rensing og publisering kjøres da med dette programmet, med SDK-en du valgte ovenfor. Publisering er ikke prøvd med dette valget.

Under velger du hvilken Visual Studio eller Build Tools som skal brukes: **Automatisk**, som tar den nyeste, en fra listen eller en mappe du velger. [C++-prosjekter](cpp-projects.md), og prosjekter som refererer til et, trenger den alltid, uansett hva du valgte ovenfor. Hvis den du valgte ikke finnes lenger, får du en melding. OpenDevelop bruker ikke en annen i stedet. En endring gjelder med en gang, uten omstart.

Merk følgende med MSBuild:

- F#-prosjekter trenger F#-kompilatoren, som du legger til med Visual Studio Installer. Bruk ellers .NET CLI.
- Hvis Visual Studio er for gammel for den valgte SDK-en, tar OpenDevelop den nyeste eldre SDK-en i samme mappe som denne Visual Studio kan bruke, og som er ny nok for prosjektene dine. Hvis ingen finnes, eller `global.json` låser SDK-en, vises en melding. Dette tilfellet er ikke prøvd.
- Et prosjekt som bruker OpenAvalon, trenger OpenAvalon-versjonen som følger med OpenDevelop 6.0.1, eller en nyere. Eldre versjoner kan ikke bygges med MSBuild.
- Et prosjekt med ressurser på et andre språk kan stoppe med `MSB3086`. Se [Feilsøking](troubleshooting.md#al-exe).

## Oppdateringer {#updates}

**Hjelp > Se etter oppdateringer** ser etter en nyere utgivelse. Når du vil oppdatere, laster du ned den nye versjonen og erstatter den gamle. Innstillingene dine ligger i en mappe i brukerkontoen din, ikke i programmappen.

::: tip Hvis du har en utgivelseskandidat av 6.0.0
**Se etter oppdateringer** tilbyr den nyeste versjonen i RC9 og nyere. I RC8 og eldre får du beskjed om at du har den nyeste versjonen: Last ned den nyeste fra [siden med utgivelser](https://github.com/lextudio/OpenDevelop/releases) selv.
:::

Hvis du installerte OpenDevelop på Windows med `OpenDevelop-setup.exe`, kjører du det på nytt for å oppdatere. Du kan fjerne OpenDevelop i **Innstillinger > Apper** i Windows.

## Språket i utviklingsmiljøet {#language-of-the-ide}

Velg språket for menyene og vinduene i **Verktøy > Alternativer > Generelt > UI-språk**. I tillegg til engelsk er det 21: finsk, fransk, italiensk, japansk, kinesisk (forenklet og tradisjonell), koreansk, nederlandsk, norsk, polsk, portugisisk (Portugal og Brasil), rumensk, russisk, spansk (Spania og Mexico), svensk, tsjekkisk, tyrkisk, tysk og ungarsk.

Fra OpenDevelop 6.0.2 kan du også bruke språkknappen helt til høyre på menyraden, til venstre for **Logg på** eller GitHub-kontoen din. Den viser språkene med deres egne navn, med et hakemerke ved det gjeldende, og valget gjelder med en gang. Knappen er beregnet på musen. Med tastaturet bruker du alternativsiden.

Mange tekster er KI-oversettelser som ingen med språket som morsmål har lest ennå. Fortell oss hva som er feil, i [saken for ditt språk](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Neste: [Ditt første prosjekt](first-project.md).
