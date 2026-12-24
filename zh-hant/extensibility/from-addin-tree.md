# 從 AddIn 樹狀結構 API 移轉

在 5.9.8 版之前，OpenDevelop 增益集使用從 SharpDevelop 沿襲下來的 API：手寫的 `.addin` 檔案，把 `AbstractMenuCommand` 之類的類別放入 AddIn 樹狀結構。OpenDevelop 6.0.0 以 `OpenDevelop.Extensibility` 取代它，並將它標示為已淘汰。

「已淘汰」表示這些類別在 6.0.0 中仍然存在，但使用它們時編譯器會回報警告 `OD0001`。不要再用它們開始新的增益集，並規劃移轉現有的增益集。

另一些舊型別已被移除。下一個候選版本 6.0.0 RC8 從 `ICSharpCode.SharpDevelop` 組件中移除了 49 個公用型別，OpenDevelop 和它自己的增益集都沒有使用它們，例如一套未使用的 NuGet 引擎和舊類別模型的一部分。使用了其中某個型別的增益集，將無法針對 RC8 編譯。它們沒有直接的替代品，請在下面的表格中依要完成的工作尋找。

## 什麼取代什麼 {#what-replaces-what}

| AddIn 樹狀結構 API | OpenDevelop.Extensibility |
|---|---|
| 手寫的 `.addin` 檔案 | `[Contribution]` 類別；建置時產生該檔案 |
| `AbstractCommand`、`AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`、`ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` 和 `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) 搭配 `ClientContextKey` |
| `IDoozer` | 沒有直接對應。`HostContribution` 涵蓋 IDE 的部分擴充點，且僅限同一處理序內。 |
| 隨 IDE 啟動的命令 | `CommandConfiguration` 中的 `RunAtStartup` |
| 面板（pad） | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`、`IViewContent` | [`DocumentEditor`（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| 選項面板 | [Settings](settings.md)，或用 `OptionsPage` 建立自己的頁面 |

靜態服務類別也已淘汰。`Extensibility` 在兩種裝載模型中都能使用。在 IDE 處理序中執行、手邊沒有 `Extensibility` 的程式碼，可以使用 `SD` 的服務物件，它們沒有被淘汰。

| 靜態類別 | 在擴充功能組件中 | 同一處理序內、沒有 `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | 透過 `Extensibility.Settings()` 讀取的 `Setting` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`、`Build` 和其他建置命令 | `Workspaces().BuildAsync`、`RebuildAsync` 或 `CleanAsync` | `SD.BuildService` |
| `Execute`、`ExecuteWithoutDebugger` | `Workspaces().DebugAsync` 或 `RunAsync` | `SD.Debugger` |

## 分兩步移轉 {#move-in-two-steps}

不必一次全部重寫。

1. **先改貢獻項目。** 取代 `.addin` 檔案和命令類別，並在 `ExtensionConfiguration` 中設定 `RequiresInProcessHosting = true`。這樣擴充功能仍在 IDE 處理序中執行，你現有的程式碼可以繼續使用 IDE 的服務。
2. **再離開 IDE 處理序。** 把對 IDE 服務的呼叫換成 `Extensibility`，並移除 `RequiresInProcessHosting`。如果你需要只能在同一處理序內運作的東西，就略過這一步。

## 注意事項 {#what-to-watch-for}

- **執行緒：** `ExecuteCommandAsync` 在背景執行緒上執行。舊命令在 UI 執行緒上執行。處理 IDE 自身物件的同一處理序命令，可以繼承 `MainThreadCommand`。
- **使用者快速鍵：** 使用者改過的快速鍵屬於命令的完整類別名稱。要保留快速鍵，就保留這個名稱。
- **項目 id：** 如果其他增益集把項目放在你的項目旁邊，請用 `ItemId` 保留舊的 id。
- **識別名稱：** 把舊資訊清單的識別名稱保留為 `ExtensionMetadata` 的第一個引數，使用者才會收到更新，而不是多出第二個增益集。
- **舊版 IDE：** 移植後的增益集無法在 5.9.8 或更早版本上執行。請讓那些使用者仍能取得你最後的舊版發行。
