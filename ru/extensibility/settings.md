# Параметры

Объявите параметр, и OpenDevelop будет хранить его значение и показывать его на странице вашего расширения в разделе **Инструменты > Параметры**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Аргументы — это id, имя, которое видят пользователи, и значение по умолчанию. Начинайте id с имени расширения и не меняйте его потом: сохранённое значение привязано к id.

## Виды параметров {#kinds-of-settings}

| Метод | Значение |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Число с необязательными минимумом и максимумом |
| `Setting.Enum` | Один из нескольких именованных пунктов |
| `Setting.FormattedString` | Текст в известном формате, например путь, дата или URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Список |

`Setting.FormattedString` с `SettingStringFormat.Secret()` скрывает текст на странице параметров. Значение хранится так же, как любой другой параметр, и **не шифруется**, поэтому не используйте его для паролей и токенов.

## Чтение и запись {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` возвращает значение по умолчанию, если пользователь не выбрал своё. Чтобы записать несколько параметров вместе, используйте `WriteAsync`. Чтобы получать уведомления об изменениях, используйте `SubscribeAsync` и освободите результат, когда закончите.

## Оформление страницы {#arrange-the-page}

Задайте `Description`, чтобы объяснить параметр, и `ParentCategory`, чтобы объединить параметры под заголовком. `EnabledWhen` и `VisibleWhen` делают один параметр зависимым от другого.

## Восстановление значений по умолчанию {#reset-to-defaults}

Страница, значения которой ваше расширение хранит само (`ExternalSettingsProvider`), может предлагать **Восстановить значения по умолчанию**. Присвойте `DefaultValue` каждому параметру, у которого есть значение по умолчанию:

```csharp
setting.DefaultValue = "Hello";
```

Кнопка подставляет значения по умолчанию на страницу, а сохраняются они, когда пользователь нажимает **ОК**. Параметр без значения по умолчанию остаётся как есть. Значение считывается один раз, при сборке расширения, поэтому оно не должно зависеть от компьютера.

`DefaultValue` входит в версию 1.3 API расширений. Расширению, собранному с ним, нужна OpenDevelop 6.0.1 или новее.

Остальные члены описаны в [справочнике](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
