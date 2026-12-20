# 設定

宣告一個設定，OpenDevelop 就會儲存它的值，並顯示在**工具 > 選項**中你的擴充功能頁面上。

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

引數依序是 id、使用者看到的名稱和預設值。id 請以擴充功能名稱開頭，之後不要更改：儲存的值屬於這個 id。

## 設定的種類 {#kinds-of-settings}

| 方法 | 值 |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`、`Setting.Decimal` | 數字，可指定最小值和最大值 |
| `Setting.Enum` | 數個具名項目之一 |
| `Setting.FormattedString` | 已知格式的文字，例如路徑、日期或 URI |
| `Setting.StringArray`、`Setting.EnumArray`、`Setting.ObjectArray` | 清單 |

`Setting.FormattedString` 搭配 `SettingStringFormat.Secret()` 會在選項頁面上遮蔽文字。這個值的儲存方式與其他設定相同，**沒有加密**，所以不要用它存放密碼或權杖。

## 讀取和寫入 {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

如果使用者還沒有選擇值，`ReadEffectiveValueAsync` 回傳預設值。要一次寫入多個設定，請用 `WriteAsync`。要在變更時收到通知，請用 `SubscribeAsync`，用完後處置其結果。

## 編排頁面 {#arrange-the-page}

設定 `Description` 來解釋某個設定，設定 `ParentCategory` 把設定歸到某個標題下。`EnabledWhen` 和 `VisibleWhen` 讓一個設定依賴另一個設定。

更多成員請見[參考文件（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md)。
