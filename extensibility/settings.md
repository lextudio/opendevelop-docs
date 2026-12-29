# Settings

Declare a setting, and OpenDevelop stores its value and shows it on your extension's page in **Tools > Options**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

The arguments are the id, the name that users see, and the default value. Start the id with the name of your extension, and
do not change it later: the stored value belongs to the id.

## Kinds of settings {#kinds-of-settings}

| Method | Value |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | A number, with an optional minimum and maximum |
| `Setting.Enum` | One of several named entries |
| `Setting.FormattedString` | Text in a known format, such as a path, a date or a URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | A list |

`Setting.FormattedString` with `SettingStringFormat.Secret()` masks the text on the
options page. The value is stored like any other setting and is **not encrypted**, so do not use it for passwords or tokens.

## Read and write {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` returns the default if the user has not chosen a value. To write several settings together, use
`WriteAsync`. To be told about changes, use `SubscribeAsync` and dispose the result when you are done.

## Arrange the page {#arrange-the-page}

Set `Description` to explain a setting, and `ParentCategory` to group settings under a heading. `EnabledWhen` and
`VisibleWhen` make a setting depend on another one.

More members are in the [reference](reference/OpenDevelop.Extensibility.Settings.md).
