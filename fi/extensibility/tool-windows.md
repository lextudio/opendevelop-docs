# Työkaluikkunat ja valintaikkunat

Laajennuksesi toimii toisessa prosessissa, joten se ei voi luoda ohjausobjekteja IDE:hen. Sen sijaan se toimittaa kaksi asiaa: XAML:n ja tietokontekstin. OpenDevelop piirtää XAML:n ja pitää sidonnat ajan tasalla prosessien välillä.

Tämän oppaan koko koodi on [WordCount](../../extensibility/samples/WordCount)-esimerkissä.

## Työkaluikkuna {#the-tool-window}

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

`Placement` määrää, mihin ikkuna ensin ilmestyy: `Left`, `Right`, `Bottom`, `Floating` tai `Document`, joka tarkoittaa välilehteä avointen tiedostojen vieressä. Arvolla `AllowAutoCreation = false` ikkuna pysyy suljettuna, kunnes käyttäjä tai koodisi näyttää sen.

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML:lla on nämä rajoitukset:

- Siinä voi käyttää vain WPF:n vakiotyyppejä, ei omia ohjausobjekteja tai muuntimia.
- Siinä ei ole taustakoodia eikä tapahtumankäsittelijöitä. Käytä sidontoja ja komentoja.
- Näytä mukana toimittamasi kuva sitomalla sen `file:///`-URI:hin, ei pelkkään polkuun.

## Tietokonteksti {#the-data-context}

Periytä luokasta `NotifyPropertyChangedObject`. Aseta ominaisuudet metodilla `SetProperty` ja käytä painikkeissa `AsyncCommand`-oliota:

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

Ominaisuudet voivat olla tekstiä, lukuja, totuusarvoja, muita tällaisia olioita ja niiden luetteloita. Käytä muuttuvaan luetteloon `ObservableList<T>`-luokkaa. Jos prosessisi päättyy, IDE luo työkaluikkunan uudelleen uudella tietokontekstilla, joten tallenna kaikki, mitä ei saa menettää.

## Näytä se {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Kehotteet ja valintaikkunat {#prompts-and-dialogs}

Kysymykseen et tarvitse lainkaan XAML:ää:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Jos haluat näyttää omaa sisältöäsi, anna `RemoteUserControl` metodille `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Lisää jäseniä on [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md)- ja [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md)-viitteissä.
