# Editor a dokumenty

Pro text souborů otevřených v editoru používejte `Editor()` a pro soubory jako celek `Documents()`.

## Čtení aktivního editoru {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Snímek obsahuje `Document`, `Selection` a `CaretOffset`. Text se nemění, ani když uživatel píše dál.

Pozice jsou posuny od začátku textu. `TextRange` je počáteční posun a délka.

| Chcete-li získat | Použijte |
|---|---|
| Celý text | `view.Document.Text` |
| Vybraný text | `view.Selection.GetText(view.Document)` |
| Řádky číslované od 0 | `view.Document.Lines` |
| Řádek na daném posunu | `view.Document.GetLineFromPosition(offset)` |

## Změna textu {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Dávka může obsahovat libovolný počet volání `Insert`, `Replace` a `Delete`, i pro několik dokumentů.
- Všechny posuny se vztahují ke snímku. Neupravujte je kvůli dřívějším úpravám ve stejné dávce.
- Úpravy jednoho dokumentu se nesmějí překrývat.
- Pro každý dokument je celá dávka jedním krokem Zpět.
- Pokud se dokument po pořízení snímku změnil, nepoužije se nic a `Succeeded` má hodnotu false.

## Reakce na změny {#react-to-changes}

Napište příspěvek, který implementuje `ITextViewOpenClosedListener`, `ITextViewChangedListener` nebo obojí. Pomocí `ITextViewExtensionConfigurationProvider` určete, pro které soubory je:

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

## Práce se soubory {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` vrací text z editoru včetně neuložených změn, pokud je soubor otevřen. Jinak soubor přečte z disku.

Další členy jsou v referenční dokumentaci pro [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) a [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
