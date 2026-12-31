# 도구 창과 대화 상자

확장은 다른 프로세스에서 실행되므로 IDE에 컨트롤을 만들 수 없습니다. 대신 XAML과 데이터 컨텍스트 두 가지를 제공합니다. OpenDevelop이 XAML을 렌더링하고 프로세스 간에 바인딩을 최신 상태로 유지합니다.

이 가이드의 전체 코드는 [WordCount](../../extensibility/samples/WordCount) 샘플에 있습니다.

## 도구 창 {#the-tool-window}

```csharp
[Contribution]
public sealed class WordCountToolWindow : ToolWindow
{
	public override ToolWindowConfiguration ToolWindowConfiguration => new("Word Count") {
		Placement = ToolWindowPlacement.Bottom,
		AllowAutoCreation = false,
	};

	public override Task<RemoteUserControl> GetContentAsync(CancellationToken cancellationToken)
		=> Task.FromResult(new RemoteUserControl(WordCountData.Shared, Xaml));
}
```

`Placement`는 창이 처음 나타나는 위치입니다. `Left`, `Right`, `Bottom`, `Floating`, 또는 열려 있는 파일 옆의 탭인 `Document`입니다. `AllowAutoCreation = false`이면 사용자나 코드가 표시할 때까지 닫혀 있습니다.

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML에는 다음과 같은 제한이 있습니다.

- 표준 WPF 형식만 사용할 수 있으며, 자체 컨트롤이나 변환기는 사용할 수 없습니다.
- 코드 숨김과 이벤트 처리기가 없습니다. 바인딩과 명령을 사용하세요.
- 함께 배포하는 이미지를 표시하려면 일반 경로가 아니라 `file:///` URI에 바인딩하세요.

## 데이터 컨텍스트 {#the-data-context}

`NotifyPropertyChangedObject`에서 파생합니다. 속성은 `SetProperty`로 설정하고, 단추에는 `AsyncCommand`를 사용합니다.

```csharp
public sealed class WordCountData : NotifyPropertyChangedObject
{
	string summary = "";

	public WordCountData()
		=> Clear = new AsyncCommand((parameter, cancellationToken) => {
			Summary = "";
			return Task.CompletedTask;
		});

	public string Summary {
		get => summary;
		set => SetProperty(ref summary, value);
	}

	public AsyncCommand Clear { get; }
}
```

속성은 텍스트, 숫자, 부울, 그런 다른 객체, 그리고 그 목록일 수 있습니다. 바뀌는 목록에는 `ObservableList<T>`를 사용합니다. 프로세스가 끝나면 IDE는 새 데이터 컨텍스트로 도구 창을 다시 만들므로, 잃으면 안 되는 것은 저장해 두세요.

## 표시하기 {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## 프롬프트와 대화 상자 {#prompts-and-dialogs}

질문에는 XAML이 전혀 필요 없습니다.

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

자체 콘텐츠를 사용하려면 `RemoteUserControl`을 `ShowDialogAsync`에 전달합니다.

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

더 많은 멤버는 [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md)와 [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md) 참조에 있습니다.
