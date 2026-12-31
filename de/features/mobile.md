---
title: '.NET-Apps für Android und iOS in einer kostenlosen IDE debuggen'
description: Erstellen und debuggen Sie .NET-Apps für Android und iOS in einem Emulator oder im iOS-Simulator mit der kostenlosen Open-Source-IDE OpenDevelop.
---

# Android- und iOS-Apps

OpenDevelop erstellt .NET-Apps für Android und iOS, startet sie in einem Emulator oder Simulator und hängt den Debugger an. Wenn Sie die IDE selbst auf einem Tablet verwenden möchten, siehe [Auf Android-Tablets und im Browser](mobile-and-web.md).

![Eine .NET-App im Android-Emulator](../../manual/images/android-hello.png)

## Was Sie tun können {#what-you-can-do}

- Wählen Sie einen Emulator, Simulator oder ein angeschlossenes Gerät und drücken Sie F5.
- Installieren Sie Android-Plattformen mit dem **Android SDK Manager** und legen Sie Emulatoren mit dem **Geräte-Manager** an.
- Halten Sie an Haltepunkten in der App an.
- Debuggen Sie die App und ihren Server zusammen als [mehrere Startprojekte](../manual/several-projects.md).

## Was Sie brauchen {#what-you-need}

| App | System | Werkzeuge |
|---|---|---|
| Android | Ausprobiert wurde das System macOS | Die .NET-Android-Workload, das Android SDK und JDK 17 |
| iOS | Ein Mac | Xcode und die .NET-iOS-Workload |

Beginnen Sie mit der Anleitung für [Android](../manual/android-apps.md) oder [iOS](../manual/ios-apps.md). Jede Seite endet mit dem, was ausprobiert wurde. iOS-Geräte können in der Entwicklungsversion über USB oder WLAN debuggt werden, was auf einem iPad getestet wurde. Andere echte Geräte wurden bisher wenig getestet.
