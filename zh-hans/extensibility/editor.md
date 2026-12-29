# 编辑器和文档

`Editor()` 用于处理在编辑器里打开的文件的文本，`Documents()` 用于把文件作为整体来处理。

## 读取活动编辑器 {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

快照包含 `Document`、`Selection` 和 `CaretOffset`。即使用户继续输入，快照里的文本也不会改变。

位置是相对于文本开头的偏移量。`TextRange` 由起始偏移量和长度组成。

| 要获取的内容 | 使用 |
|---|---|
| 全部文本 | `view.Document.Text` |
| 选中的文本 | `view.Selection.GetText(view.Document)` |
| 所有行（从 0 开始编号） | `view.Document.Lines` |
| 某个偏移量所在的行 | `view.Document.GetLineFromPosition(offset)` |

## 修改文本 {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- 一个批次可以包含任意数量的 `Insert`、`Replace` 和 `Delete` 调用，也可以针对多个文档。
- 所有偏移量都以快照为准。不要为同一批次里前面的编辑调整它们。
- 同一文档内的编辑不能重叠。
- 对每个文档来说，整个批次是一个撤销步骤。
- 如果某个文档在取得快照之后发生了变化，则什么都不会应用，`Succeeded` 为 false。

## 响应更改 {#react-to-changes}

编写一个实现 `ITextViewOpenClosedListener`、`ITextViewChangedListener` 或两者的贡献。用 `ITextViewExtensionConfigurationProvider` 说明它针对哪些文件：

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

## 处理文件 {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

如果文件已打开，`GetDocumentTextAsync` 返回编辑器中的文本，包括未保存的更改。否则它从磁盘读取文件。

更多成员见 [Editor 参考（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md)和 [Documents 参考（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md)。
