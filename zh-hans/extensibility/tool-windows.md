# 工具窗口和对话框

你的扩展运行在另一个进程里，因此无法在 IDE 中创建控件。它改为提供两样东西：XAML 和数据上下文。OpenDevelop 渲染 XAML，并跨进程保持绑定最新。

本指南的完整代码见 [WordCount](../../extensibility/samples/WordCount) 示例。

## 工具窗口 {#the-tool-window}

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

`Placement` 是窗口首次出现的位置：`Left`、`Right`、`Bottom`、`Floating`，或表示在已打开文件旁作为选项卡的 `Document`。设置 `AllowAutoCreation = false` 时，在用户或你的代码显示它之前它保持关闭。

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML 有以下限制：

- 只能使用标准的 WPF 类型，不能使用你自己的控件或转换器。
- 没有代码隐藏，也没有事件处理程序。请使用绑定和命令。
- 要显示你随扩展发布的图像，请绑定到它的 `file:///` URI，而不是普通路径。

## 数据上下文 {#the-data-context}

从 `NotifyPropertyChangedObject` 派生。通过 `SetProperty` 设置属性，按钮使用 `AsyncCommand`：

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

属性可以是文本、数字、布尔值、其他此类对象，以及它们的列表。需要变化的列表请使用 `ObservableList<T>`。如果你的进程结束，IDE 会用新的数据上下文重新创建工具窗口，所以任何不能丢失的内容都要自行保存。

## 显示工具窗口 {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## 提示框和对话框 {#prompts-and-dialogs}

提一个问题不需要任何 XAML：

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

要显示自己的内容，把一个 `RemoteUserControl` 传给 `ShowDialogAsync`：

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

更多成员见 [ToolWindows 参考（英文）](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md)和 [Shell 参考（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md)。
