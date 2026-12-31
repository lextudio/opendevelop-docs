# Editor en documenten

Gebruik `Editor()` voor de tekst van bestanden die in een editor zijn geopend, en `Documents()` voor bestanden als geheel.

## De actieve editor lezen {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

De momentopname bevat het `Document`, de `Selection` en de `CaretOffset`. De tekst verandert niet, ook niet als de gebruiker doortypt.

Posities zijn verschuivingen vanaf het begin van de tekst. Een `TextRange` bestaat uit een beginpositie en een lengte.

| Om te krijgen | Gebruik |
|---|---|
| De hele tekst | `view.Document.Text` |
| De geselecteerde tekst | `view.Selection.GetText(view.Document)` |
| Regels, genummerd vanaf 0 | `view.Document.Lines` |
| De regel op een positie | `view.Document.GetLineFromPosition(offset)` |

## Tekst wijzigen {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Een batch kan een willekeurig aantal aanroepen van `Insert`, `Replace` en `Delete` bevatten, ook voor meerdere documenten.
- Alle posities verwijzen naar de momentopname. Pas ze niet aan voor eerdere bewerkingen in dezelfde batch.
- Bewerkingen van één document mogen elkaar niet overlappen.
- Voor elk document is de hele batch één stap voor ongedaan maken.
- Als een document is gewijzigd nadat de momentopname ervan is genomen, wordt er niets toegepast en is `Succeeded` onwaar.

## Reageren op wijzigingen {#react-to-changes}

Schrijf een bijdrage die `ITextViewOpenClosedListener`, `ITextViewChangedListener` of beide implementeert. Geef met `ITextViewExtensionConfigurationProvider` aan voor welke bestanden deze bedoeld is:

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

## Met bestanden werken {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` geeft de tekst in de editor terug, inclusief niet-opgeslagen wijzigingen, als het bestand geopend is. Anders wordt het bestand van de schijf gelezen.

Meer leden vindt u in de naslag voor [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) en [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
