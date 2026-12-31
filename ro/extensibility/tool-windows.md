# Ferestre de instrumente și casete de dialog

Extensia rulează într-un alt proces, așa că nu poate crea controale în IDE. În schimb, furnizează două lucruri: XAML-ul și un context de date. OpenDevelop redă XAML-ul și păstrează legăturile actualizate între procese.

Codul complet pentru acest ghid se află în exemplul [WordCount](../../extensibility/samples/WordCount).

## Fereastra de instrumente {#the-tool-window}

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

`Placement` este locul unde apare prima dată fereastra: `Left`, `Right`, `Bottom`, `Floating` sau `Document` pentru o filă lângă fișierele deschise. Cu `AllowAutoCreation = false` rămâne închisă până când o arată utilizatorul sau codul dumneavoastră.

## XAML-ul {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML-ul are aceste limite:

- Poate folosi numai tipurile standard WPF, nu controale sau convertoare proprii.
- Nu are code-behind și nici gestionare de evenimente. Folosiți legături și comenzi.
- Pentru a afișa o imagine pe care o distribuiți, legați la URI-ul ei `file:///`, nu la o cale simplă.

## Contextul de date {#the-data-context}

Derivați din `NotifyPropertyChangedObject`. Setați proprietățile prin `SetProperty` și folosiți `AsyncCommand` pentru butoane:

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

Proprietățile pot fi text, numere, valori booleene, alte astfel de obiecte și liste ale acestora. Folosiți `ObservableList<T>` pentru o listă care se schimbă. Dacă procesul extensiei se încheie, IDE-ul creează din nou fereastra de instrumente, cu un context de date nou, așa că stocați tot ce nu trebuie pierdut.

## Afișați-o {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Solicitări și casete de dialog {#prompts-and-dialogs}

Pentru o întrebare nu aveți nevoie de XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Pentru conținut propriu, transmiteți un `RemoteUserControl` către `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Mai mulți membri se găsesc în referința pentru [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) și [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
