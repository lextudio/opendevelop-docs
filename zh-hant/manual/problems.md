# 錯誤與工作

有兩個面板列出程式碼中的問題和待辦事項：**錯誤清單**列出編譯器找到的內容，**工作清單**列出 `TODO` 之類的註解。建置本身請見[建置](building.md)。

以下步驟是在 macOS 上的 OpenDevelop 5.9.8 中，以[第一個 LibreWPF 程式](../ui-framework/first-program.md)的 TipCalculator 範例試過的。文中寫 6.0 RC1 或 6.0 RC2 的地方，是我在該版本中又試了一次。

## 錯誤清單 {#error-list}

![帶三個按鈕的錯誤清單面板](../../manual/images/error-list-pad.png)

面板頂端有三個按鈕，各自顯示有多少項目：**錯誤**、**警告**和**訊息**。下方表格的欄位是 `!`（項目種類）、**行**、**說明**、**檔案**和**路徑**。

從 6.0.0 RC3 起，有兩個下拉式清單可以篩選：

| 下拉式清單 | 選項 |
|---|---|
| **範圍** | 整個方案、開啟的文件、目前專案、目前文件 |
| **來源** | 建置 + 即時分析、僅建置、僅即時分析 |

建置項目來自上一次建置。即時分析項目來自你打字時的語言服務。兩邊都回報的錯誤只列一次。在 6.0.0 RC3 中，我是透過 IDE 自動化、用一個建置錯誤檢查篩選器的，不是在下拉式清單中選的。

我在 `Tip.cs` 中寫了一行錯誤的程式：

```csharp
int broken = "text";
```

你打字時，編輯器就用紅色底線標示它。建置後，6.0 RC1 中的面板顯示「1 Errors, 0 Warnings, 0 Messages」和一列：「Cannot implicitly convert type 'string' to 'int' (CS0029)」，帶有行和欄。在 5.9.8 中同一個錯誤列了兩次，因為 `dotnet build` 在結尾摘要中會把每個診斷再印一次，而 IDE 兩行都讀了；6.0 RC1 只列一次。第一次嘗試用的是在 macOS 上、目標為 Windows 的專案；建置提早以 NETSDK1100 警告停止，我在專案中加了 `<EnableWindowsTargeting>true</EnableWindowsTargeting>` 才走到編譯器。

用**查看 > 錯誤**開啟面板。按兩下項目會跳到程式碼，同[建置](building.md#errors-and-output)。在 6.0 RC1 中，按兩下上面的錯誤會開啟 `Tip.cs`，插入點位於第 7 行第 18 欄；第一次按只選取該列。工作清單中同樣有效，如下所示。

## 工作清單 {#task-list}

![有一個 TODO 和一個 HACK 的工作清單面板](../../manual/images/task-list.png)

**工作清單**面板收集以標記開頭的註解。我在 `Tip.cs` 中寫了這兩行：

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

面板列出了兩者，附上行號（7 和 8）、文字和檔案。欄位是 `!`、**行**、**說明**、**檔案**和**路徑**。按兩下 `TODO` 那一列，插入點移到編輯器中第 7 行第 5 欄。

### 標記 {#tags}

面板頂端每個標記有一個按鈕：`TODO`、`HACK`、`FIXME`、`UNDONE` 和 `NOTE`。按下的按鈕會顯示該標記的註解。關掉 `TODO` 後，清單只剩 `HACK` 項目。**工具 > 選項**中有一個**工作清單**頁面用來設定標記本身；請見[選項](options.md)。在 6.0 RC2 中，該頁面在**標記**清單中列出這五個標記，附有**名稱**方塊和**新增**、**修改**、**移除**按鈕。我在方塊中輸入 `REVIEW` 並按**新增**：標記出現在清單中，**移除**也能把選取的標記拿掉。但按**確定**之後，`// REVIEW` 註解沒有列在面板中，面板仍只有五個按鈕，重新啟動後頁面又只顯示那五個標記。所以在 6.0 RC2 中，你新增的標記既不會被使用，也不會被保留。請改用內建標記開頭，例如 `// TODO REVIEW: check this`（`// TODO` 註解會列出；這段文字本身我沒有試）；請見[疑難排解](troubleshooting.md#known-problems-in-60-rc2)。在 6.0 RC1 中，該頁面上的清單是空的。

在 6.0.0 RC3 中這個問題已修正：我新增了 `MYTAG`，`// MYTAG: three` 註解出現在面板中。我是透過 IDE 自動化新增的，沒有重新啟動 IDE 確認它是否保留。

### 會找到哪些註解 {#which-comments-are-found}

在 6.0 RC1 中，我在 C# 檔案、副檔名 `.vb` 的檔案、副檔名 `.txt` 的檔案和 XAML 檔案中試了下列註解。面板設為目前檔案：

| 註解 | 是否列出 |
|---|---|
| `// TODO: text` 和 `//TODO no space` | 是 |
| 程式碼後的 `int a; // TODO: text` | 是 |
| 含多個空格的 `//   TODO: text` | 是 |
| 沒有文字的 `// TODO` | 是，文字為 `TODO` |
| `var u = "http://x"; // TODO: y` | 是 |
| 小寫的 `// todo: text` | 否 |
| `/* TODO: text */` | 否 |
| `/// <summary>TODO: text</summary>` | 否 |
| `// not a TODO: text`（標記在中間） | 否 |
| 字串中的 `"TODO: text"` | 否 |
| XAML 中的 `<!-- TODO: text -->` | 否 |
| Visual Basic 中的 `' TODO: text` 和 `REM TODO: text` | 是 |
| Visual Basic 中的 `' HACK: text` | 是 |
| `.txt` 檔案中的 `// TODO: text` | 是 |

所以標記必須在註解開頭，而且要大寫。在 5.9.8 中找不到 Visual Basic 註解，註解前的字串裡含有 `//` 的那一行也沒有列出；兩者在 6.0 RC1 中都可以。標記前有定位字元的情況沒有再試。

### 清單不會跟著每次編輯更新 {#the-list-does-not-follow-every-edit}

我在檔案中輸入 `// TODO: live` 和最後的 Enter 時，項目立刻出現。之後復原輸入時，項目仍留在清單中，而且文字錯了：顯示 `TODO: liveusing System.ComponentModel;`，把舊註解和後面那一行接在一起。重新掃描檔案後它消失了，重新掃描是我用測試指令做的。在 5.9.8 中，開啟檔案、在其中按 Enter，以及其他少數情況下會重新掃描；其中哪些其他情況在 6.0 RC1 中仍然有效，我沒有查。這次沒有試儲存檔案。如果項目過時了，請再開啟一次檔案。在 5.9.8 中，在檔案裡按 Enter 也有效。

### 範圍 {#scope}

按鈕左邊的方塊表示面板在哪裡尋找。它顯示的是 **Solution**。面板支援這些範圍：方案、專案、所有開啟的檔案、目前檔案、命名空間和目前類別。把範圍設為目前檔案時兩個項目都保留，因為兩個註解都在開啟中的檔案裡。我是用測試指令設定的。在我的測試中，用按一下開啟清單並選擇項目沒有改變範圍，所以我無法說明它用滑鼠操作時的行為。
