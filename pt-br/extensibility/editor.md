# Editor e documentos

Use `Editor()` para o texto de arquivos que estão abertos em um editor, e `Documents()` para arquivos como um todo.

## Ler o editor ativo {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

O instantâneo contém o `Document`, a `Selection` e o `CaretOffset`. O texto não muda, mesmo que o usuário continue digitando.

As posições são deslocamentos a partir do início do texto. Um `TextRange` é um deslocamento inicial e um comprimento.

| Para obter | Use |
|---|---|
| O texto inteiro | `view.Document.Text` |
| O texto selecionado | `view.Selection.GetText(view.Document)` |
| Linhas, numeradas a partir de 0 | `view.Document.Lines` |
| A linha em um deslocamento | `view.Document.GetLineFromPosition(offset)` |

## Alterar o texto {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Um lote pode conter qualquer número de chamadas `Insert`, `Replace` e `Delete`, inclusive para vários documentos.
- Todos os deslocamentos se referem ao instantâneo. Não os ajuste em função de edições anteriores no mesmo lote.
- As edições de um mesmo documento não podem se sobrepor.
- Para cada documento, o lote inteiro é um único passo de desfazer.
- Se um documento mudar depois que o instantâneo dele for obtido, nada é aplicado e `Succeeded` é false.

## Reagir a alterações {#react-to-changes}

Escreva uma contribuição que implemente `ITextViewOpenClosedListener`, `ITextViewChangedListener` ou ambos. Informe para quais arquivos ela se destina com `ITextViewExtensionConfigurationProvider`:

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

## Trabalhar com arquivos {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` retorna o texto no editor, incluindo as alterações não salvas, se o arquivo estiver aberto. Caso contrário, lê o arquivo do disco.

Há mais membros na referência de [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) e [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
