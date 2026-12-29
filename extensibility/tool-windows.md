# Tool windows and dialogs

Your extension runs in another process, so it cannot create controls in the IDE. Instead it supplies two things: the XAML and
a data context. OpenDevelop renders the XAML and keeps the bindings up to date across the processes.

The complete code for this guide is in the [WordCount](samples/WordCount) sample.

## The tool window {#the-tool-window}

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

`Placement` is where the window first appears: `Left`, `Right`, `Bottom`, `Floating`, or `Document` for a tab beside the open
files. With `AllowAutoCreation = false` it stays closed until the user or your code shows it.

## The XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

The XAML has these limits:

- It can use only the standard WPF types, not controls or converters of your own.
- It has no code-behind and no event handlers. Use bindings and commands.
- To show an image that you ship, bind to its `file:///` URI, not to a plain path.

## The data context {#the-data-context}

Derive from `NotifyPropertyChangedObject`. Set properties through `SetProperty`, and use `AsyncCommand` for buttons:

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

Properties can be text, numbers, booleans, other such objects, and lists of them. Use `ObservableList<T>` for a list that
changes. If your process ends, the IDE creates the tool window again with a new data context, so store anything that must
not be lost.

## Show it {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Prompts and dialogs {#prompts-and-dialogs}

For a question, you do not need any XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

For your own content, pass a `RemoteUserControl` to `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

More members are in the reference for [ToolWindows](reference/OpenDevelop.Extensibility.ToolWindows.md) and
[Shell](reference/OpenDevelop.Extensibility.Shell.md).
