# Toolfenster und Dialoge

Ihre Erweiterung läuft in einem anderen Prozess und kann daher keine Steuerelemente in der IDE erzeugen. Stattdessen liefert sie zwei Dinge: das XAML und einen Datenkontext. OpenDevelop rendert das XAML und hält die Bindungen prozessübergreifend aktuell.

Der vollständige Code zu dieser Anleitung steht im Beispiel [WordCount](../../extensibility/samples/WordCount).

## Das Toolfenster {#the-tool-window}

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

`Placement` bestimmt, wo das Fenster zuerst erscheint: `Left`, `Right`, `Bottom`, `Floating` oder `Document` für eine Registerkarte neben den geöffneten Dateien. Mit `AllowAutoCreation = false` bleibt es geschlossen, bis der Benutzer oder Ihr Code es anzeigt.

## Das XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

Für das XAML gelten diese Grenzen:

- Es kann nur die Standardtypen von WPF verwenden, keine eigenen Steuerelemente oder Konverter.
- Es hat weder Code-Behind noch Ereignishandler. Verwenden Sie Bindungen und Befehle.
- Um ein mitgeliefertes Bild anzuzeigen, binden Sie an seine `file:///`-URI, nicht an einen einfachen Pfad.

## Der Datenkontext {#the-data-context}

Leiten Sie von `NotifyPropertyChangedObject` ab. Setzen Sie Eigenschaften über `SetProperty` und verwenden Sie `AsyncCommand` für Schaltflächen:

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

Eigenschaften können Text, Zahlen, boolesche Werte, andere solche Objekte und Listen davon sein. Verwenden Sie `ObservableList<T>` für eine Liste, die sich ändert. Wenn Ihr Prozess endet, erzeugt die IDE das Toolfenster mit einem neuen Datenkontext erneut, speichern Sie also alles, was nicht verloren gehen darf.

## Anzeigen {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Eingabeaufforderungen und Dialoge {#prompts-and-dialogs}

Für eine Frage brauchen Sie kein XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Für eigene Inhalte übergeben Sie ein `RemoteUserControl` an `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Weitere Member stehen in der Referenz zu [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) und [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
