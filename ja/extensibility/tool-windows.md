# ツール ウィンドウとダイアログ

拡張機能は別のプロセスで動くため、IDE 内にコントロールを作れません。代わりに、XAML とデータ コンテキストの 2 つを提供します。OpenDevelop が XAML を描画し、プロセスをまたいでバインディングを最新に保ちます。

このガイドの完全なコードは [WordCount](../../extensibility/samples/WordCount) サンプルにあります。

## ツール ウィンドウ {#the-tool-window}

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

`Placement` は、ウィンドウが最初に表示される場所です。`Left`、`Right`、`Bottom`、`Floating`、または開いているファイルの横のタブになる `Document` です。`AllowAutoCreation = false` を指定すると、ユーザーかコードが表示するまで閉じたままになります。

## XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

XAML には次の制限があります。

- 使えるのは標準の WPF 型だけで、独自のコントロールやコンバーターは使えません。
- コード ビハインドもイベント ハンドラーもありません。バインディングとコマンドを使います。
- 同梱する画像を表示するには、通常のパスではなく `file:///` URI にバインドします。

## データ コンテキスト {#the-data-context}

`NotifyPropertyChangedObject` から派生します。プロパティは `SetProperty` で設定し、ボタンには `AsyncCommand` を使います。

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

プロパティには、テキスト、数値、ブール値、同様の他のオブジェクト、それらの一覧を使えます。変化する一覧には `ObservableList<T>` を使います。プロセスが終了すると、IDE は新しいデータ コンテキストでツール ウィンドウを作り直すため、失ってはいけないものは保存してください。

## 表示する {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## プロンプトとダイアログ {#prompts-and-dialogs}

質問をするだけなら、XAML は不要です。

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

独自の内容を表示するには、`ShowDialogAsync` に `RemoteUserControl` を渡します。

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

その他のメンバーは、[ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) と [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md) のリファレンスにあります。
