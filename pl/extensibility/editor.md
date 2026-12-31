# Edytor i dokumenty

Do tekstu plików otwartych w edytorze używaj `Editor()`, a do plików jako całości `Documents()`.

## Odczyt aktywnego edytora {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Migawka zawiera `Document`, `Selection` i `CaretOffset`. Tekst się nie zmienia, nawet gdy użytkownik nadal pisze.

Pozycje to przesunięcia od początku tekstu. `TextRange` to przesunięcie początkowe i długość.

| Aby uzyskać | Użyj |
|---|---|
| Cały tekst | `view.Document.Text` |
| Zaznaczony tekst | `view.Selection.GetText(view.Document)` |
| Wiersze, numerowane od 0 | `view.Document.Lines` |
| Wiersz w danym przesunięciu | `view.Document.GetLineFromPosition(offset)` |

## Zmiana tekstu {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Partia może zawierać dowolną liczbę wywołań `Insert`, `Replace` i `Delete`, także dla kilku dokumentów.
- Wszystkie przesunięcia odnoszą się do migawki. Nie dostosowuj ich do wcześniejszych edycji w tej samej partii.
- Edycje jednego dokumentu nie mogą się nakładać.
- Dla każdego dokumentu cała partia jest jednym krokiem cofania.
- Jeśli dokument zmienił się po pobraniu jego migawki, nic nie zostaje zastosowane, a `Succeeded` ma wartość false.

## Reagowanie na zmiany {#react-to-changes}

Napisz wkład, który implementuje `ITextViewOpenClosedListener`, `ITextViewChangedListener` lub oba. Za pomocą `ITextViewExtensionConfigurationProvider` określ, dla których plików jest przeznaczony:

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

## Praca z plikami {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` zwraca tekst z edytora, wraz z niezapisanymi zmianami, jeśli plik jest otwarty. W przeciwnym razie odczytuje plik z dysku.

Więcej składowych opisuje dokumentacja [edytora](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) i [dokumentów](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
