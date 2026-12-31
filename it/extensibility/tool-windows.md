# Finestre degli strumenti e finestre di dialogo

La tua estensione viene eseguita in un altro processo, quindi non può creare controlli nell'IDE. Fornisce invece due cose: lo XAML e un contesto dati. OpenDevelop esegue il rendering dello XAML e mantiene aggiornati i binding tra i processi.

Il codice completo di questa guida è nell'esempio [WordCount](../../extensibility/samples/WordCount).

## La finestra degli strumenti {#the-tool-window}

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

`Placement` è la posizione in cui la finestra compare la prima volta: `Left`, `Right`, `Bottom`, `Floating`, oppure `Document` per una scheda accanto ai file aperti. Con `AllowAutoCreation = false` resta chiusa finché non la mostrano l'utente o il tuo codice.

## Lo XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

Lo XAML ha questi limiti:

- Può usare solo i tipi WPF standard, non controlli o convertitori tuoi.
- Non ha code-behind né gestori di eventi. Usa binding e comandi.
- Per mostrare un'immagine che distribuisci, esegui il binding al suo URI `file:///`, non a un semplice percorso.

## Il contesto dati {#the-data-context}

Deriva da `NotifyPropertyChangedObject`. Imposta le proprietà tramite `SetProperty` e usa `AsyncCommand` per i pulsanti:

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

Le proprietà possono essere testo, numeri, booleani, altri oggetti di questo tipo ed elenchi di essi. Usa `ObservableList<T>` per un elenco che cambia. Se il tuo processo termina, l'IDE crea di nuovo la finestra degli strumenti con un nuovo contesto dati, quindi memorizza tutto ciò che non deve andare perso.

## Mostrarla {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Richieste all'utente e finestre di dialogo {#prompts-and-dialogs}

Per una domanda non serve alcun XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Per un contenuto tuo, passa un `RemoteUserControl` a `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Altri membri sono nel riferimento di [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) e [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
