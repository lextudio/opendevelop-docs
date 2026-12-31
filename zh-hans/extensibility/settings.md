# 设置

声明一个设置，OpenDevelop 就会存储它的值，并显示在**工具 > 选项**中你的扩展的页面上。

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

三个参数分别是 id、用户看到的名称和默认值。id 请以扩展名开头，以后不要更改：存储的值归属于这个 id。

## 设置的类型 {#kinds-of-settings}

| 方法 | 值 |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`、`Setting.Decimal` | 数字，可指定最小值和最大值 |
| `Setting.Enum` | 若干命名条目之一 |
| `Setting.FormattedString` | 具有已知格式的文本，例如路径、日期或 URI |
| `Setting.StringArray`、`Setting.EnumArray`、`Setting.ObjectArray` | 列表 |

带 `SettingStringFormat.Secret()` 的 `Setting.FormattedString` 会在选项页上遮盖文本。该值与其他设置一样存储，**并未加密**，所以不要用它保存密码或令牌。

## 读取和写入 {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

如果用户没有选择过值，`ReadEffectiveValueAsync` 返回默认值。要同时写入多个设置，请使用 `WriteAsync`。要接收变更通知，请使用 `SubscribeAsync`，用完后释放其返回结果。

## 安排页面 {#arrange-the-page}

设置 `Description` 来解释某个设置，设置 `ParentCategory` 把设置归到某个标题下。`EnabledWhen` 和 `VisibleWhen` 让一个设置依赖另一个设置。

## 重置为默认值 {#reset-to-defaults}

如果页面上的值由你的扩展自己保存（`ExternalSettingsProvider`），页面可以提供**重置为默认值**。给每个有默认值的设置指定 `DefaultValue`：

```csharp
setting.DefaultValue = "Hello";
```

这个按钮把默认值填到页面上，用户选择**确定**时才保存。没有默认值的设置保持原样。默认值只在生成扩展时读取一次，所以不能依赖于具体的计算机。

`DefaultValue` 属于扩展 API 的 1.3 版。用它生成的扩展需要 OpenDevelop 6.0.1 或更高版本。

更多成员见[参考（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md)。
