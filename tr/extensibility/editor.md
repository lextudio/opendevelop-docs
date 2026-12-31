# Düzenleyici ve belgeler

Bir düzenleyicide açık olan dosyaların metni için `Editor()`, bütün olarak dosyalar için `Documents()` kullanın.

## Etkin düzenleyiciyi okuma {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

Anlık görüntü `Document`, `Selection` ve `CaretOffset` içerir. Kullanıcı yazmayı sürdürse bile metin değişmez.

Konumlar, metnin başından itibaren uzaklıklardır. `TextRange`, bir başlangıç uzaklığı ve bir uzunluktur.

| Elde etmek için | Kullanın |
|---|---|
| Bütün metin | `view.Document.Text` |
| Seçili metin | `view.Selection.GetText(view.Document)` |
| Satırlar, 0'dan numaralanır | `view.Document.Lines` |
| Bir uzaklıktaki satır | `view.Document.GetLineFromPosition(offset)` |

## Metni değiştirme {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Bir toplu iş, birkaç belge için de olmak üzere istenen sayıda `Insert`, `Replace` ve `Delete` çağrısı içerebilir.
- Bütün uzaklıklar anlık görüntüye göredir. Aynı toplu işteki önceki düzenlemeler için onları ayarlamayın.
- Bir belgenin düzenlemeleri birbiriyle çakışmamalıdır.
- Her belge için toplu işin tamamı tek bir geri alma adımıdır.
- Bir belge, anlık görüntüsü alındıktan sonra değiştiyse hiçbir şey uygulanmaz ve `Succeeded` false olur.

## Değişikliklere tepki verme {#react-to-changes}

`ITextViewOpenClosedListener`, `ITextViewChangedListener` veya her ikisini uygulayan bir katkı yazın. Hangi dosyalar için olduğunu `ITextViewExtensionConfigurationProvider` ile belirtin:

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

## Dosyalarla çalışma {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync`, dosya açıksa kaydedilmemiş değişiklikler dahil düzenleyicideki metni döndürür. Aksi takdirde dosyayı diskten okur.

Diğer üyeler [Düzenleyici](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) ve [Belgeler](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md) başvuru sayfalarındadır.
