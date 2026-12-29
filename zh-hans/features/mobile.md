---
title: '用免费 IDE 调试 .NET Android 和 iOS 应用'
description: 用免费开源的 OpenDevelop 生成 .NET Android 和 iOS 应用，并在模拟器里调试。
---

# Android 和 iOS 应用

OpenDevelop 可以生成 Android 和 iOS 的 .NET 应用，在模拟器里启动，并附加调试器。如果想在平板上使用 IDE 本身，请看 [Android 平板版和网页版](mobile-and-web.md)。

![Android 模拟器里的 .NET 应用](../../manual/images/android-hello.png)

## 可以做什么 {#what-you-can-do}

- 选择模拟器或已连接的设备，然后按 F5。
- 用 **Android SDK 管理器**安装 Android 平台，用**设备管理器**创建模拟器。
- 在应用里命中断点。
- 可以把应用和它的服务器端设为[多个启动项目](../manual/several-projects.md)，一起调试。

## 需要准备什么 {#what-you-need}

| 应用 | 系统 | 工具 |
|---|---|---|
| Android | 目前只在 macOS 上试过 | .NET Android 工作负载、Android SDK 和 JDK 17 |
| iOS | Mac | Xcode 和 .NET iOS 工作负载 |

操作步骤见 [Android 教程](../manual/android-apps.md)和 [iOS 教程](../manual/ios-apps.md)，每页末尾说明了试过哪些情况。开发版可以通过 USB 或 Wi-Fi 调试 iOS 设备，在一台 iPad 上测试过。其他真机目前测试得很少。
