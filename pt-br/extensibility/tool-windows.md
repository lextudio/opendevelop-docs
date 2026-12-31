# Janelas de ferramentas e caixas de diálogo

A sua extensão é executada em outro processo, portanto não pode criar controles no IDE. Em vez disso, ela fornece duas coisas: o XAML e um contexto de dados. O OpenDevelop renderiza o XAML e mantém as associações atualizadas entre os processos.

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

`Placement` é onde a janela aparece primeiro: `Left`, `Right`, `Bottom`, `Floating`, ou `Document` para uma guia ao lado dos arquivos abertos. Com `AllowAutoCreation = false`, ela permanece fechada até que o usuário ou o seu código a mostre.

## O XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

O XAML tem estes limites:

- Ele só pode usar os tipos padrão do WPF, não controles ou conversores próprios.
- Ele não tem code-behind nem manipuladores de eventos. Use associações e comandos.
- Para mostrar uma imagem que você distribui, faça a associação ao URI `file:///` dela, não a um caminho simples.

## O contexto de dados {#the-data-context}

Derive de `NotifyPropertyChangedObject`. Defina as propriedades por meio de `SetProperty` e use `AsyncCommand` para os botões:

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

As propriedades podem ser texto, números, booleanos, outros objetos desse tipo e listas deles. Use `ObservableList<T>` para uma lista que muda. Se o seu processo terminar, o IDE cria a janela de ferramentas novamente com um novo contexto de dados, portanto armazene tudo o que não pode ser perdido.

## Mostrar a janela {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Perguntas e caixas de diálogo {#prompts-and-dialogs}

Para uma pergunta, você não precisa de XAML nenhum:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Para o seu próprio conteúdo, passe um `RemoteUserControl` a `ShowDialogAsync`:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Há mais membros na referência de [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) e [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
