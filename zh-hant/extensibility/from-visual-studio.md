# 從 Visual Studio 過來

`OpenDevelop.Extensibility` 沿用微軟 [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/)（英文）SDK 的設計。如果你熟悉那套 SDK，大多數名稱你都認得。但它仍是獨立的實作：沒有二進位或原始碼相容性，Visual Studio 擴充功能必須移植並重新建置。

以舊版 VSSDK（`AsyncPackage`、`.vsct` 檔案、MEF 編輯器元件）為基礎的擴充功能，在這裡沒有直接對應。

## 名稱 {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`、`ExtensionConfiguration`、`ExtensionMetadata` | 相同 |
| `Command`、`CommandConfiguration`、`ToggleCommand` | 相同 |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`、`ToolbarConfiguration`、`MenuChild` | 相同；工具列也使用 `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` 和 `Order`，或 `MenuChild.Group` |
| `ActivationConstraint`、`ClientContextKey` | 相同，但索引鍵更多 |
| `IEditBatch`、`ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | `int` 位移 |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`、`TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`、`RemoteUserControl`、`NotifyPropertyChangedObject`、`AsyncCommand` | 相同 |
| `LanguageServerProvider` | 相同 |
| `DebuggerVisualizerProvider` | 相同 |

## 差異 {#differences}

- **編輯：** 批次直接接受快照：`batch.Replace(view.Document, range, text)`。沒有 `AsEditable(batch)`。
- **XAML：** 你以字串把 XAML 傳給 `RemoteUserControl`。它不是透過與類別同名的內嵌資源找到的。
- **資訊清單：** 沒有 `.vsixmanifest`。建置時從你的程式碼產生 `.addin` 檔案。
- **套件：** 用 `.odaddin` 檔案取代 `.vsix`，發佈在 GitHub Releases 而不是 Marketplace。
- **平台：** OpenDevelop 也在 macOS 和 Linux 上執行。請避免僅限 Windows 的 API，或在 `ExtensionMetadata` 中用 `InstallationTargetOperatingSystems` 限制擴充功能。
- **語言服務：** 並非所有屬於 Visual Studio 本身的東西都可用，例如 Roslyn 工作區。
