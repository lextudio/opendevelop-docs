---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon：熟悉的 WPF，更多可能'
titleTemplate: false
description: 使用熟悉的 WPF 程式設計模型和 XAML，探索桌面、行動裝置與 Web 上的 .NET 應用程式開發。
hero:
  name: OpenAvalon
  text: 熟悉的 WPF，更多可能。
  tagline: 一套熟悉的應用程式模型，面向桌面、行動裝置和 Web。WPF 與 Windows Forms 的開放原始碼發行版，由 LeXtudio 維護。
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalon 山島圖示
  actions:
    - theme: brand
      text: 取得開發套件
      link: /zh-hant/ui-framework/use-openavalon
    - theme: alt
      text: 查看原始碼
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: 專案介紹
      link: /zh-hant/openavalon/introducing
features:
  - title: 熟悉的 WPF
    details: 用熟悉的 XAML、控制項、版面配置、樣式和資料繫結建置 .NET 應用程式。
  - title: 跨越平台
    details: 使用版本一致的開發套件，探索 Windows、macOS、Linux、iOS、Android 和 WebAssembly。
  - title: 編譯時 XAML
    details: XAML 原始碼產生器在建置時產生程式碼，並支援具型別的繫結路徑。
  - title: NativeAOT
    details: 對支援的應用程式路徑進行提前編譯，探索原生部署。
  - title: 實際應用
    details: OpenDevelop 使用 OpenAvalon，將以 WPF 建構的 IDE 帶到 Windows、macOS 和 Linux。
    link: /zh-hant/openavalon/showcase
    linkText: 查看應用案例
  - title: 開放開發
    details: OpenAvalon 建立在 Microsoft 開放原始碼的 WPF 與 Windows Forms，以及 LibreWPF、LibreWinForms 和 ProGPU 的基礎上，由 LeXtudio 維護，並加入自己的設計和修補。
---

## 應用案例 {#showcase}

**OpenDevelop** 是一個完整的 C# 和 .NET IDE，具備視覺化設計工具、偵錯工具和終端機。它源自只能在 Windows 上執行的 SharpDevelop，有了 OpenAvalon，可以在 Windows、macOS 和 Linux 上執行。

[![OpenDevelop 和它的 WPF 設計工具](../manual/images/designer.png)](/zh-hant/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer** 是 2014 年為 .NET Framework 撰寫的 WPF 程式，現在也可以在 Linux 和 macOS 上執行。

[![Rehosted Workflow Designer 停在流程圖的中斷點上](/openavalon/showcase/rehosted-workflow-designer.png)](/zh-hant/openavalon/showcase#rehosted-workflow-designer)

*圖片：Andrei Oros。*

[進一步了解這些應用程式](/zh-hant/openavalon/showcase)

## 開始探索 {#start-exploring}

OpenAvalon 開發套件以預覽版本發行於 nuget.org。功能與應用程式相容性因平台而異。閱讀[安裝指南](/zh-hant/ui-framework/use-openavalon)，查看[專案介紹](/zh-hant/openavalon/introducing)與[範例](https://github.com/lextudio/openavalon/tree/main/samples)。

## 一個檢視，更多平台 {#one-view-many-places}

OpenAvalon 把 WPF 應用程式模型帶到桌面以外。它的 SDK 把架構、各平台的原生主機和圖形元件放在同一套協調一致的版本中發行。[查看範例應用程式](https://github.com/lextudio/openavalon/tree/main/samples)。

![OpenAvalon 健康展示程式執行於 macOS、iOS、Android 和 Web](/openavalon/poster-preview184.png)

圖中展示同一個 XAML 健康範例，拍攝於較早的 OpenAvalon 預覽版本；瀏覽器使用 WebGPU。範例資料為虛構，不提供醫療建議。它改編自跨平台的 XsgApp 範例。

OpenAvalon 與 Microsoft 沒有關聯，也未獲得 Microsoft 的認可。
