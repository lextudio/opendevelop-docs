# 命令

命令是使用者可以從功能表、工具列或鍵盤執行的東西。繼承 `Command`，將類別標記為 `[Contribution]`，並在 `CommandConfiguration` 中描述它。

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

完整程式碼在 [InsertGuid](../../extensibility/samples/InsertGuid) 範例中。

## 命令出現在哪裡 {#where-a-command-appears}

`CommandPlacement.KnownPlacements` 列出 IDE 的功能表、快顯功能表和工具列。一個命令可以有多個放置位置。

| 目的 | 使用 |
|---|---|
| 在功能表中排列你的命令 | `Order`，以及在上方加分隔線的 `SeparatorBefore` |
| 把命令放在 IDE 某個項目旁邊 | `InsertBefore` 或 `InsertAfter`，搭配該項目的 id |
| 只在某一個放置位置使用不同的順序 | `placement.WithPriority(...)` 或 `placement.WithInsertPosition(...)` |
| 建立子功能表 | `CommandPlacement.Submenu(...)`，或包含子項目的 `MenuConfiguration` |

## 外觀 {#how-it-looks}

- `Icon` 接受 `ImageMoniker.KnownValues` 中的一個值，或 IDE 影像資源的名稱。
- `IconSettings` 決定只顯示圖示，還是圖示加文字。
- `TooltipText` 是工具提示。

## 快速鍵 {#shortcuts}

`CommandShortcut` 是一個按鍵加上輔助按鍵，或依序按下兩組，構成像 `Ctrl+K, Ctrl+C` 這樣的組合鍵。按鍵名稱與 WPF 的 `Key` 列舉相同：`G`、`F8`、`D1`、`OemPlus`。快速鍵只是預設值，使用者可以在**工具 > 選項 > 一般 > 鍵盤**中變更。

如果按鍵只應在某些地方執行命令，請設定快速鍵的 `ActivationConstraint`。條件不成立時，其他命令可以使用該按鍵。使用者自己選的快速鍵則一律有效。

## 何時可用 {#when-it-is-available}

IDE 能自行判斷的條件，請用 `EnabledWhen` 和 `VisibleWhen`；[擴充功能如何運作](concepts.md#5-constraints-are-data)中有說明。如果只有你的程式碼知道答案，請呼叫 `SetEnabledState` 或 `SetVisibilityState`。這兩者都會覆寫條件限制，直到你傳入 `null`。

設定 `DisableDuringExecution`，可以在命令仍在執行時忽略它。

## 使用者當時在看什麼 {#what-the-user-was-looking-at}

`IClientContext` 描述使用者執行命令的那一刻：

| 呼叫 | 結果 |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | 使用中的文件 |
| `context.GetSelectedPathAsync(...)` | 被點選的項目，例如方案總管中的檔案 |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | 使用中編輯器的文字、選取範圍和插入點 |

如果沒有對應的東西，它們全都回傳 `null`，所以請記得檢查。

## 其他種類的命令 {#other-kinds-of-commands}

- **核取方塊：** 繼承 `ToggleCommand` 並設定 `IsChecked`。
- **每次啟動時：** 設定 `RunAtStartup`。這會讓 IDE 每次都啟動你的處理序，所以請節制使用。
- **執行時才知道的清單：** 請見 `DynamicCommandAnchor`。

詳情請見[參考文件（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md)。
