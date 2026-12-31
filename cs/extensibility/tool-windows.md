# Okna nástrojů a dialogová okna

Vaše rozšíření běží v jiném procesu, takže nemůže vytvářet ovládací prvky v IDE. Místo toho dodává dvě věci: XAML a datový kontext. OpenDevelop vykreslí XAML a udržuje vazby aktuální napříč procesy.

Úplný kód k této příručce je v ukázce [WordCount](../../extensibility/samples/WordCount).

## Okno nástrojů {#the-tool-window}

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

`Placement` určuje, kde se okno poprvé zobrazí: `Left`, `Right`, `Bottom`, `Floating`, nebo `Document` pro kartu vedle otevřených souborů. S `AllowAutoCreation = false` zůstane zavřené, dokud ho nezobrazí uživatel nebo váš kód.

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML má tato omezení:

- Může používat jen standardní typy WPF, ne vaše vlastní ovládací prvky nebo převaděče.
- Nemá kód na pozadí ani obslužné rutiny událostí. Používejte vazby a příkazy.
- Chcete-li zobrazit obrázek, který dodáváte, vytvořte vazbu na jeho URI `file:///`, ne na prostou cestu.

## Datový kontext {#the-data-context}

Odvoďte třídu od `NotifyPropertyChangedObject`. Vlastnosti nastavujte pomocí `SetProperty` a pro tlačítka používejte `AsyncCommand`:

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

Vlastnosti mohou být text, čísla, logické hodnoty, další takové objekty a jejich seznamy. Pro seznam, který se mění, použijte `ObservableList<T>`. Když váš proces skončí, IDE vytvoří okno nástrojů znovu s novým datovým kontextem, takže vše, co se nesmí ztratit, ukládejte.

## Zobrazení {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Výzvy a dialogová okna {#prompts-and-dialogs}

Na otázku nepotřebujete žádný XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Pro vlastní obsah předejte `RemoteUserControl` do `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Další členy jsou v referenční dokumentaci pro [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) a [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
