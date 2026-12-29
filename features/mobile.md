---
title: 'Debug .NET Android and iOS apps in a free IDE'
description: Build and debug .NET Android and iOS apps in an emulator or the iOS Simulator with the free, open-source OpenDevelop IDE.
---

# Android and iOS apps

OpenDevelop builds .NET apps for Android and iOS, starts them in an emulator or simulator, and attaches the debugger.
To use the IDE itself on a tablet, see [On Android tablets and in the browser](mobile-and-web.md).

![A .NET app in the Android emulator](../manual/images/android-hello.png)

## What you can do {#what-you-can-do}

- Choose an emulator, simulator or connected device, and press F5.
- Install Android platforms with the **Android SDK Manager**, and create emulators with the **Device Manager**.
- Stop at breakpoints in the app.
- Debug the app and its server together as [several startup projects](../manual/several-projects.md).

## What you need {#what-you-need}

| App | System | Tools |
|---|---|---|
| Android | macOS is the system that was tried | The .NET Android workload, the Android SDK and JDK 17 |
| iOS | A Mac | Xcode and the .NET iOS workload |

Start with the walkthrough for [Android](../manual/android-apps.md) or [iOS](../manual/ios-apps.md). Each page ends with what
was tried. iOS devices can be debugged over USB or Wi-Fi in the development version, which was tested on one iPad. Other real devices have had little testing so far.
