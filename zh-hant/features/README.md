---
title: 'OpenDevelop 功能：免費的 C# 與 .NET IDE'
description: 免費開源的 OpenDevelop 在 Windows、macOS 和 Ubuntu 上能為 C# 與 .NET 開發人員做什麼，以及哪些功能需要另外安裝增益集。
---

# 功能

OpenDevelop 是免費開源的 C# 與 .NET 整合式開發環境，[官方支援](../manual/installation.md#supported-systems) Windows、macOS 和 Ubuntu，對其他 Linux 發行版只是盡力而為。這裡介紹的是 6.0 版。

| 功能 | 用途 |
|---|---|
| [WPF 設計工具](wpf-designer.md) | 以視覺化方式設計 WPF 視窗，旁邊就是 XAML |
| [Windows Forms 設計工具](windows-forms-designer.md) | 以視覺化方式設計表單，旁邊就是程式碼 |
| [屬性編輯器](properties-pad.md) | 設定字型、色彩和邊界，不必手寫數值 |
| [偵錯](debugging.md) | 了解程式的執行情況，可以同時偵錯多個程式 |
| [反編譯器](decompiler.md) | 把 DLL 當作專案開啟，沒有原始碼也能偵錯 |
| [不用專案的 C# 檔案](csharp-scripts.md) | 執行和偵錯單一檔案，或試幾行程式碼 |
| [Android 與 iOS 應用程式](mobile.md) | 建置應用程式，並在模擬器中偵錯 |
| [網頁版、Android 平板版與 iPad 版](mobile-and-web.md) | 在網頁中試用 IDE 的預覽版；Android 平板版和 iPad 版即將推出 |
| [從 SharpDevelop 移轉](sharpdevelop.md) | 哪些保留下來，哪些改變了 |

## 其他內建功能 {#also-in-the-box}

- **編輯：** 自動完成、導覽、快速修正與重構。C# 和 Visual Basic 使用 Roslyn。請見[編輯器](../manual/editor.md)。
- **專案：** SDK 樣式的專案、`.slnx` 方案和 [NuGet 套件](../manual/packages.md)管理。
- **Web：** [ASP.NET Core 與 Blazor 專案](../manual/web-projects.md)。
- **測試：** 尋找、執行及偵錯[單元測試](../manual/unit-testing.md)。
- **工具：** [Git](../manual/git.md)、[終端機](../manual/terminal.md)，以及[反編譯器](../manual/assemblies.md)。
- **介面語言：** 功能表和視窗提供[繁體中文、簡體中文等 20 種翻譯](../manual/installation.md#language-of-the-ide)。

## 需要另外安裝的增益集 {#as-separate-add-ins}

效能分析、程式碼涵蓋範圍、類別圖和 HTTP 用戶端等功能屬於[額外的增益集](../manual/extra-addins.md)。它們不如內建功能穩定，該頁說明了各自的可用情況。

## 使用前請先了解 {#what-it-is-not}

OpenDevelop 仍在積極開發中，還無法在所有專案上取代 Visual Studio 或 Rider。詳細說明請見[使用手冊](../manual/README.md)。

下一步：[安裝 OpenDevelop](../manual/installation.md)。
