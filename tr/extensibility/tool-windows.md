# Araç pencereleri ve iletişim kutuları

Eklentiniz başka bir işlemde çalışır, bu yüzden IDE'de denetim oluşturamaz. Bunun yerine iki şey sağlar: XAML ve veri bağlamı. OpenDevelop XAML'yi oluşturur ve bağlamaları işlemler arasında güncel tutar.

Bu kılavuzun kodunun tamamı [WordCount](../../extensibility/samples/WordCount) örneğindedir.

## Araç penceresi {#the-tool-window}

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

`Placement`, pencerenin ilk göründüğü yerdir: `Left`, `Right`, `Bottom`, `Floating` veya açık dosyaların yanında bir sekme için `Document`. `AllowAutoCreation = false` ile pencere, kullanıcı veya kodunuz gösterene kadar kapalı kalır.

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML'nin şu sınırları vardır:

- Yalnızca standart WPF türlerini kullanabilir; kendi denetimlerinizi veya dönüştürücülerinizi kullanamaz.
- Arka plan kodu ve olay işleyicileri yoktur. Bağlamaları ve komutları kullanın.
- Kendiniz sunduğunuz bir resmi göstermek için düz bir yola değil, onun `file:///` URI'sine bağlayın.

## Veri bağlamı {#the-data-context}

`NotifyPropertyChangedObject` sınıfından türetin. Özellikleri `SetProperty` ile ayarlayın ve düğmeler için `AsyncCommand` kullanın:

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

Özellikler metin, sayı, mantıksal değer, bu türden başka nesneler ve bunların listeleri olabilir. Değişen bir liste için `ObservableList<T>` kullanın. İşleminiz sona ererse IDE araç penceresini yeni bir veri bağlamıyla yeniden oluşturur; bu yüzden kaybolmaması gereken her şeyi saklayın.

## Gösterme {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## İstemler ve iletişim kutuları {#prompts-and-dialogs}

Bir soru sormak için hiç XAML gerekmez:

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Kendi içeriğiniz için `ShowDialogAsync` yöntemine bir `RemoteUserControl` geçirin:

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

Diğer üyeler [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) ve [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md) başvuru sayfalarındadır.
