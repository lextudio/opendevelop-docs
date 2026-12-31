# Редактор и документы

Используйте `Editor()` для текста файлов, открытых в редакторе, а `Documents()` — для файлов целиком.

## Чтение активного редактора {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Снимок содержит `Document`, `Selection` и `CaretOffset`. Текст не меняется, даже если пользователь продолжает печатать.

Позиции — это смещения от начала текста. `TextRange` — это начальное смещение и длина.

| Чтобы получить | Используйте |
|---|---|
| Весь текст | `view.Document.Text` |
| Выделенный текст | `view.Selection.GetText(view.Document)` |
| Строки, нумерация с 0 | `view.Document.Lines` |
| Строку по смещению | `view.Document.GetLineFromPosition(offset)` |

## Изменение текста {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Пакет изменений может содержать любое число вызовов `Insert`, `Replace` и `Delete`, в том числе для нескольких документов.
- Все смещения относятся к снимку. Не корректируйте их с учётом предыдущих правок того же пакета.
- Правки одного документа не должны перекрываться.
- Для каждого документа весь пакет — это один шаг отмены.
- Если документ изменился после получения его снимка, ничего не применяется, а `Succeeded` равно false.

## Реакция на изменения {#react-to-changes}

Напишите вклад, реализующий `ITextViewOpenClosedListener`, `ITextViewChangedListener` или оба. Укажите, для каких файлов он предназначен, с помощью `ITextViewExtensionConfigurationProvider`:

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

## Работа с файлами {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` возвращает текст из редактора, включая несохранённые изменения, если файл открыт. Иначе файл читается с диска.

Остальные члены описаны в справочниках по [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) и [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
