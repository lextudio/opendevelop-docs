---
title: '免費開源的 C# 與 .NET 偵錯工具'
description: 在 Windows、macOS 和 Linux 上偵錯 .NET 程式：條件中斷點、記錄訊息、附加至處理序、反編譯原始碼，還能同時偵錯多個程式。
---

# 偵錯 .NET 程式

OpenDevelop 可以在 Windows、macOS 和 Linux 上偵錯 .NET 程式。它的偵錯工具是 [SharpDbg](https://github.com/MattParkerDev/sharpdbg)，這是 Matt Parker 以 C# 撰寫的開源專案。OpenDevelop 使用的是加入自己修改的[分支](https://github.com/lextudio/sharpdbg)。

![程式停在中斷點，並顯示變數](../../manual/images/debugging.png)

## 可以做什麼

- 在某一行停下，或只在符合條件、達到指定次數時停下。中斷點也可以只輸出訊息而不停下。
- 逐步執行、執行到游標處，以及設定下一個要執行的陳述式。
- 查看變數、監看式、呼叫堆疊和執行緒，並計算運算式。
- 附加至執行中的 .NET 程式。
- 程式庫沒有符號時，開啟反編譯的原始碼。
- 使用 `launchSettings.json` 中的啟動設定檔。

## 6.0.0 RC5 新增功能

RC5 是下一個候選版本。

- 同時偵錯多個程式，例如[多個啟始專案（英文）](../../manual/several-projects.md)。
- 在 Chromium 瀏覽器中偵錯 Blazor WebAssembly 網頁的程式碼。
- 安裝 Aspire 增益集後，偵錯 [Aspire（英文）](../../manual/aspire.md)應用程式的各項服務。

命令和快速鍵請見手冊的[偵錯（英文）](../../manual/debugging.md)。

## 不支援

不支援偵錯 .NET Framework 程式。
