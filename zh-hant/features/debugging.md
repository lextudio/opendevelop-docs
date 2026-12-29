---
title: '免費開源的 C# 與 .NET 偵錯工具'
description: 在 Windows、macOS 和 Linux 上偵錯 .NET 程式：條件中斷點、記錄訊息、附加至處理序、反編譯原始碼，還能同時偵錯多個程式。
---

# 偵錯 .NET 程式

OpenDevelop 可以在 Windows、macOS 和 Linux 上偵錯 .NET 程式。它的偵錯工具是 [SharpDbg](https://github.com/MattParkerDev/sharpdbg)，這是 Matt Parker 以 C# 撰寫的開源專案。OpenDevelop 使用的是加入自己修改的[分支](https://github.com/lextudio/sharpdbg)。

![程式停在中斷點，並顯示變數](../manual/images/debugging.png)

## 可以做什麼 {#what-you-can-do}

- 在某一行停下，或只在符合條件、達到指定次數時停下。中斷點也可以只輸出訊息而不停下。
- 逐步執行、執行到游標處，以及設定下一個要執行的陳述式。
- 查看變數、監看式、呼叫堆疊和執行緒，並計算運算式。
- 附加至執行中的 .NET 程式。
- 程式庫沒有符號時，開啟反編譯的原始碼。
- 使用 `launchSettings.json` 中的啟動設定檔。

## 選擇合適的工具 {#jobs}

| 你想要 | 使用 |
|---|---|
| 閱讀程式碼時看到變數的值 | 程式暫停時，值會顯示在用到它的行後面，變更過的值顏色不同 |
| 只在關鍵時刻停下 | 帶條件或叫用次數的中斷點，或等待另一個中斷點的中斷點 |
| 查看沒有原始碼的程式庫 | [反編譯的程式碼](decompiler.md)，可以設定中斷點 |
| 追蹤已經在執行的程式 | **偵錯 > 附加至處理序** |
| 同時偵錯用戶端和伺服器 | [多個啟始專案](../manual/several-projects.md) |
| 查明程式為什麼當機 | **偵錯 > 偵錯記憶體傾印** |
| 偵錯單一檔案 | [不用專案的 C# 檔案](csharp-scripts.md) |
| 在手機上偵錯 | [Android 與 iOS 應用程式](mobile.md) |

前兩項、記憶體傾印和反編譯的程式碼需要 6.0.0 或更新版本。

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## 6.0.0 新增功能 {#new-in-6-0-0}

其中大部分我在 macOS 上用 6.0.0 的測試版試過。[偵錯](../manual/debugging.md#more-debugger-windows)寫明了哪些可用、哪些不可用。在 Linux 上只檢查了基本的偵錯。

- 同時偵錯多個程式，例如[多個啟始專案](../manual/several-projects.md)。
- 在 Chromium 瀏覽器中偵錯 Blazor WebAssembly 網頁的程式碼。
- 安裝 Aspire 增益集後，偵錯 [Aspire](../manual/aspire.md)應用程式的各項服務。

- 更多偵錯工具視窗：自動變數、工作、平行堆疊、平行監看式、記憶體、暫存器、反組譯碼、快速監看式和堆疊追蹤總管。
- 執行中的 WPF 程式的即時視覺化樹狀結構。
- 偵錯時修改值，在變數視窗和工具提示中都可以。
- 函式中斷點、暫時中斷點和相依中斷點，中斷點分組、快照點、逐步執行特定函式、Run to Click 和強制執行至游標處。
- 用重新附加至處理序再次附加到上一個程式。
- 行下方的例外狀況卡片、PerfTips、固定的資料提示，以及 JSON 和影像的視覺化檢視。
- 在反編譯器之前，先找程式庫的原始符號和原始碼。
- 用**偵錯 > 偵錯記憶體傾印**開啟記憶體傾印。
- [偵錯沒有原始碼的程式碼](../manual/debugging.md#decompiled-code)：在反編譯的程式庫中設定中斷點和逐步執行。

命令和快速鍵見手冊的[偵錯](../manual/debugging.md)。

## 不支援 {#not-supported}

不支援偵錯 .NET Framework 程式。
