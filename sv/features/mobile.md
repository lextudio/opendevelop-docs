---
title: 'Felsök .NET-appar för Android och iOS i en kostnadsfri utvecklingsmiljö'
description: Bygg och felsök .NET-appar för Android och iOS i en emulator eller iOS-simulatorn med den kostnadsfria utvecklingsmiljön OpenDevelop med öppen källkod.
---

# Android- och iOS-appar

OpenDevelop bygger .NET-appar för Android och iOS, startar dem i en emulator eller simulator och ansluter felsökaren. Om du vill använda själva utvecklingsmiljön på en surfplatta, se [På Android-surfplattor och i webbläsaren](mobile-and-web.md).

![En .NET-app i Android-emulatorn](../../manual/images/android-hello.png)

## Vad du kan göra {#what-you-can-do}

- Välj en emulator, simulator eller ansluten enhet och tryck på F5.
- Installera Android-plattformar med **Android SDK-hanteraren** och skapa emulatorer med **Enhetshanteraren**.
- Stanna vid brytpunkter i appen.
- Felsök appen och dess server tillsammans som [flera uppstartsprojekt](../manual/several-projects.md).

## Vad du behöver {#what-you-need}

| App | System | Verktyg |
|---|---|---|
| Android | macOS är det system som har provats | Arbetsbelastningen .NET Android, Android SDK och JDK 17 |
| iOS | En Mac | Xcode och arbetsbelastningen .NET iOS |

Börja med genomgången för [Android](../manual/android-apps.md) eller [iOS](../manual/ios-apps.md). Varje sida avslutas med vad som har provats. iOS-enheter kan felsökas via USB eller Wi-Fi i utvecklingsversionen, som har testats på en iPad. Andra fysiska enheter har hittills testats lite.
