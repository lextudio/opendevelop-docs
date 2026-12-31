# Editor e documentos

Utilize `Editor()` para o texto dos ficheiros abertos num editor e `Documents()` para os ficheiros como um todo.

## Ler o editor ativo {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

O instantâneo contém o `Document`, a `Selection` e o `CaretOffset`. O texto não muda, mesmo que o utilizador continue a escrever.

As posições são deslocamentos a partir do início do texto. Um `TextRange` é um deslocamento inicial e um comprimento.

| Para obter | Utilize |
|---|---|
| O texto completo | `view.Document.Text` |
| O texto selecionado | `view.Selection.GetText(view.Document)` |
| As linhas, numeradas a partir de 0 | `view.Document.Lines` |
| A linha num deslocamento | `view.Document.GetLineFromPosition(offset)` |

## Alterar texto {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Um lote pode conter qualquer número de chamadas `Insert`, `Replace` e `Delete`, também para vários documentos.
- Todos os deslocamentos se referem ao instantâneo. Não os ajuste em função de edições anteriores no mesmo lote.
- As edições de um documento não se podem sobrepor.
- Para cada documento, o lote inteiro é um único passo de anulação.
- Se um documento tiver mudado depois de obtido o seu instantâneo, nada é aplicado e `Succeeded` é falso.

## Reagir a alterações {#react-to-changes}

Escreva uma contribuição que implemente `ITextViewOpenClosedListener`, `ITextViewChangedListener` ou ambos. Indique para que ficheiros é com `ITextViewExtensionConfigurationProvider`:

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

## Trabalhar com ficheiros {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` devolve o texto no editor, incluindo as alterações por guardar, se o ficheiro estiver aberto. Caso contrário, lê o ficheiro do disco.

Há mais membros na referência do [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) e dos [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
