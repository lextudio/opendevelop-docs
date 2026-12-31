# 편집기와 문서

편집기에 열려 있는 파일의 텍스트에는 `Editor()`를, 파일 전체에는 `Documents()`를 사용합니다.

## 활성 편집기 읽기 {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

스냅숏에는 `Document`, `Selection`, `CaretOffset`이 있습니다. 사용자가 계속 입력해도 텍스트는 바뀌지 않습니다.

위치는 텍스트 시작 부분부터의 오프셋입니다. `TextRange`는 시작 오프셋과 길이입니다.

| 얻으려는 것 | 사용 |
|---|---|
| 전체 텍스트 | `view.Document.Text` |
| 선택한 텍스트 | `view.Selection.GetText(view.Document)` |
| 0부터 번호를 매긴 줄 | `view.Document.Lines` |
| 특정 오프셋의 줄 | `view.Document.GetLineFromPosition(offset)` |

## 텍스트 변경 {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- 배치에는 `Insert`, `Replace`, `Delete` 호출을 원하는 만큼 넣을 수 있으며, 여러 문서에 대해서도 가능합니다.
- 모든 오프셋은 스냅숏을 기준으로 합니다. 같은 배치의 앞선 편집에 맞춰 조정하지 마세요.
- 한 문서의 편집은 서로 겹치면 안 됩니다.
- 각 문서에서 배치 전체는 실행 취소 한 단계입니다.
- 스냅숏을 만든 뒤에 문서가 바뀌었다면 아무것도 적용되지 않고 `Succeeded`는 false입니다.

## 변경에 반응하기 {#react-to-changes}

`ITextViewOpenClosedListener`, `ITextViewChangedListener` 또는 둘 다를 구현하는 기여를 작성합니다. 어떤 파일을 대상으로 하는지는 `ITextViewExtensionConfigurationProvider`로 지정합니다.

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

## 파일 다루기 {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync`는 파일이 열려 있으면 저장하지 않은 변경 내용을 포함한 편집기의 텍스트를 반환합니다. 그렇지 않으면 디스크에서 파일을 읽습니다.

더 많은 멤버는 [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md)와 [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md) 참조에 있습니다.
