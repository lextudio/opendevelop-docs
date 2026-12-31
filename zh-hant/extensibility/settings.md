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

## 重設為預設值 {#reset-to-defaults}

如果頁面上的值由你的擴充功能自己儲存（`ExternalSettingsProvider`），頁面可以提供**重設為預設值**。給每個有預設值的設定指定 `DefaultValue`：

```csharp
setting.DefaultValue = "Hello";
```

這個按鈕把預設值填到頁面上，使用者選擇**確定**時才儲存。沒有預設值的設定保持原樣。預設值只在建置擴充功能時讀取一次，所以不能取決於特定的電腦。

`DefaultValue` 屬於擴充功能 API 的 1.3 版。用它建置的擴充功能需要 OpenDevelop 6.0.1 或更新版本。

更多成員請見[參考文件（英文）](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md)。
