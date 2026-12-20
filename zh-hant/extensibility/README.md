# 擴充功能開發

`OpenDevelop.Extensibility` 是為 [OpenDevelop](https://github.com/lextudio/OpenDevelop)（英文）撰寫增益集的 API，這裡是它的文件和範例。

這套 API 全面採用非同步設計，而且擴充功能預設在自己的處理序中執行，因此不會讓 IDE 當掉或凍結。它的設計沿用微軟的 VisualStudio.Extensibility 模型，但它是一套獨立的 API：差異請見[從 Visual Studio 過來](from-visual-studio.md)。

這套 API 從 OpenDevelop 6.0.0 開始提供。該版本同時將從 SharpDevelop 沿襲下來的 AddIn 樹狀結構 API（`AbstractMenuCommand`、`IConditionEvaluator`、`IDoozer` 等）標示為已淘汰。如果你有這類增益集，請閱讀[從 AddIn 樹狀結構 API 移轉](from-addin-tree.md)。

## 指南 {#guides}

### 教學 {#tutorial}

- [快速入門](getting-started.md)：建立、執行並偵錯你的第一個擴充功能。

### 操作指南 {#how-to-guides}

- [命令](commands.md)：功能表、工具列、快速鍵和內容。
- [方案與其中的專案](projects.md)：讀取和變更方案、建置和執行。
- [編輯器與文件](editor.md)：讀取和變更文字。
- [工具視窗與對話方塊](tool-windows.md)：顯示你自己的使用者介面。
- [設定](settings.md)：由 OpenDevelop 為你儲存和顯示的選項。
- [封裝與發佈](publishing.md)：發行 `.odaddin` 套件。
- [從 AddIn 樹狀結構 API 移轉](from-addin-tree.md)：移植現有的 SharpDevelop 或 OpenDevelop 增益集。
- [從 Visual Studio 過來](from-visual-studio.md)：名稱與差異。

### 原理說明 {#explanation}

- [擴充功能如何運作](concepts.md)：貢獻項目、處理序、快照和條件限制。

### 參考 {#reference}

[API 參考（英文）](../../extensibility/reference/README.md)列出每一個公開型別。它也涵蓋還沒有指南的領域，例如語言伺服器、偵錯工具視覺化工具、編輯器邊界區、CodeLens、自訂編輯器和專案查詢。

## 範例 {#samples}

| 範例 | 示範內容 |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | 「工具」功能表中的一個命令、一個提示訊息和一個設定 |
| [InsertGuid](../../extensibility/samples/InsertGuid) | 編輯使用中的文件、一個快速鍵和一個啟用條件限制 |
| [WordCount](../../extensibility/samples/WordCount) | 一個有資料內容和按鈕的工具視窗 |

用已安裝的 OpenDevelop 和 .NET 11 SDK 建置它們：

```bash
dotnet build extensibility/samples/Samples.slnx
```

如果 OpenDevelop 不在預設位置，請先把 `OPENDEVELOP_APP_PATH` 設為它的可執行檔。
