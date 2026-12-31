# エディターとドキュメント

エディターで開いているファイルのテキストには `Editor()` を、ファイル全体の扱いには `Documents()` を使います。

## アクティブなエディターを読み取る {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

スナップショットには、`Document`、`Selection`、`CaretOffset` が含まれます。ユーザーが入力を続けても、テキストは変化しません。

位置は、テキストの先頭からのオフセットです。`TextRange` は、開始オフセットと長さです。

| 取得するもの | 使うもの |
|---|---|
| テキスト全体 | `view.Document.Text` |
| 選択したテキスト | `view.Selection.GetText(view.Document)` |
| 行 (0 から番号を付ける) | `view.Document.Lines` |
| あるオフセットの行 | `view.Document.GetLineFromPosition(offset)` |

## テキストを変更する {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- バッチには、`Insert`、`Replace`、`Delete` の呼び出しをいくつでも含められます。複数のドキュメントにまたがってもかまいません。
- すべてのオフセットは、スナップショットを基準とします。同じバッチ内の先行する編集に合わせて調整しないでください。
- 1 つのドキュメントに対する編集は、重なってはいけません。
- ドキュメントごとに、バッチ全体が 1 回の「元に戻す」の単位になります。
- スナップショットの取得後にドキュメントが変更されていた場合は、何も適用されず、`Succeeded` は false になります。

## 変更に対応する {#react-to-changes}

`ITextViewOpenClosedListener`、`ITextViewChangedListener`、またはその両方を実装するコントリビューションを作成します。対象のファイルは `ITextViewExtensionConfigurationProvider` で指定します。

```csharp
[Contribution]
public sealed class MarkdownListener : ExtensionPart, ITextViewChangedListener, ITextViewExtensionConfigurationProvider
{
	public TextViewExtensionConfiguration TextViewExtensionConfiguration => new() {
		AppliesTo = [DocumentFilter.FromGlobPattern("**/*.md")],
	};

	public Task TextViewChangedAsync(TextViewChangedArgs args, CancellationToken cancellationToken)
		=> Task.CompletedTask; // args.After is the new snapshot.
}
```

## ファイルを扱う {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` は、ファイルが開いている場合、保存していない変更を含むエディター内のテキストを返します。開いていない場合は、ディスクからファイルを読み取ります。

その他のメンバーは、[Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) と [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md) のリファレンスにあります。
