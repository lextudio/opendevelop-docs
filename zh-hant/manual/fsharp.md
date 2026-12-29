---
description: 在 OpenDevelop 中使用 F#。自動完成、檔案順序、參考 C# 專案、F# Interactive、指令碼、測試和偵錯，以及哪些功能無法使用。
---

# F# 專案

OpenDevelop 可以開啟、編輯、建置、執行和偵錯 F# 專案。F# 支援是內建的，只需要 .NET SDK。本頁說明哪些功能可以使用，哪些不行。

| 部分 | 支援情況 |
|---|---|
| 專案和[範本](#create-a-project) | 支援 |
| [檔案的順序](#file-order) | 支援，在**專案**面板中顯示和調整 |
| [自動完成、錯誤、導覽、重新命名](#edit-code) | 支援 |
| [參考 C# 專案](#use-a-csharp-project) | 支援。C# 程式碼的變更要建置之後編輯器才知道 |
| [格式化](#format-code) | 需要另外安裝 Fantomas |
| [F# Interactive](#interactive) | 支援 |
| [指令碼（`.fsx`）](#scripts) | 部分支援：可以像其他 F# 檔案一樣編輯，也可以傳送到 F# Interactive；按 F5 無法執行 |
| [單元測試](#test) | 支援，需使用 Microsoft.Testing.Platform |
| [偵錯](#debug) | 支援。運算式要用 C# 寫，但有[三個運算子沿用 F#](#expressions) |
| [WPF 視窗](vb-fsharp-desktop.md#events-in-an-f-window) | 支援，包括設計工具 |
| Windows Forms 設計工具 | 不支援，請用程式碼撰寫表單 |
| 其他套件提供的[分析器](#analyzers) | 編輯器中不支援 |
| [型別提供者](#type-providers) | 沒有用真正的套件試過 |
| F# 程式碼的熱重新載入 | 不支援 |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[學習 F#](walkthroughs/learn-fsharp.md)。
<!-- /walkthroughs -->

## 建立專案 {#create-a-project}

選擇**檔案 > 新增 > 方案**，把語言方塊設為 F#。清單來自 .NET SDK。SDK 11 有這些 F# 範本：**主控台應用程式**（Console App）、**類別庫**（Class Library）、**背景工作服務**（Worker Service）、**空的 ASP.NET Core**（ASP.NET Core Empty）、**ASP.NET Core Web API**、**ASP.NET Core Web 應用程式 (Model-View-Controller)**（ASP.NET Core Web App (Model-View-Controller)），以及 xUnit、NUnit 和 MSTest 的測試專案。OpenAvalon 另外提供 [WPF 和 Windows Forms 應用程式](vb-fsharp-desktop.md#templates)。

F# 編譯器的設定在專案選項的**建置**頁上，請參閱[建置](building.md#project-options)。

## 檔案的順序 {#file-order}

F# 依照專案檔中的順序編譯各個檔案。一個檔案只能使用排在它上面的檔案中的內容。

- **專案**面板依照這個順序列出檔案。
- 要調整順序，在檔案上按右鍵，選擇**上移**或**下移**。檔案會越過相鄰的檔案；如果相鄰的是資料夾，就越過整個資料夾。資料夾中的檔案不會移出資料夾。
- 要建立檔案，請以滑鼠右鍵按一下專案，選擇**新增 > 新增項目**，然後選擇 **F# Source File (.fs)** 或 **F# Script (.fsx)**。
- 新檔案排在同一資料夾其他檔案的上面。如果它要用到其中某個檔案，請把它下移。

如果出現另一個檔案中的名稱「未定義」的訊息，請先檢查順序。調整之後編輯器會直接依新順序運作，不需要重新啟動。

## 編輯程式碼 {#edit-code}

| 可以使用的功能 | 說明 |
|---|---|
| 自動完成和參數提示 | 也包括 C# 專案和套件中的型別。清單自動開啟後，在輸入字母之前，按空白鍵和 Enter 不會選用其中的項目，按 Tab 會 |
| 輸入時顯示錯誤和警告 | |
| 停留提示 | 顯示名稱的型別、文件和所在組件 |
| 移至定義、型別或實作 | 也能進入 FSharp.Core |
| 尋找參考、醒目提示、重新命名 | 涵蓋 F# 專案的所有檔案 |
| 尋找函式的呼叫者 | |
| 行內的型別，例如名稱後面的 `: float` | [內嵌提示](editor.md#hints-while-you-read) |
| 摺疊；`#if` 排除的程式碼以淡色顯示 | |
| 未使用的 `open` 行和未使用的名稱顯示為灰色 | |
| 燈泡 | 為未知的名稱補上 `open` 行，例如為 `StringBuilder` 加上 `open System.Text`，或者換成相近的名稱；補上 `match` 缺少的分支、記錄缺少的欄位和介面的成員；刪除多餘的括號 |
| Enter | 如果一行以 `=`、`->`、`then`、`do` 或左括號結尾，下一行會多縮排一級 |

**尋找基底符號**和**尋找衍生符號**沒有作用。

編輯器透過語言伺服器 FsAutoComplete 理解 F#，OpenDevelop 已內建。資料夾處於[受限模式](workspace-trust.md)時，它不會啟動。

## 使用 C# 專案 {#use-a-csharp-project}

F# 專案可以參考 C# 專案。在 F# 檔案中，自動完成、停留提示、參數提示和錯誤檢查都認得 C# 型別。對這些型別或成員使用**移至定義**，會開啟方案中的 C# 檔案；Visual Basic 專案也一樣。**逐陳述式**同樣會從 F# 進入 C# 檔案。

**改了 C# 程式碼要先建置。**編輯器讀取的是 C# 專案建置出來的組件。建置之前，新的 C# 方法在 F# 檔案中會顯示為「未定義」。

## 格式化程式碼 {#format-code}

**編輯 > 格式 > 重新格式化**（Ctrl+Shift+I）需要 F# 的格式化工具 [Fantomas](https://fsprojects.github.io/fantomas/)（英文）。沒有安裝時，程式碼不會有任何變化，並會出現提示，詢問是否安裝。也可以自己為一個方案安裝，在它的資料夾中執行：

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

如果想在所有方案中使用，請改用 `dotnet tool install --global fantomas`。我試過第一種方法，沒有試第二種，也沒有試提示中的按鈕。

## F# Interactive {#interactive}

**檢視 > F# Interactive** 會在**終端機**面板中開啟 `dotnet fsi`。在 F# 檔案中選取程式碼，按 Alt+Enter 就會在那裡執行。詳細說明見 [C# 和 F# 互動視窗](interactive.md)。

F# Interactive 不了解你的專案。請先載入需要的內容：

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## 指令碼 {#scripts}

`.fsx` 檔案有自動完成、停留提示和錯誤標記，不在專案中也可以；按 Alt+Enter 可以把其中的行傳送到 F# Interactive。按 F5 不會啟動它，**錯誤清單**面板會提示不支援單一檔案。要執行整個指令碼，請使用**終端機**面板：

```bash
dotnet fsi script.fsx
```

指令碼中無法停在中斷點。需要中斷點時，請把程式碼放進主控台專案。C# 在這方面的功能更多，請參閱 [C# 檔案型應用程式](projects.md#file-based-apps)。

## 測試 {#test}

如果測試專案使用 [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform)，**單元測試**面板對 F# 和 C# 的支援是一樣的。建立新專案時，選擇 **xUnit 測試專案**（xUnit Test Project），並在選項中把 xUnit 版本設為 **v3**。測試可以是模組中的函式，也可以是類別的成員。像下面這樣的名稱，面板會照原樣顯示：

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

模組不要和專案同名。使用 xUnit v3 時，如果專案 `Tests` 中有模組 `Tests`，建置會失敗並回報錯誤 FS0247。

## 偵錯 {#debug}

[偵錯](debugging.md)的用法和 C# 相同：中斷點、函式中斷點、記錄訊息、逐步執行、呼叫堆疊、修改變數和例外狀況。區域變數依照 F# 的寫法顯示 F# 的值，例如：

| 值 | 顯示為 |
|---|---|
| 記錄 | `{ Name = "Ada" Age = 36 }`，下面列出各個欄位 |
| 聯集的一個分支 | `Circle 1.0` |
| option | `Some(Circle 1.0)` |
| 清單 | `Length = 2` |

跳離函式之後，還能看到它的傳回值。

### 運算式要用 C# 寫 {#expressions}

**監看**、**快速監看式**、**主控台**和中斷點條件都按 C# 理解運算式，而不是 F#。程式在 F# 程式碼中暫停時，有三個運算子沿用 F# 的含義：

| 運算子 | 含義 |
|---|---|
| `n = 2` | 比較，與 F# 相同。也可以寫 `n == 2` |
| `n <> 2` | 不等於。也可以寫 `n != 2` |
| `n <- 2` | 把 `n` 的值改為 2 |

其他內容都用 C# 寫：

| F# 的寫法 | 請寫成 |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` 或 <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### 其他限制 {#debug-limits}

- 在 `async` 區塊中，只能看到後面的程式碼還會用到的值。在 `task` 區塊中，請展開**區域變數**中的 `this`，或者在**監看**中輸入名稱。
- C# 在程式暫停時會在行尾顯示變數的值，F# 沒有這個功能。
- **逐陳述式**進入函式之前，有時要比 C# 多按一次。

## 分析器 {#analyzers}

編輯器會標記多餘的括號和被 `#if` 排除的程式碼。它不會載入套件中的 F# 分析器（例如用 FSharp.Analyzers SDK 撰寫的分析器），也沒有選項可以開啟它自己的更多檢查。你仍然可以在**終端機**面板或建置過程中執行 `fsharp-analyzers` 工具；我沒有試過。

## 型別提供者 {#type-providers}

專案參考的型別提供者，編譯器和語言伺服器都會載入。我沒有試過 FSharp.Data 這樣的真正型別提供者，所以無法說明自動完成的效果如何。在你編輯程式碼時，型別提供者就會執行套件中的程式碼，因此只在你[信任](workspace-trust.md)這個專案時才開啟它。

## 試過哪些內容 {#what-was-tried}

環境是搭載 Apple 晶片的 macOS 和 .NET SDK 11，使用 6.0.0 的測試版內建的語言伺服器和偵錯器，但沒有透過 IDE 的視窗操作。範例是一個有三個檔案的主控台應用程式和一個 C# 程式庫。本頁關於編輯、C# 專案、格式化、偵錯和運算式的內容都這樣試過，另外還執行了一個 xUnit v3 測試專案。檔案的順序、測試的名稱、從 F# 移至 C# 和 Visual Basic 檔案、自動完成清單中用來選用項目的按鍵，以及在 .NET 10 和 11 上把程式碼傳送到 F# Interactive，由 OpenDevelop 自己的測試涵蓋。

在 Ubuntu 上，在 IDE 的視窗中用鍵盤和滑鼠試過：專案和指令碼中的自動完成、停留提示、行內提示和錯誤標記，用燈泡補上 `open` 行，在 F# 中以及到 C# 檔案的**移至定義**，尋找參考，重新命名，移動檔案，關於 Fantomas 的提示，把一行傳送到 F# Interactive，中斷點，區域變數，**監看**中的比較，逐步執行進入 C#，以及執行 xUnit v3 測試。燈泡的其他項目、用**新增 > 新增項目**建立的檔案、灰色顯示、按 Enter 後多縮排一級和 `<-` 比 macOS 上的那次試用更新，沒有在視窗中試過；其中後兩項由測試涵蓋。
