# Janelas de ferramentas e caixas de diálogo

A sua extensão é executada noutro processo, por isso não pode criar controlos no IDE. Em vez disso, fornece duas coisas: o XAML e um contexto de dados. O OpenDevelop apresenta o XAML e mantém os bindings atualizados entre os processos.

O código completo deste guia está no exemplo [WordCount](../../extensibility/samples/WordCount).

## A janela de ferramentas {#the-tool-window}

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

`Placement` é o sítio onde a janela aparece pela primeira vez: `Left`, `Right`, `Bottom`, `Floating`, ou `Document` para um separador junto aos ficheiros abertos. Com `AllowAutoCreation = false`, fica fechada até o utilizador ou o seu código a mostrar.

## O XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

O XAML tem estas limitações:

- Só pode utilizar os tipos WPF padrão, não controlos nem conversores seus.
- Não tem code-behind nem processadores de eventos. Utilize bindings e comandos.
- Para mostrar uma imagem que distribui, faça o binding ao respetivo URI `file:///`, não a um caminho simples.

## O contexto de dados {#the-data-context}

Derive de `NotifyPropertyChangedObject`. Defina as propriedades através de `SetProperty` e utilize `AsyncCommand` para os botões:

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

As propriedades podem ser texto, números, booleanos, outros objetos deste tipo e listas deles. Utilize `ObservableList<T>` para uma lista que muda. Se o seu processo terminar, o IDE cria novamente a janela de ferramentas com um novo contexto de dados, por isso armazene tudo o que não se pode perder.

## Mostrá-la {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Perguntas e caixas de diálogo {#prompts-and-dialogs}

Para uma pergunta, não precisa de XAML:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Para conteúdo próprio, passe um `RemoteUserControl` a `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Há mais membros na referência de [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) e [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
