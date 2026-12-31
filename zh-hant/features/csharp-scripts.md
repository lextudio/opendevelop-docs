---
title: '不用專案，直接執行和偵錯單一 C# 檔案'
description: 開啟一個 .cs 檔案，按 F5 就能執行並使用中斷點，不需要專案。還有 C# 和 F# 互動視窗，支援 Windows、macOS 和 Linux。
---

# 不用專案的 C# 檔案

寫個小工具或做個簡單測試，不需要方案，也不需要專案。在 OpenDevelop 中開啟一個 `.cs` 檔案，按 F5，程式就會啟動，並停在你的中斷點。

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

本頁介紹 6.0.0 及更新版本。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[單一檔案的 C#](../manual/walkthroughs/single-file-program.md)。
<!-- /walkthroughs -->

## 執行和偵錯檔案 {#run}

先開啟檔案所在的資料夾，再開啟檔案。

| 要做的事 | 按鍵 |
|---|---|
| 對檔案偵錯，可以使用中斷點和查看變數 | F5 |
| 在**終端機**面板中執行 | Ctrl+F5（macOS 上為 Alt+F5） |

檔案要有最上層陳述式或靜態 `Main` 方法，它所在的資料夾和上層資料夾中不能有 C# 專案。它的執行方式與 `dotnet run` 執行單一檔案相同，所以需要 .NET SDK 10 或更新版本。

### 傳遞引數 {#arguments}

選擇**偵錯 > 以檔案為基礎的應用程式啟動設定**。OpenDevelop 會在程式旁邊寫出一個檔案並開啟它，例如 `hello.cs` 對應 `hello.run.json`。把引數寫進 `commandLineArgs`。F5 和 Ctrl+F5 都會使用它，`dotnet run` 也會。

### 沒有開啟資料夾 {#no-folder}

沒有開啟資料夾，或者開啟了方案時，在編輯器中按右鍵，選擇**偵錯以檔案為基礎的應用程式**或**執行以檔案為基礎的應用程式**。

## 試幾行程式碼 {#interactive}

**檢視 > C# Interactive** 和**檢視 > F# Interactive** 開啟一個視窗，輸入的程式碼會立即執行。你也可以留在檔案中：按 **Alt+Enter**，游標所在的行就會在視窗中執行。再按一次執行下一行。

```text
> var a = 20;
> a + 1
21
```

命令請見 [C# 和 F# 互動視窗](../manual/interactive.md)。

## 該用哪一種 {#choose}

| 你想要 | 使用 |
|---|---|
| 試一個運算式或幾行程式碼 | C# 或 F# 互動視窗 |
| 寫一個小程式，並在中斷點停下 | 一個 `.cs` 檔案和 F5 |
| 使用多個檔案、測試或使用者介面 | [專案](../manual/first-project.md) |

如果一個檔案不夠用了，選擇**建置 > 將以檔案為基礎的應用程式轉換為專案**。OpenDevelop 會在檔案旁邊的資料夾中寫出一個專案，並保留原檔案。

## 使用前請了解 {#good-to-know}

- C# Interactive 不了解你的專案和它的套件。
- F# 有互動視窗，但單一 F# 檔案不能用 F5 啟動。
- 我在搭載 Apple 晶片的 macOS 上，透過 IDE 的自動化功能，用中斷點和一個引數試過上面的程式，也試過兩個互動視窗。沒有試過 Windows 和 Linux。

詳細說明請見手冊的 [C# 檔案型應用程式](../manual/projects.md#file-based-apps)。下一步：[安裝 OpenDevelop](../manual/installation.md)。
