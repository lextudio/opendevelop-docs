# Editor e documenti

Usa `Editor()` per il testo dei file aperti in un editor e `Documents()` per i file nel loro insieme.

## Leggere l'editor attivo {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

L'istantanea contiene il `Document`, la `Selection` e il `CaretOffset`. Il testo non cambia, anche se l'utente continua a digitare.

Le posizioni sono scostamenti dall'inizio del testo. Un `TextRange` è uno scostamento iniziale e una lunghezza.

| Per ottenere | Usa |
|---|---|
| Tutto il testo | `view.Document.Text` |
| Il testo selezionato | `view.Selection.GetText(view.Document)` |
| Le righe, numerate da 0 | `view.Document.Lines` |
| La riga a uno scostamento | `view.Document.GetLineFromPosition(offset)` |

## Modificare il testo {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Un batch può contenere un numero qualsiasi di chiamate `Insert`, `Replace` e `Delete`, anche per più documenti.
- Tutti gli scostamenti si riferiscono all'istantanea. Non correggerli per le modifiche precedenti dello stesso batch.
- Le modifiche di uno stesso documento non devono sovrapporsi.
- Per ciascun documento, l'intero batch è un solo passaggio di annullamento.
- Se un documento è cambiato dopo l'acquisizione della sua istantanea, non viene applicato nulla e `Succeeded` è false.

## Reagire alle modifiche {#react-to-changes}

Scrivi un contributo che implementa `ITextViewOpenClosedListener`, `ITextViewChangedListener` o entrambi. Indica per quali file vale con `ITextViewExtensionConfigurationProvider`:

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

## Lavorare con i file {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` restituisce il testo dell'editor, comprese le modifiche non salvate, se il file è aperto. Altrimenti legge il file dal disco.

Altri membri sono nel riferimento di [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) e [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
