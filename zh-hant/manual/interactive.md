# C# 和 F# 互動視窗

互動視窗會立即執行你輸入的程式碼，不需要專案。適合試一個運算式，或者試檔案中的幾行程式碼。OpenDevelop 有 **C# Interactive** 和 **F# Interactive**，都在[**終端機**](terminal.md)面板中。

從 6.0.0 起，OpenDevelop 內建這兩種視窗。更早的版本沒有 C# Interactive；它們的 F# Interactive 需要 .NET Framework 的 `fsi.exe`，所以在 macOS 和 Linux 上不能用。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟著步驟操作，可以使用學習導覽：[立即試用 C#](walkthroughs/csharp-interactive.md)、[學習 F#](walkthroughs/learn-fsharp.md)。
<!-- /walkthroughs -->

## 開啟互動視窗 {#open}

選擇**檢視 > C# Interactive** 或**檢視 > F# Interactive**。它使用在**工具 > 選項 > .NET SDK** 中選定的 .NET SDK，請參閱 [.NET SDK](dotnet-sdks.md)。工作資料夾是已開啟方案所在的資料夾，或已開啟的資料夾。

互動視窗會執行程式碼，所以資料夾處於受限模式時不會啟動。請參閱[工作區信任](workspace-trust.md)。

## 輸入程式碼 {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- 在 C# 中，省略最後的分號就會顯示運算式的值。以分號結尾的行不會顯示任何內容。
- 定義過的內容，後面輸入的程式碼可以繼續使用。
- 尚未完成的程式碼會在下一行繼續，行首顯示一個點。輸入完整後就會執行。
- C# Interactive 已經匯入新主控台專案所用的命名空間，所以 `List<int>` 或 `File` 不需要 `using`。
- 在 F# 中，用 `;;` 結束輸入。

## 從編輯器傳送程式碼 {#send-code}

在 C# 或 F# 檔案中選取程式碼，按 **Alt+Enter**，或者在編輯器的右鍵功能表或**編輯**功能表中選擇**傳送到 C# 互動視窗**或**傳送到 F# 互動視窗**。在 Mac 上，Alt 就是 Option 鍵。

沒有選取內容時，OpenDevelop 會傳送游標所在的行，並把游標移到下一行，因此可以重複按鍵，逐行執行一個檔案。互動視窗沒有開啟時會自動開啟，鍵盤焦點留在編輯器中。對於 F#，OpenDevelop 會自動加上 `;;`。

C# Interactive 不了解你的專案：它沒有參考專案自己的型別，也沒有參考專案的套件。

## C# Interactive 的命令 {#commands}

| 命令或按鍵 | 作用 |
|---|---|
| `#help` | 列出命令，並顯示工作資料夾和 .NET 版本 |
| `#reset` | 清除所有內容，重新開始 |
| `#clear` | 清空畫面 |
| `#r "path.dll"` | 加入參考 |
| `#load "file.csx"` | 在互動視窗中執行一個檔案 |
| `#exit` | 結束 |
| Tab | 自動完成名稱 |
| Alt+Up、Alt+Down | 上一筆和下一筆輸入 |
| Ctrl+C | 停止正在執行的程式碼 |

按 Ctrl+C 後，如果程式碼在兩秒內沒有停止，C# Interactive 會重新啟動，變數也會遺失。無窮迴圈就會這樣。

F# Interactive 就是 SDK 中的 `dotnet fsi`。`#help;;` 列出它的命令，`#quit;;` 結束它。再次傳送程式碼會啟動一個新的。

需要在中斷點停下時，請改為對檔案偵錯：請參閱 [C# 檔案型應用程式](projects.md#file-based-apps)。

## 我試過的內容 {#what-i-tried}

在搭載 Apple 晶片的 macOS 和 .NET SDK 11 上，用 6.0.0 的測試版試過：兩個互動視窗、在兩種語言中用 Alt+Enter 逐行傳送、一個 C# 錯誤和一個例外狀況、`#help`、在無窮迴圈中按 Ctrl+C，以及在 `#quit;;` 之後再次啟動 F# Interactive。沒有試過 `#r`、`#load`、`#reset`、名稱自動完成，也沒有在 Windows 和 Linux 上試過。
