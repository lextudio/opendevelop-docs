---
title: '用免費 IDE 偵錯 .NET Android 與 iOS 應用程式'
description: 使用免費開源的 OpenDevelop 建置 .NET Android 與 iOS 應用程式，並在模擬器中偵錯。
---

# Android 與 iOS 應用程式

OpenDevelop 可以建置 Android 與 iOS 的 .NET 應用程式，在模擬器中啟動，並附加偵錯工具。如果想在平板上使用 IDE 本身，請見 [Android 平板版與網頁版](mobile-and-web.md)。

![Android 模擬器中的 .NET 應用程式](../../manual/images/android-hello.png)

## 可以做什麼 {#what-you-can-do}

- 選擇模擬器或已連接的裝置，然後按 F5。
- 用 **Android SDK 管理員**安裝 Android 平台，用**裝置管理員**建立模擬器。
- 在應用程式的中斷點停下。
- 可以把應用程式和它的伺服器端設為[多個啟始專案](../manual/several-projects.md)，一起偵錯。

## 需要準備什麼 {#what-you-need}

| 應用程式 | 系統 | 工具 |
|---|---|---|
| Android | 目前只在 macOS 上試過 | .NET Android 工作負載、Android SDK 和 JDK 17 |
| iOS | Mac | Xcode 和 .NET iOS 工作負載 |

操作步驟請見 [Android 教學](../manual/android-apps.md)和 [iOS 教學](../manual/ios-apps.md)，每頁最後說明了試過哪些情況。開發版可以透過 USB 或 Wi-Fi 偵錯 iOS 裝置，在一台 iPad 上測試過。其他實體裝置目前的測試還很少。
