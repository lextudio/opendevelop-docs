# Redigerare och dokument

Använd `Editor()` för texten i filer som är öppna i en redigerare, och `Documents()` för filer i sin helhet.

## Läs den aktiva redigeraren {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Ögonblicksbilden innehåller `Document`, `Selection` och `CaretOffset`. Texten ändras inte, även om användaren fortsätter att skriva.

Positioner är förskjutningar från textens början. Ett `TextRange` är en startförskjutning och en längd.

| För att få | Använd |
|---|---|
| Hela texten | `view.Document.Text` |
| Den markerade texten | `view.Selection.GetText(view.Document)` |
| Rader, numrerade från 0 | `view.Document.Lines` |
| Raden vid en förskjutning | `view.Document.GetLineFromPosition(offset)` |

## Ändra text {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- En batch kan innehålla valfritt antal anrop av `Insert`, `Replace` och `Delete`, även för flera dokument.
- Alla förskjutningar avser ögonblicksbilden. Justera dem inte för tidigare redigeringar i samma batch.
- Redigeringar i ett dokument får inte överlappa.
- För varje dokument är hela batchen ett enda ångringssteg.
- Om ett dokument har ändrats efter att dess ögonblicksbild togs tillämpas ingenting och `Succeeded` är false.

## Reagera på ändringar {#react-to-changes}

Skriv ett bidrag som implementerar `ITextViewOpenClosedListener`, `ITextViewChangedListener` eller båda. Ange vilka filer det gäller med `ITextViewExtensionConfigurationProvider`:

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

## Arbeta med filer {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` returnerar texten i redigeraren, inklusive osparade ändringar, om filen är öppen. Annars läser den filen från disken.

Fler medlemmar finns i referensen för [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) och [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
