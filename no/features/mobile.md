---
title: 'Feilsøke .NET-apper for Android og iOS i et gratis utviklingsmiljø'
description: Bygg og feilsøk .NET-apper for Android og iOS i en emulator eller iOS-simulatoren med OpenDevelop, et gratis utviklingsmiljø med åpen kildekode.
---

# Android- og iOS-apper

OpenDevelop bygger .NET-apper for Android og iOS, starter dem i en emulator eller simulator og kobler til feilsøkeren. Hvis du vil bruke selve utviklingsmiljøet på et nettbrett, se [På Android-nettbrett og i nettleseren](mobile-and-web.md).

![En .NET-app i Android-emulatoren](../../manual/images/android-hello.png)

## Hva du kan gjøre {#what-you-can-do}

- Velg en emulator, simulator eller tilkoblet enhet, og trykk på F5.
- Installer Android-plattformer med **Android SDK Manager**, og opprett emulatorer med **Enhetsbehandling**.
- Stopp ved stoppunkter i appen.
- Feilsøk appen og serveren til den sammen som [flere oppstartsprosjekter](../manual/several-projects.md).

## Hva du trenger {#what-you-need}

| App | System | Verktøy |
|---|---|---|
| Android | macOS er systemet som er prøvd | Arbeidsbelastningen .NET Android, Android SDK og JDK 17 |
| iOS | En Mac | Xcode og arbeidsbelastningen .NET iOS |

Begynn med gjennomgangen for [Android](../manual/android-apps.md) eller [iOS](../manual/ios-apps.md). Hver side slutter med hva som er prøvd. iOS-enheter kan feilsøkes over USB eller Wi-Fi i utviklingsversjonen, som ble testet på én iPad. Andre fysiske enheter er så langt lite testet.
