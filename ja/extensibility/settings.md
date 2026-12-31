# 設定

設定を宣言すると、OpenDevelop がその値を保存し、**[ツール] > [オプション]** の拡張機能のページに表示します。

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

引数は、ID、ユーザーに表示される名前、既定値です。ID は拡張機能の名前で始め、後で変更しないでください。保存された値は ID に結び付きます。

## 設定の種類 {#kinds-of-settings}

| メソッド | 値 |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`、`Setting.Decimal` | 数値。最小値と最大値を指定することもできます |
| `Setting.Enum` | 名前の付いた複数の項目から 1 つ |
| `Setting.FormattedString` | パス、日付、URI など、決まった形式のテキスト |
| `Setting.StringArray`、`Setting.EnumArray`、`Setting.ObjectArray` | 一覧 |

`SettingStringFormat.Secret()` を指定した `Setting.FormattedString` は、オプション ページでテキストを伏せ字にします。値は他の設定と同じように保存され、**暗号化されません**。そのため、パスワードやトークンには使わないでください。

## 読み書きする {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` は、ユーザーが値を選んでいない場合は既定値を返します。複数の設定をまとめて書き込むには `WriteAsync` を使います。変更の通知を受けるには `SubscribeAsync` を使い、終わったら戻り値を破棄してください。

## ページを整える {#arrange-the-page}

設定の説明には `Description` を、見出しの下にまとめるには `ParentCategory` を設定します。`EnabledWhen` と `VisibleWhen` で、ある設定を別の設定に依存させられます。

## 既定値に戻す {#reset-to-defaults}

拡張機能が値を自分で保持するページ (`ExternalSettingsProvider`) では、**[既定値に戻す]** を提供できます。既定値を持つ各設定に `DefaultValue` を代入します。

```csharp
setting.DefaultValue = "Hello";
```

このボタンは既定値をページに入力し、ユーザーが **[OK]** を選んだときに保存されます。既定値のない設定はそのままです。値は拡張機能のビルド時に一度だけ読み取られるため、コンピューターに依存してはいけません。

`DefaultValue` は拡張 API のバージョン 1.3 の一部です。これを使ってビルドした拡張機能には、OpenDevelop 6.0.1 以降が必要です。

その他のメンバーは[リファレンス](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md)にあります。
