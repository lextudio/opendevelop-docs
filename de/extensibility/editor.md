# Editor und Dokumente

Verwenden Sie `Editor()` für den Text von Dateien, die in einem Editor geöffnet sind, und `Documents()` für Dateien als Ganzes.

## Den aktiven Editor lesen {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Die Momentaufnahme enthält das `Document`, die `Selection` und den `CaretOffset`. Der Text ändert sich nicht, auch wenn der Benutzer weitertippt.

Positionen sind Offsets vom Anfang des Texts. Ein `TextRange` ist ein Startoffset und eine Länge.

| Um zu erhalten | Verwenden Sie |
|---|---|
| Den gesamten Text | `view.Document.Text` |
| Den ausgewählten Text | `view.Selection.GetText(view.Document)` |
| Zeilen, ab 0 nummeriert | `view.Document.Lines` |
| Die Zeile an einem Offset | `view.Document.GetLineFromPosition(offset)` |

## Text ändern {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Ein Stapel kann beliebig viele Aufrufe von `Insert`, `Replace` und `Delete` enthalten, auch für mehrere Dokumente.
- Alle Offsets beziehen sich auf die Momentaufnahme. Passen Sie sie nicht an frühere Änderungen im selben Stapel an.
- Änderungen an einem Dokument dürfen sich nicht überlappen.
- Für jedes Dokument ist der gesamte Stapel ein einziger Rückgängig-Schritt.
- Wenn sich ein Dokument geändert hat, nachdem seine Momentaufnahme erstellt wurde, wird nichts angewendet, und `Succeeded` ist false.

## Auf Änderungen reagieren {#react-to-changes}

Schreiben Sie einen Beitrag, der `ITextViewOpenClosedListener`, `ITextViewChangedListener` oder beide implementiert. Geben Sie mit `ITextViewExtensionConfigurationProvider` an, für welche Dateien er gilt:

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

## Mit Dateien arbeiten {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` gibt den Text im Editor zurück, einschließlich nicht gespeicherter Änderungen, wenn die Datei geöffnet ist. Andernfalls wird die Datei vom Datenträger gelesen.

Weitere Member stehen in der Referenz zu [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) und [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
