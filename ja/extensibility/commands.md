# コマンド

コマンドとは、ユーザーがメニュー、ツール バー、キーボードから実行できるものです。`Command` から派生し、クラスに `[Contribution]` を付け、`CommandConfiguration` で内容を記述します。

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

完全なコードは [InsertGuid](../../extensibility/samples/InsertGuid) サンプルにあります。

## コマンドが表示される場所 {#where-a-command-appears}

`CommandPlacement.KnownPlacements` には、IDE のメニュー、コンテキスト メニュー、ツール バーが一覧されています。1 つのコマンドに複数の配置先を指定できます。

| 目的 | 使うもの |
|---|---|
| メニュー内のコマンドの順序を指定する | `Order`。上に区切り線を入れるには `SeparatorBefore` |
| IDE の項目の隣にコマンドを置く | その項目の ID を指定した `InsertBefore` または `InsertAfter` |
| ある配置先だけ別の順序にする | `placement.WithPriority(...)` または `placement.WithInsertPosition(...)` |
| サブメニューを作成する | `CommandPlacement.Submenu(...)`、または子を持つ `MenuConfiguration` |

## 外観 {#how-it-looks}

- `Icon` には、`ImageMoniker.KnownValues` の値か、IDE の画像リソースの名前を指定します。
- `IconSettings` で、アイコンのみか、アイコンとテキストかを選びます。
- `TooltipText` はツールヒントです。

## ショートカット {#shortcuts}

`CommandShortcut` は、修飾キーと組み合わせた 1 つのキーか、`Ctrl+K, Ctrl+C` のように 2 つを順に押す組み合わせ (コード ショートカット) です。キーには WPF の `Key` 列挙型の名前 (`G`、`F8`、`D1`、`OemPlus` など) を使います。ショートカットは既定値にすぎません。ユーザーは **[ツール] > [オプション] > [全般] > [キーボード]** で変更できます。

キーが一部の場所でだけコマンドを実行するようにするには、ショートカットの `ActivationConstraint` を設定します。制約を満たさない間は、他のコマンドがそのキーを使えます。ユーザーが選んだショートカットは常に有効です。

## 使える条件 {#when-it-is-available}

IDE が自分で評価できる条件には、`EnabledWhen` と `VisibleWhen` を使います。[拡張機能のしくみ](concepts.md#5-constraints-are-data)で説明しています。自分のコードでしか判断できない場合は、`SetEnabledState` または `SetVisibilityState` を呼び出します。どちらも、`null` を渡すまで制約より優先されます。

実行中はコマンドを無視するには、`DisableDuringExecution` を設定します。

## ユーザーが見ていたもの {#what-the-user-was-looking-at}

`IClientContext` は、ユーザーがコマンドを実行した時点の状況を表します。

| 呼び出し | 結果 |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | アクティブなドキュメント |
| `context.GetSelectedPathAsync(...)` | クリックされた項目 (ソリューション エクスプローラーのファイルなど) |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | アクティブなエディターのテキスト、選択範囲、キャレット |

該当するものがない場合はいずれも `null` を返すので、確認してください。

## その他の種類のコマンド {#other-kinds-of-commands}

- **チェック ボックス:** `ToggleCommand` から派生し、`IsChecked` を設定します。
- **起動のたびに実行:** `RunAtStartup` を設定します。IDE が毎回プロセスを起動することになるので、使いすぎないでください。
- **実行時にしかわからない一覧:** `DynamicCommandAnchor` を参照してください。

詳細は[リファレンス](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md)を参照してください。
