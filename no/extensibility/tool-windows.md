# Verktøyvinduer og dialogbokser

Utvidelsen din kjører i en annen prosess, så den kan ikke opprette kontroller i IDE-en. I stedet leverer den to ting: XAML-en og en datakontekst. OpenDevelop gjengir XAML-en og holder bindingene oppdatert på tvers av prosessene.

Den fullstendige koden til denne veiledningen finnes i eksemplet [WordCount](../../extensibility/samples/WordCount).

## Verktøyvinduet {#the-tool-window}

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

`Placement` er der vinduet vises første gang: `Left`, `Right`, `Bottom`, `Floating` eller `Document` for en fane ved siden av de åpne filene. Med `AllowAutoCreation = false` forblir det lukket til brukeren eller koden din viser det.

## XAML-en {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML-en har disse begrensningene:

- Den kan bare bruke standardtypene i WPF, ikke dine egne kontrollere eller konverterere.
- Den har ingen kode bak og ingen hendelsesbehandlere. Bruk bindinger og kommandoer.
- Hvis du vil vise et bilde som du leverer med, binder du til `file:///`-URI-en til bildet, ikke til en vanlig bane.

## Datakonteksten {#the-data-context}

Arv fra `NotifyPropertyChangedObject`. Sett egenskaper gjennom `SetProperty`, og bruk `AsyncCommand` til knapper:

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

Egenskaper kan være tekst, tall, boolske verdier, andre slike objekter og lister av disse. Bruk `ObservableList<T>` for en liste som endres. Hvis prosessen din avsluttes, oppretter IDE-en verktøyvinduet på nytt med en ny datakontekst, så lagre alt som ikke må gå tapt.

## Vise det {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Ledetekster og dialogbokser {#prompts-and-dialogs}

For et spørsmål trenger du ingen XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

For ditt eget innhold sender du en `RemoteUserControl` til `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Flere medlemmer finnes i referansen for [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) og [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
