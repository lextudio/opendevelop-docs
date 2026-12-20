# 从 Visual Studio 转过来

`OpenDevelop.Extensibility` 沿用了微软 [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/)（英文）SDK 的设计。如果你了解那套 SDK，大部分名称你都认得。但它仍是一套独立的实现：没有二进制或源代码兼容性，Visual Studio 扩展必须经过移植并重新生成。

基于更旧的 VSSDK（`AsyncPackage`、`.vsct` 文件、MEF 编辑器组件）的扩展，在这里没有直接对应物。

## 名称对照 {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`、`ExtensionConfiguration`、`ExtensionMetadata` | 相同 |
| `Command`、`CommandConfiguration`、`ToggleCommand` | 相同 |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`、`ToolbarConfiguration`、`MenuChild` | 相同；工具栏也使用 `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` 和 `Order`，或 `MenuChild.Group` |
| `ActivationConstraint`、`ClientContextKey` | 相同，且键更多 |
| `IEditBatch`、`ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | 一个 `int` 偏移量 |
| `Selection` | 一个 `TextRange` |
| `ITextViewTaggerProvider<T>`、`TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`、`RemoteUserControl`、`NotifyPropertyChangedObject`、`AsyncCommand` | 相同 |
| `LanguageServerProvider` | 相同 |
| `DebuggerVisualizerProvider` | 相同 |

## 区别 {#differences}

- **编辑：** 批次直接接收快照：`batch.Replace(view.Document, range, text)`。没有 `AsEditable(batch)`。
- **XAML：** 你把 XAML 作为字符串传给 `RemoteUserControl`。它不会通过与类同名的嵌入资源查找。
- **清单：** 没有 `.vsixmanifest`。生成过程根据你的代码创建 `.addin` 文件。
- **包：** 使用 `.odaddin` 文件而不是 `.vsix`，发布在 GitHub Releases 上而不是 Marketplace。
- **平台：** OpenDevelop 还运行在 macOS 和 Linux 上。请避免仅限 Windows 的 API，或在扩展的 `ExtensionMetadata` 中用 `InstallationTargetOperatingSystems` 加以限制。
- **语言服务：** 并非所有属于 Visual Studio 本身的功能（例如 Roslyn 工作区）都可用。
