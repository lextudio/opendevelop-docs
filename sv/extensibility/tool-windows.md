# Verktygsfönster och dialogrutor

Ditt tillägg körs i en annan process, så det kan inte skapa kontroller i utvecklingsmiljön. I stället tillhandahåller det två saker: XAML-koden och en datakontext. OpenDevelop återger XAML-koden och håller bindningarna uppdaterade mellan processerna.

Den fullständiga koden för den här guiden finns i exemplet [WordCount](../../extensibility/samples/WordCount).

## Verktygsfönstret {#the-tool-window}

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

`Placement` är var fönstret visas först: `Left`, `Right`, `Bottom`, `Floating` eller `Document` för en flik bredvid de öppna filerna. Med `AllowAutoCreation = false` förblir det stängt tills användaren eller din kod visar det.

## XAML-koden {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML-koden har dessa begränsningar:

- Den kan bara använda standardtyperna i WPF, inte egna kontroller eller konverterare.
- Den har ingen bakomliggande kod och inga händelsehanterare. Använd bindningar och kommandon.
- För att visa en bild som du levererar binder du till dess `file:///`-URI, inte till en vanlig sökväg.

## Datakontexten {#the-data-context}

Ärv från `NotifyPropertyChangedObject`. Ange egenskaper genom `SetProperty` och använd `AsyncCommand` för knappar:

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

Egenskaper kan vara text, tal, booleska värden, andra sådana objekt och listor av dem. Använd `ObservableList<T>` för en lista som ändras. Om din process avslutas skapar utvecklingsmiljön verktygsfönstret igen med en ny datakontext, så lagra allt som inte får gå förlorat.

## Visa det {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Frågor och dialogrutor {#prompts-and-dialogs}

För en fråga behöver du ingen XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

För eget innehåll skickar du en `RemoteUserControl` till `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Fler medlemmar finns i referensen för [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) och [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
