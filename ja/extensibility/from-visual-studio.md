# Visual Studio からの移行

`OpenDevelop.Extensibility` は、Microsoft の [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) SDK の設計に従っています。その SDK を知っていれば、ほとんどの名前に見覚えがあるはずです。ただし別の実装です。バイナリ互換もソース互換もなく、Visual Studio の拡張機能は移植して再ビルドする必要があります。

古い VSSDK をベースにした拡張機能 (`AsyncPackage`、`.vsct` ファイル、MEF のエディター コンポーネント) には、直接の対応物はありません。

## 名前 {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`、`ExtensionConfiguration`、`ExtensionMetadata` | 同じ |
| `Command`、`CommandConfiguration`、`ToggleCommand` | 同じ |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`、`ToolbarConfiguration`、`MenuChild` | 同じ。ツール バーも `MenuChild` を使います |
| `GroupPlacement` | `SeparatorBefore` と `Order`、または `MenuChild.Group` |
| `ActivationConstraint`、`ClientContextKey` | 同じ (キーが追加されています) |
| `IEditBatch`、`ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | `int` のオフセット |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`、`TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`、`RemoteUserControl`、`NotifyPropertyChangedObject`、`AsyncCommand` | 同じ |
| `LanguageServerProvider` | 同じ |
| `DebuggerVisualizerProvider` | 同じ |

## 違い {#differences}

- **編集:** バッチはスナップショットを直接受け取ります: `batch.Replace(view.Document, range, text)`。`AsEditable(batch)` はありません。
- **XAML:** XAML は文字列として `RemoteUserControl` に渡します。クラスと同じ名前の埋め込みリソースから検索されることはありません。
- **マニフェスト:** `.vsixmanifest` はありません。ビルドがコードから `.addin` ファイルを作成します。
- **パッケージ:** `.vsix` の代わりに `.odaddin` ファイルを使い、Marketplace の代わりに GitHub Releases で公開します。
- **プラットフォーム:** OpenDevelop は macOS と Linux でも動作します。Windows 専用の API は避けるか、`ExtensionMetadata` の `InstallationTargetOperatingSystems` で拡張機能を制限してください。
- **言語サービス:** Roslyn ワークスペースなど、Visual Studio 本体に属するすべてが使えるわけではありません。
