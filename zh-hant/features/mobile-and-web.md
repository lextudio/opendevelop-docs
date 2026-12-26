---
title: 'OpenDevelop 網頁版與 Android 平板版'
description: 在 Chrome 或 Edge 中試用免費的 OpenDevelop IDE，什麼都不用安裝。Android 平板版即將推出。這裡介紹兩個版本能做什麼，以及暫不提供哪些功能。
---

# Android 平板版與網頁版

OpenDevelop 也能直接在**網頁**中執行：[ide.opendevelop.net](https://ide.opendevelop.net/) 提供 6.0.0 RC11 的預覽版。**Android 平板**版即將推出。兩者都是真正的 IDE，不是精簡版：工作環境、編輯器和 C# 服務與桌面版相同，介面由 [OpenAvalon](/zh-hant/openavalon/) 繪製。**iPad** 版也已進入預研階段。

::: info 平板版尚未提供
平板版目前還不能下載，也沒有確定發行日期。本頁介紹的是開發版的情況，正式發行前可能會有變化。
:::

## 概覽 {#at-a-glance}

| | Android 平板版 | 網頁版 |
|---|---|---|
| 狀態 | 即將推出 | 預覽版，不如桌面版穩定 |
| 需要 | ARM64 平板，Android 11 或更新版本 | 電腦上的 Chrome 或 Edge |
| 編輯 C#，附自動完成和錯誤提示 | 可以 | 可以，也支援 Visual Basic |
| 建置專案，還原 NuGet 套件 | 可以 | 可以 |
| WPF 設計工具 | 有 | 有 |
| 執行和偵錯建置出來的程式 | 不可以 | 主控台程式可以 |
| 終端機 | 有，使用 Android 內建的 shell | 有，提供一小組指令 |

## 網頁版 {#in-the-browser}

開啟 [ide.opendevelop.net](https://ide.opendevelop.net/) 就能使用 IDE。什麼都不用安裝，連 .NET 也不用：網頁自帶 .NET SDK。

- **一切都在網頁中完成，不經過伺服器。**編譯器、建置過程和你的程式都在你電腦上的瀏覽器中執行。NuGet 套件直接從 nuget.org 下載。
- **建置、執行和偵錯主控台程式，**支援 C#、Visual Basic 和 F#。條件中斷點、逐步執行、呼叫堆疊、變數和例外狀況都可以使用。
- **開啟電腦上的資料夾。**兩邊的修改會互相同步。沒有放在這類資料夾裡的檔案會存放在瀏覽器中，關閉網頁後也還在。
- **設計 WPF 視窗**，適用於使用 [OpenAvalon](/zh-hant/openavalon/) 的專案。

暫不提供的功能：Windows Forms 設計工具、Git、Chat、熱重新載入，以及執行 WPF、Windows Forms 或 ASP.NET Core 程式。F# 檔案有語法上色，但沒有自動完成。不支援 Firefox 和 Safari。第一次造訪的下載量很大，開啟專案時還會再下載 SDK；瀏覽器會把它們保留下來，供下次使用。

需要準備什麼、檔案存放在哪裡，請見手冊中的[網頁版 OpenDevelop](../manual/web.md)。想自行決定何時更換版本，可以[把網頁版放到自己的伺服器上](../manual/web-server.md)。

## Android 平板版 {#on-an-android-tablet}

- **編輯和建置：**直接在平板上編輯和建置 C# 專案，可以使用 NuGet 套件，不需要電腦，也不需要伺服器。
- **用觸控設計 WPF 視窗：**從工具箱拖出控制項、移動它、修改它的屬性。
- **使用終端機：**另有一排按鍵，提供螢幕鍵盤上沒有的 Esc、Tab 和 Ctrl 等按鍵。

Android 不允許應用程式啟動其他程式。因此，在平板上不能執行或偵錯你建置的程式，也沒有 Git、Chat 和 Windows Forms 設計工具。

這裡說的是在平板上使用 IDE。如果想用桌面版 IDE 開發 Android 應用程式，請見 [Android 與 iOS 應用程式](mobile.md)。

## iPad 版 {#on-the-ipad}

這還處於預研階段。我們正在研究如何讓 IDE 以應用程式的形式在 iPad 上執行，在那裡所有工作都必須在同一個處理序中完成。它最終能做什麼、是否會發行，目前還不確定。

## 試過的內容 {#what-was-tried}

平板版的開發版在 Android 模擬器上執行過，還沒有在真正的平板上試過。這是開發者的測試結果，我沒有為本頁親自使用平板版。網頁版的一個開發版，我在 Apple 晶片的 Mac 上用 Chrome 試過，但還沒有試過公開的網站。
