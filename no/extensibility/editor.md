# Redigeringsprogrammet og dokumenter

Bruk `Editor()` for teksten i filer som er åpne i et redigeringsprogram, og `Documents()` for filer som helhet.

## Lese det aktive redigeringsprogrammet {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Øyeblikksbildet inneholder `Document`, `Selection` og `CaretOffset`. Teksten endres ikke, selv om brukeren fortsetter å skrive.

Posisjoner er forskyvninger fra starten av teksten. Et `TextRange` er en startforskyvning og en lengde.

| For å få | Bruk |
|---|---|
| Hele teksten | `view.Document.Text` |
| Den merkede teksten | `view.Selection.GetText(view.Document)` |
| Linjer, nummerert fra 0 | `view.Document.Lines` |
| Linjen ved en forskyvning | `view.Document.GetLineFromPosition(offset)` |

## Endre tekst {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- En sats kan inneholde et vilkårlig antall `Insert`-, `Replace`- og `Delete`-kall, også for flere dokumenter.
- Alle forskyvninger viser til øyeblikksbildet. Ikke juster dem for tidligere redigeringer i samme sats.
- Redigeringer i ett dokument kan ikke overlappe.
- For hvert dokument er hele satsen ett angretrinn.
- Hvis et dokument er endret etter at øyeblikksbildet ble tatt, utføres ingenting, og `Succeeded` er false.

## Reagere på endringer {#react-to-changes}

Skriv et bidrag som implementerer `ITextViewOpenClosedListener`, `ITextViewChangedListener` eller begge. Oppgi hvilke filer det gjelder for, med `ITextViewExtensionConfigurationProvider`:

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

## Arbeide med filer {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` returnerer teksten i redigeringsprogrammet, inkludert ulagrede endringer, hvis filen er åpen. Ellers leses filen fra disken.

Flere medlemmer finnes i referansen for [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) og [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
