# Eszközablakok és párbeszédpanelek

A bővítmény másik folyamatban fut, ezért nem hozhat létre vezérlőket az IDE-ben. Ehelyett két dolgot ad át: az XAML-t és egy adatkörnyezetet. Az OpenDevelop megjeleníti az XAML-t, és a kötéseket a folyamatok között naprakészen tartja.

Az útmutató teljes kódja a [WordCount](../../extensibility/samples/WordCount) mintában található.

## Az eszközablak {#the-tool-window}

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

A `Placement` határozza meg, hol jelenik meg először az ablak: `Left`, `Right`, `Bottom`, `Floating`, vagy `Document` a megnyitott fájlok melletti fülként. `AllowAutoCreation = false` esetén zárva marad, amíg a felhasználó vagy a kódja meg nem jeleníti.

## Az XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

Az XAML-re a következő korlátok vonatkoznak:

- Csak a szabványos WPF-típusokat használhatja, saját vezérlőket vagy konvertereket nem.
- Nincs mögöttes kódja és eseménykezelője. Kötéseket és parancsokat használjon.
- Ha a saját szállított képét szeretné megjeleníteni, a `file:///` URI-jához kössön, ne egyszerű elérési úthoz.

## Az adatkörnyezet {#the-data-context}

Származtasson a `NotifyPropertyChangedObject` osztályból. A tulajdonságokat a `SetProperty` segítségével állítsa be, a gombokhoz pedig használjon `AsyncCommand` objektumot:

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

A tulajdonságok lehetnek szövegek, számok, logikai értékek, más ilyen objektumok és ezek listái. Változó listához használjon `ObservableList<T>` objektumot. Ha a folyamata véget ér, az IDE új adatkörnyezettel hozza létre újra az eszközablakot, ezért tárolja el, amit nem szabad elveszíteni.

## Megjelenítés {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Kérdések és párbeszédpanelek {#prompts-and-dialogs}

Egy kérdéshez nincs szükség XAML-re:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Saját tartalomhoz adjon át egy `RemoteUserControl` objektumot a `ShowDialogAsync` metódusnak:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

További tagok az [Eszközablakok](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) és a [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md) referenciájában találhatók.
