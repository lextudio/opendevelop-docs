# 설정

설정을 선언하면 OpenDevelop이 값을 저장하고 **도구 > 옵션**의 확장 페이지에 표시합니다.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

인수는 id, 사용자에게 표시되는 이름, 기본값입니다. id는 확장 이름으로 시작하고 나중에 바꾸지 마세요. 저장된 값은 id에 속합니다.

## 설정의 종류 {#kinds-of-settings}

| 메서드 | 값 |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | 숫자. 최솟값과 최댓값은 선택 사항 |
| `Setting.Enum` | 이름 붙은 여러 항목 중 하나 |
| `Setting.FormattedString` | 경로, 날짜, URI처럼 알려진 형식의 텍스트 |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | 목록 |

`SettingStringFormat.Secret()`를 사용한 `Setting.FormattedString`은 옵션 페이지에서 텍스트를 가립니다. 값은 다른 설정과 똑같이 저장되며 **암호화되지 않으므로**, 암호나 토큰에는 사용하지 마세요.

## 읽고 쓰기 {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync`는 사용자가 값을 선택하지 않았으면 기본값을 반환합니다. 여러 설정을 함께 쓰려면 `WriteAsync`를 사용합니다. 변경 알림을 받으려면 `SubscribeAsync`를 사용하고 끝나면 결과를 dispose합니다.

## 페이지 구성 {#arrange-the-page}

설정을 설명하려면 `Description`을, 제목 아래에 설정을 묶으려면 `ParentCategory`를 설정합니다. `EnabledWhen`과 `VisibleWhen`은 한 설정이 다른 설정에 따라 달라지게 합니다.

## 기본값으로 재설정 {#reset-to-defaults}

확장이 값을 직접 관리하는 페이지(`ExternalSettingsProvider`)는 **기본값으로 재설정**을 제공할 수 있습니다. 기본값이 있는 설정마다 `DefaultValue`를 지정하세요.

```csharp
setting.DefaultValue = "Hello";
```

이 단추는 기본값을 페이지에 넣으며, 사용자가 **확인**을 선택하면 저장됩니다. 기본값이 없는 설정은 그대로 둡니다. 값은 확장을 빌드할 때 한 번만 읽으므로 컴퓨터에 따라 달라져서는 안 됩니다.

`DefaultValue`는 확장 API 버전 1.3에 속합니다. 이를 사용해 빌드한 확장에는 OpenDevelop 6.0.1 이상이 필요합니다.

더 많은 멤버는 [참조](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md)에 있습니다.
