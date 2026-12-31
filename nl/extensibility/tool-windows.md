# Hulpvensters en dialoogvensters

Uw extensie draait in een ander proces en kan dus geen besturingselementen in de IDE maken. In plaats daarvan levert ze twee dingen: de XAML en een gegevenscontext. OpenDevelop geeft de XAML weer en houdt de bindingen over de processen heen actueel.

De volledige code voor deze handleiding staat in het voorbeeld [WordCount](../../extensibility/samples/WordCount).

## Het hulpvenster {#the-tool-window}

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

`Placement` bepaalt waar het venster voor het eerst verschijnt: `Left`, `Right`, `Bottom`, `Floating`, of `Document` voor een tabblad naast de geopende bestanden. Met `AllowAutoCreation = false` blijft het gesloten totdat de gebruiker of uw code het toont.

## De XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

De XAML heeft deze beperkingen:

- Ze kan alleen de standaardtypen van WPF gebruiken, geen eigen besturingselementen of converters.
- Ze heeft geen code-behind en geen gebeurtenis-handlers. Gebruik bindingen en opdrachten.
- Om een meegeleverde afbeelding te tonen, bindt u aan de `file:///`-URI ervan, niet aan een gewoon pad.

## De gegevenscontext {#the-data-context}

Leid af van `NotifyPropertyChangedObject`. Stel eigenschappen in via `SetProperty` en gebruik `AsyncCommand` voor knoppen:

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

Eigenschappen kunnen tekst, getallen, booleans, andere objecten van dit soort en lijsten ervan zijn. Gebruik `ObservableList<T>` voor een lijst die verandert. Als uw proces eindigt, maakt de IDE het hulpvenster opnieuw met een nieuwe gegevenscontext, dus sla alles op wat niet verloren mag gaan.

## Tonen {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Prompts en dialoogvensters {#prompts-and-dialogs}

Voor een vraag hebt u helemaal geen XAML nodig:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Geef voor uw eigen inhoud een `RemoteUserControl` door aan `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Meer leden vindt u in de naslag voor [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) en [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
