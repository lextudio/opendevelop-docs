# 工具視窗與對話方塊

你的擴充功能在另一個處理序中執行，所以無法在 IDE 中建立控制項。它改為提供兩樣東西：XAML 和資料內容。OpenDevelop 呈現 XAML，並跨處理序讓繫結保持最新。

本指南的完整程式碼在 [WordCount](../../extensibility/samples/WordCount) 範例中。

## 工具視窗 {#the-tool-window}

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

`Placement` 是視窗第一次出現的位置：`Left`、`Right`、`Bottom`、`Floating`，或 `Document`（作為與已開啟檔案並列的索引標籤）。設定 `AllowAutoCreation = false` 時，它會保持關閉，直到使用者或你的程式碼顯示它。

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML 有以下限制：

- 只能使用標準 WPF 型別，不能使用自己的控制項或轉換器。
- 沒有程式碼後置，也沒有事件處理常式。請使用繫結和命令。
- 要顯示你附帶的影像，請繫結到它的 `file:///` URI，而不是一般路徑。

## 資料內容 {#the-data-context}

繼承 `NotifyPropertyChangedObject`。透過 `SetProperty` 設定屬性，按鈕則使用 `AsyncCommand`：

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

屬性可以是文字、數字、布林值、其他此類物件，以及它們的清單。會變動的清單請用 `ObservableList<T>`。如果你的處理序結束，IDE 會以新的資料內容重新建立工具視窗，所以任何不能遺失的東西都要儲存起來。

## 顯示視窗 {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## 提示訊息和對話方塊 {#prompts-and-dialogs}

只是問一個問題時，不需要任何 XAML：

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

要顯示自己的內容，請把 `RemoteUserControl` 傳給 `ShowDialogAsync`：

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

更多成員請見 [ToolWindows（英文）](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md)和 [Shell（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md)的參考文件。
