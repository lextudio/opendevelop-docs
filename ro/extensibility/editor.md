# Editorul și documentele

Folosiți `Editor()` pentru textul fișierelor deschise într-un editor și `Documents()` pentru fișiere în ansamblu.

## Citiți editorul activ {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Instantaneul conține `Document`, `Selection` și `CaretOffset`. Textul nu se schimbă, chiar dacă utilizatorul continuă să tasteze.

Pozițiile sunt decalaje față de începutul textului. Un `TextRange` este un decalaj de început și o lungime.

| Pentru a obține | Folosiți |
|---|---|
| Tot textul | `view.Document.Text` |
| Textul selectat | `view.Selection.GetText(view.Document)` |
| Liniile, numerotate de la 0 | `view.Document.Lines` |
| Linia de la un decalaj | `view.Document.GetLineFromPosition(offset)` |

## Modificați textul {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Un lot poate conține oricâte apeluri `Insert`, `Replace` și `Delete`, chiar și pentru mai multe documente.
- Toate decalajele se referă la instantaneu. Nu le ajustați pentru editările anterioare din același lot.
- Editările unui document nu trebuie să se suprapună.
- Pentru fiecare document, întregul lot este un singur pas de anulare.
- Dacă un document s-a schimbat după ce i s-a luat instantaneul, nu se aplică nimic, iar `Succeeded` este false.

## Reacționați la modificări {#react-to-changes}

Scrieți o contribuție care implementează `ITextViewOpenClosedListener`, `ITextViewChangedListener` sau pe amândouă. Spuneți pentru ce fișiere este cu `ITextViewExtensionConfigurationProvider`:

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

## Lucrați cu fișiere {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` returnează textul din editor, inclusiv modificările nesalvate, dacă fișierul este deschis. Altfel, citește fișierul de pe disc.

Mai mulți membri se găsesc în referința pentru [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) și [Documente](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
