# Editor and documents

Use `Editor()` for the text of files that are open in an editor, and `Documents()` for files as a whole.

## Read the active editor {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

The snapshot contains the `Document`, the `Selection` and the `CaretOffset`. The text does not change, even if the user keeps
typing.

Positions are offsets from the start of the text. A `TextRange` is a start offset and a length.

| To get | Use |
|---|---|
| The whole text | `view.Document.Text` |
| The selected text | `view.Selection.GetText(view.Document)` |
| Lines, numbered from 0 | `view.Document.Lines` |
| The line at an offset | `view.Document.GetLineFromPosition(offset)` |

## Change text {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- A batch can contain any number of `Insert`, `Replace` and `Delete` calls, also for several documents.
- All offsets refer to the snapshot. Do not adjust them for earlier edits in the same batch.
- Edits of one document must not overlap.
- For each document, the whole batch is one undo step.
- If a document changed after its snapshot was taken, nothing is applied and `Succeeded` is false.

## React to changes {#react-to-changes}

Write a contribution that implements `ITextViewOpenClosedListener`, `ITextViewChangedListener` or both. Say which files it is
for with `ITextViewExtensionConfigurationProvider`:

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

## Work with files {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` returns the text in the editor, including unsaved changes, if the file is open. Otherwise it reads the
file from the disk.

More members are in the reference for [Editor](reference/OpenDevelop.Extensibility.Editor.md) and
[Documents](reference/OpenDevelop.Extensibility.Documents.md).
