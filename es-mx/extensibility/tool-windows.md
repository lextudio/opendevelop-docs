# Ventanas de herramientas y cuadros de diálogo

Su extensión se ejecuta en otro proceso, por lo que no puede crear controles en el IDE. En su lugar, proporciona dos cosas: el XAML y un contexto de datos. OpenDevelop representa el XAML y mantiene actualizados los enlaces entre los procesos.

El código completo de esta guía está en el ejemplo [WordCount](../../extensibility/samples/WordCount).

## La ventana de herramientas {#the-tool-window}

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

`Placement` es donde aparece la ventana por primera vez: `Left`, `Right`, `Bottom`, `Floating` o `Document` para una pestaña junto a los archivos abiertos. Con `AllowAutoCreation = false` permanece cerrada hasta que el usuario o su código la muestren.

## El XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

El XAML tiene estos límites:

- Solo puede usar los tipos estándar de WPF, no controles ni convertidores propios.
- No tiene código subyacente ni controladores de eventos. Use enlaces y comandos.
- Para mostrar una imagen que usted distribuye, haga referencia a su URI `file:///`, no a una ruta simple.

## El contexto de datos {#the-data-context}

Derive de `NotifyPropertyChangedObject`. Establezca las propiedades mediante `SetProperty` y use `AsyncCommand` para los botones:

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

Las propiedades pueden ser texto, números, booleanos, otros objetos de este tipo y listas de ellos. Use `ObservableList<T>` para una lista que cambia. Si su proceso termina, el IDE vuelve a crear la ventana de herramientas con un nuevo contexto de datos, así que almacene todo lo que no se deba perder.

## Mostrarla {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Preguntas y cuadros de diálogo {#prompts-and-dialogs}

Para una pregunta no necesita nada de XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Para su propio contenido, pase un `RemoteUserControl` a `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Hay más miembros en la referencia de [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) y [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
