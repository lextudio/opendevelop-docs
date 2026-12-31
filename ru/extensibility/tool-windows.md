# Окна инструментов и диалоговые окна

Ваше расширение работает в другом процессе, поэтому не может создавать элементы управления в IDE. Вместо этого оно предоставляет две вещи: XAML и контекст данных. OpenDevelop отображает XAML и поддерживает привязки в актуальном состоянии между процессами.

Полный код этого руководства — в примере [WordCount](../../extensibility/samples/WordCount).

## Окно инструментов {#the-tool-window}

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

`Placement` — это место, где окно появляется впервые: `Left`, `Right`, `Bottom`, `Floating` или `Document` для вкладки рядом с открытыми файлами. С `AllowAutoCreation = false` оно остаётся закрытым, пока его не покажет пользователь или ваш код.

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

У XAML есть такие ограничения:

- В нём можно использовать только стандартные типы WPF, но не ваши собственные элементы управления или конвертеры.
- У него нет кода программной части и обработчиков событий. Используйте привязки и команды.
- Чтобы показать изображение, которое вы поставляете, привязывайтесь к его URI `file:///`, а не к обычному пути.

## Контекст данных {#the-data-context}

Унаследуйте класс от `NotifyPropertyChangedObject`. Задавайте свойства через `SetProperty`, а для кнопок используйте `AsyncCommand`:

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

Свойства могут быть текстом, числами, логическими значениями, другими такими объектами и их списками. Для изменяющегося списка используйте `ObservableList<T>`. Если ваш процесс завершается, IDE создаёт окно инструментов заново с новым контекстом данных, поэтому сохраняйте всё, что нельзя потерять.

## Показ окна {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Запросы и диалоговые окна {#prompts-and-dialogs}

Для вопроса XAML не нужен вовсе:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Для собственного содержимого передайте `RemoteUserControl` в `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Остальные члены описаны в справочниках по [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) и [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
