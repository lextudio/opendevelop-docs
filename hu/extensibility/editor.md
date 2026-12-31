# Szerkesztő és dokumentumok

A szerkesztőben megnyitott fájlok szövegéhez használja az `Editor()`, a fájlok egészéhez pedig a `Documents()` tagot.

## Az aktív szerkesztő beolvasása {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

A pillanatkép tartalmazza a `Document`, a `Selection` és a `CaretOffset` értékét. A szöveg akkor sem változik, ha a felhasználó tovább gépel.

A pozíciók a szöveg elejétől számított eltolások. A `TextRange` egy kezdő eltolásból és egy hosszból áll.

| Amire szüksége van | Megoldás |
|---|---|
| A teljes szöveg | `view.Document.Text` |
| A kijelölt szöveg | `view.Selection.GetText(view.Document)` |
| Sorok, 0-tól számozva | `view.Document.Lines` |
| Az adott eltoláson lévő sor | `view.Document.GetLineFromPosition(offset)` |

## Szöveg módosítása {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Egy köteg tetszőleges számú `Insert`, `Replace` és `Delete` hívást tartalmazhat, akár több dokumentumra is.
- Minden eltolás a pillanatképre vonatkozik. Ne igazítsa őket ugyanannak a kötegnek a korábbi módosításaihoz.
- Egy dokumentum módosításai nem fedhetik át egymást.
- A teljes köteg dokumentumonként egyetlen visszavonási lépés.
- Ha egy dokumentum megváltozott a pillanatkép elkészítése után, semmi sem lép érvénybe, és a `Succeeded` értéke hamis.

## Reagálás a változásokra {#react-to-changes}

Írjon egy hozzájárulást, amely megvalósítja az `ITextViewOpenClosedListener` vagy az `ITextViewChangedListener` felületet, esetleg mindkettőt. Az `ITextViewExtensionConfigurationProvider` segítségével adja meg, mely fájlokra vonatkozik:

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

## Munka fájlokkal {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

A `GetDocumentTextAsync` a szerkesztőben lévő szöveget adja vissza a mentetlen módosításokkal együtt, ha a fájl meg van nyitva. Egyébként a lemezről olvassa be a fájlt.

További tagok a [Szerkesztő](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) és a [Dokumentumok](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md) referenciájában találhatók.
