# Éditeur et documents

Utilisez `Editor()` pour le texte des fichiers ouverts dans un éditeur, et `Documents()` pour les fichiers dans leur ensemble.

## Lire l'éditeur actif {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

L'instantané contient le `Document`, la `Selection` et le `CaretOffset`. Le texte ne change pas, même si l'utilisateur continue à saisir.

Les positions sont des décalages à partir du début du texte. Un `TextRange` est un décalage de début et une longueur.

| Pour obtenir | Utilisez |
|---|---|
| Le texte entier | `view.Document.Text` |
| Le texte sélectionné | `view.Selection.GetText(view.Document)` |
| Les lignes, numérotées à partir de 0 | `view.Document.Lines` |
| La ligne à un décalage donné | `view.Document.GetLineFromPosition(offset)` |

## Modifier le texte {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Un lot peut contenir un nombre quelconque d'appels à `Insert`, `Replace` et `Delete`, y compris pour plusieurs documents.
- Tous les décalages se rapportent à l'instantané. Ne les ajustez pas en fonction des modifications précédentes du même lot.
- Les modifications d'un même document ne doivent pas se chevaucher.
- Pour chaque document, l'ensemble du lot constitue une seule étape d'annulation.
- Si un document a changé après la prise de son instantané, rien n'est appliqué et `Succeeded` vaut false.

## Réagir aux changements {#react-to-changes}

Écrivez une contribution qui implémente `ITextViewOpenClosedListener`, `ITextViewChangedListener` ou les deux. Indiquez pour quels fichiers elle est destinée avec `ITextViewExtensionConfigurationProvider` :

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

## Travailler avec des fichiers {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` renvoie le texte de l'éditeur, modifications non enregistrées comprises, si le fichier est ouvert. Sinon, il lit le fichier sur le disque.

D'autres membres figurent dans la référence pour [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) et [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
