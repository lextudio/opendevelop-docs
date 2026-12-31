---
title: '.NET Android- és iOS-alkalmazások hibakeresése ingyenes IDE-ben'
description: Állítson össze .NET Android- és iOS-alkalmazásokat, és végezzen bennük hibakeresést emulátorban vagy az iOS-szimulátorban az ingyenes, nyílt forráskódú OpenDevelop IDE-vel.
---

# Android- és iOS-alkalmazások

Az OpenDevelop .NET-alkalmazásokat állít össze Androidra és iOS-re, elindítja őket emulátorban vagy szimulátorban, és csatlakoztatja a hibakeresőt. Ha magát az IDE-t szeretné táblagépen használni, lásd: [Androidos táblagépeken és böngészőben](mobile-and-web.md).

![.NET-alkalmazás az Android-emulátorban](../../manual/images/android-hello.png)

## Mit tehet {#what-you-can-do}

- Válasszon emulátort, szimulátort vagy csatlakoztatott eszközt, és nyomja le az F5 billentyűt.
- Telepítsen Android-platformokat az **Android SDK-kezelővel**, és hozzon létre emulátorokat az **Eszközkezelővel**.
- Álljon meg töréspontoknál az alkalmazásban.
- Végezzen hibakeresést az alkalmazásban és a kiszolgálójában együtt, [több indítási projektként](../manual/several-projects.md).

## Amire szüksége van {#what-you-need}

| Alkalmazás | Rendszer | Eszközök |
|---|---|---|
| Android | A kipróbált rendszer a macOS | A .NET Android-számításifeladat, az Android SDK és a JDK 17 |
| iOS | Mac | Xcode és a .NET iOS-számításifeladat |

Kezdje az [Android](../manual/android-apps.md) vagy az [iOS](../manual/ios-apps.md) útmutatójával. Mindkét lap végén szerepel, mit próbáltunk ki. A fejlesztői verzióban iOS-eszközökön USB-n vagy Wi-Fi-n keresztül végezhető hibakeresés, ezt egy iPaden teszteltük. Más valódi eszközöket eddig kevéssé teszteltünk.
