# 編輯器與文件

在編輯器中開啟的檔案，其文字用 `Editor()`；整個檔案層級的操作用 `Documents()`。

## 讀取使用中的編輯器 {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

快照包含 `Document`、`Selection` 和 `CaretOffset`。即使使用者繼續打字，其中的文字也不會改變。

位置是從文字開頭算起的位移。`TextRange` 由起始位移和長度組成。

| 要取得 | 使用 |
|---|---|
| 全部文字 | `view.Document.Text` |
| 選取的文字 | `view.Selection.GetText(view.Document)` |
| 各行，從 0 開始編號 | `view.Document.Lines` |
| 某個位移所在的行 | `view.Document.GetLineFromPosition(offset)` |

## 變更文字 {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- 一個批次可以包含任意數量的 `Insert`、`Replace` 和 `Delete` 呼叫，也可以跨多個文件。
- 所有位移都以快照為準。不要為了同一批次中較早的編輯而調整它們。
- 同一文件的多個編輯不得重疊。
- 對每個文件而言，整個批次是一個復原步驟。
- 如果某個文件在取得快照之後已改變，則不套用任何內容，`Succeeded` 為 false。

## 回應變更 {#react-to-changes}

撰寫一個實作 `ITextViewOpenClosedListener`、`ITextViewChangedListener` 或兩者的貢獻項目。用 `ITextViewExtensionConfigurationProvider` 指明它適用於哪些檔案：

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

## 處理檔案 {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

如果檔案已開啟，`GetDocumentTextAsync` 回傳編輯器中的文字，包含尚未儲存的變更。否則它會從磁碟讀取檔案。

更多成員請見 [Editor（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md)和 [Documents（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md)的參考文件。
