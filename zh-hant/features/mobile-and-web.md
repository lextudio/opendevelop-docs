---
title: 'OpenDevelop 網頁版、Android 平板版與 iPad 版'
description: 在 Chrome 或 Edge 中試用免費的 OpenDevelop IDE，什麼都不用安裝。Android 平板版和 iPad 版即將推出。這裡介紹每個版本能做什麼，以及暫不提供哪些功能。
---

# 網頁版、Android 平板版與 iPad 版 {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop 也能直接在**網頁**中執行：[ide.opendevelop.net](https://ide.opendevelop.net/) 提供下一個版本的預覽。**Android 平板**版和 **iPad** 版即將推出。它們都是真正的 IDE，不是精簡版：工作環境、編輯器和 C# 服務與桌面版相同，介面由 [OpenAvalon](/zh-hant/openavalon/) 繪製。

::: info Android 平板版和 iPad 版尚未提供
這兩個版本目前還不能下載，也沒有確定發行日期。本頁介紹的是開發版的情況，正式發行前可能會有變化。
:::

## 概覽 {#at-a-glance}

| | 桌面版 | 網頁版 | Android 平板版 | iPad 版 |
|---|---|---|---|---|
| 狀態 | 已發行：[安裝](../manual/installation.md) | 預覽版：[開啟](https://ide.opendevelop.net/) | 即將推出 | 即將推出 |
| 需要 | Windows、Apple 晶片的 macOS 或 Ubuntu，以及 .NET 11 | 電腦上的 Chrome 或 Edge | ARM64 平板，Android 11 或更新版本 | iPadOS 17 或更新版本 |
| 編輯 C#，附自動完成和錯誤提示 | 可以，也支援 Visual Basic | 可以，也支援 Visual Basic | 可以 | 可以 |
| 建置專案，還原 NuGet 套件 | 可以 | 可以 | 可以 | 可以 |
| WPF 設計工具 | 有 | 有 | 有 | 沒有 |
| Windows Forms 設計工具 | 有 | 有 | 沒有 | 沒有 |
| 執行和偵錯主控台、WPF 和 Windows Forms 程式 | 可以 | 可以 | 可以 | 可以 |
| 執行和偵錯 ASP.NET Core 程式 | [可以](../manual/web-projects.md) | 不可以 | 可以 | 可以 |
| 熱重新載入 | [有](../manual/debugging.md#change-code-while-it-runs) | 沒有 | 沒有 | 沒有 |
| 單元測試 | [有](../manual/unit-testing.md) | 沒有 | 支援 xUnit.net v3 和 MSTest | 沒有 |
| 發佈程式 | [可以](../manual/web-projects.md#publish) | 不可以 | 沒有試過 | 沒有試過 |
| Git | 有，使用電腦上的 Git，可以連接任何伺服器 | 有，就是 Git 本身，用於 GitHub 儲存庫 | 有，就是 Git 本身 | 有，使用 App 內建的 Git |
| 與程式設計代理程式對話 | [有](../manual/chat.md) | 沒有 | 沒有 | 沒有 |
| 終端機 | 有，使用系統內建的 shell | 有，提供一小組指令 | 有，使用 Android 內建的 shell | 有，提供一小組指令 |

## 網頁版 {#in-the-browser}

開啟 [ide.opendevelop.net](https://ide.opendevelop.net/) 就能使用 IDE。什麼都不用安裝，連 .NET 也不用：網頁自帶 .NET SDK。

- **隨時新增專案，試驗想法：** 主控台程式、WPF 視窗、Windows Forms 表單或類別庫，C#、Visual Basic 和 F# 都可以，[不用登入，也不用準備什麼](../manual/web.md#make-a-project)。
- **學習 C#，不用先設定電腦：** 初學者不用安裝 Visual Studio、Visual Studio Code 或 .NET SDK，就能[撰寫、執行和偵錯第一個程式](../manual/web.md#learn-csharp)。
- **完全開放原始碼：**和整個 OpenDevelop 一樣採用 MIT 授權條款，任何人都可以取得[程式碼](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)、修改它，並執行自己的一份。
- **IDE 在網頁中執行，不在伺服器上。**IDE、編譯器和你的程式都是 WebAssembly，在 Chrome 或 Edge 的沙箱中執行。伺服器負責傳送檔案，並在你使用 Git 時把要求轉送給 GitHub，[什麼都不儲存](../manual/web.md#open-source)。NuGet 套件直接從 nuget.org 下載。
- **完整的開發過程：**建立、編輯、設計、建置、執行和偵錯。
- **用網址開啟 GitHub 儲存庫：**`https://ide.opendevelop.net/open/<擁有者>/<儲存庫>` 會複製儲存庫並開啟其中的方案。用 Git 提交和推送你的修改。使用 Git 需要[登入 GitHub](../manual/web.md#github-sign-in)，其他功能都不需要。
- **建置、執行和偵錯主控台程式，**支援 C#、Visual Basic 和 F#。條件中斷點、逐步執行、呼叫堆疊、變數和例外狀況都可以使用。
- **開啟電腦上的資料夾。**兩邊的修改會互相同步。沒有放在這類資料夾裡的檔案會存放在瀏覽器中，關閉網頁後也還在，直到你清除網站資料。
- **設計 WPF 視窗和 Windows Forms 表單**，適用於使用 [OpenAvalon](/zh-hant/openavalon/) 的專案，並在單獨的分頁或視窗中執行和偵錯程式。

暫不提供的功能：Chat、熱重新載入、`dotnet publish`，以及執行 ASP.NET Core 程式。F# 檔案有語法上色，但沒有自動完成。不支援 Firefox 和 Safari。第一次造訪的下載量很大，開啟專案時還會再下載 SDK；瀏覽器會把它們保留下來，供下次使用。

如何開始、能執行哪些專案、檔案存放在哪裡，請見手冊中的[網頁版 OpenDevelop](../manual/web.md)。想自行決定何時更換版本，可以[把網頁版放到自己的伺服器上](../manual/web-server.md)。

## Android 平板版 {#on-an-android-tablet}

- **編輯和建置：**直接在平板上編輯和建置 C# 專案，可以使用 NuGet 套件，不需要電腦，也不需要伺服器。
- **用觸控設計 WPF 視窗：**從工具箱拖出控制項、移動它、修改它的屬性。
- **執行和偵錯：** 支援主控台、WPF、Windows Forms 和 ASP.NET Core 程式，以及 xUnit.net v3 和 MSTest 的單元測試。有視窗的程式執行時會蓋住 IDE。
- **使用 Git 本身，** 在 IDE 和終端機中都可以。
- **使用終端機：**另有一排按鍵，提供螢幕鍵盤上沒有的 Esc、Tab 和 Ctrl 等按鍵。

暫不提供 Windows Forms 設計工具、F# 專案、熱重新載入、Chat，以及 C# 和 F# Interactive。

這裡說的是在平板上使用 IDE。如果想用桌面版 IDE 開發 Android 應用程式，請見 [Android 與 iOS 應用程式](mobile.md)。

## iPad 版 {#on-the-ipad}

- **編輯、建置和執行：** 直接在 iPad 上處理主控台、WPF、Windows Forms 和 ASP.NET Core 程式。可以使用 NuGet 套件，不需要電腦，也不需要伺服器。
- **偵錯：** 可以使用中斷點、逐步執行、呼叫堆疊和變數。有視窗的程式會在 IDE 旁邊開啟自己的視窗。
- **使用 Git：** 在 IDE 和終端機中都可以，Git 是 App 的一部分。
- **開啟「檔案」App 中的資料夾**，並修改其中的檔案。
- **編輯 XAML**，附自動完成。

在 iPad 上，所有工作都必須在同一個 App 中完成。因此沒有設計工具、F# 專案、單元測試、熱重新載入和 Chat，也不能安裝增益集。

## 試過的內容 {#what-was-tried}

Android 開發版在模擬器上執行過，還沒有在真正的平板上試過；iPad 開發版在一台 iPadOS 17 的 iPad 上執行過。這些是開發者的測試結果，我沒有為本頁親自使用這兩個版本。網頁版的公開網站，我在 Apple 晶片的 Mac 上用一個以 Chromium 為基礎的瀏覽器試過：建置、執行並偵錯了 C# 的主控台程式和 WPF 程式，還用 C# 和 Visual Basic 各設計了一個 Windows Forms 表單。
