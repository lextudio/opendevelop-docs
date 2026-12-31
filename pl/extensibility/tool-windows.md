# Okna narzędzi i okna dialogowe

Twoje rozszerzenie działa w innym procesie, więc nie może tworzyć kontrolek w środowisku IDE. Zamiast tego dostarcza dwie rzeczy: XAML i kontekst danych. OpenDevelop renderuje XAML i utrzymuje powiązania aktualne ponad granicą procesów.

Pełny kod do tego przewodnika znajduje się w przykładzie [WordCount](../../extensibility/samples/WordCount).

## Okno narzędzi {#the-tool-window}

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

`Placement` określa, gdzie okno pojawia się po raz pierwszy: `Left`, `Right`, `Bottom`, `Floating` albo `Document` jako karta obok otwartych plików. Z `AllowAutoCreation = false` pozostaje zamknięte, dopóki nie pokaże go użytkownik lub Twój kod.

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML ma następujące ograniczenia:

- Może używać tylko standardowych typów WPF, a nie własnych kontrolek ani konwerterów.
- Nie ma kodu związanego (code-behind) ani procedur obsługi zdarzeń. Używaj powiązań i poleceń.
- Aby pokazać obraz, który dostarczasz, powiąż z jego identyfikatorem URI `file:///`, a nie ze zwykłą ścieżką.

## Kontekst danych {#the-data-context}

Utwórz klasę pochodną od `NotifyPropertyChangedObject`. Ustawiaj właściwości przez `SetProperty`, a dla przycisków używaj `AsyncCommand`:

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

Właściwości mogą być tekstem, liczbami, wartościami logicznymi, innymi takimi obiektami i ich listami. Dla listy, która się zmienia, użyj `ObservableList<T>`. Jeśli Twój proces się zakończy, środowisko IDE utworzy okno narzędzi ponownie z nowym kontekstem danych, więc zapisuj wszystko, czego nie wolno utracić.

## Pokazywanie okna {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Monity i okna dialogowe {#prompts-and-dialogs}

Do zadania pytania nie potrzebujesz żadnego XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Dla własnej zawartości przekaż `RemoteUserControl` do `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Więcej składowych opisuje dokumentacja [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) i [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
