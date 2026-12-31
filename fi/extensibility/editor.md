# Editori ja asiakirjat

Käytä `Editor()`-aluetta editorissa avoinna olevien tiedostojen tekstiin ja `Documents()`-aluetta tiedostoihin kokonaisuuksina.

## Lue aktiivinen editori {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Tilannevedos sisältää `Document`-, `Selection`- ja `CaretOffset`-ominaisuudet. Teksti ei muutu, vaikka käyttäjä jatkaisi kirjoittamista.

Sijainnit ovat siirtymiä tekstin alusta. `TextRange` koostuu alkusiirtymästä ja pituudesta.

| Haluat | Käytä |
|---|---|
| Koko tekstin | `view.Document.Text` |
| Valitun tekstin | `view.Selection.GetText(view.Document)` |
| Rivit, numerointi alkaa nollasta | `view.Document.Lines` |
| Rivin tietyssä siirtymässä | `view.Document.GetLineFromPosition(offset)` |

## Muuta tekstiä {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Erässä voi olla mikä tahansa määrä `Insert`-, `Replace`- ja `Delete`-kutsuja, myös useaan asiakirjaan.
- Kaikki siirtymät viittaavat tilannevedokseen. Älä säädä niitä saman erän aiempien muokkausten mukaan.
- Saman asiakirjan muokkaukset eivät saa mennä päällekkäin.
- Kunkin asiakirjan osalta koko erä on yksi kumoamisen vaihe.
- Jos asiakirja muuttui tilannevedoksen ottamisen jälkeen, mitään ei toteuteta ja `Succeeded` on false.

## Reagoi muutoksiin {#react-to-changes}

Kirjoita lisäys, joka toteuttaa rajapinnan `ITextViewOpenClosedListener`, `ITextViewChangedListener` tai molemmat. Kerro `ITextViewExtensionConfigurationProvider`-rajapinnalla, mille tiedostoille se on tarkoitettu:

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

## Työskentele tiedostojen kanssa {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` palauttaa editorissa olevan tekstin tallentamattomine muutoksineen, jos tiedosto on auki. Muuten se lukee tiedoston levyltä.

Lisää jäseniä on [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md)- ja [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md)-viitteissä.
