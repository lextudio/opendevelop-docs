# Ustawienia

Zadeklaruj ustawienie, a OpenDevelop będzie przechowywać jego wartość i pokazywać je na stronie Twojego rozszerzenia w obszarze **Narzędzia > Opcje**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Argumenty to identyfikator, nazwa widoczna dla użytkowników i wartość domyślna. Rozpocznij identyfikator od nazwy swojego rozszerzenia i później go nie zmieniaj: przechowywana wartość należy do identyfikatora.

## Rodzaje ustawień {#kinds-of-settings}

| Metoda | Wartość |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Liczba z opcjonalnym minimum i maksimum |
| `Setting.Enum` | Jeden z kilku nazwanych wpisów |
| `Setting.FormattedString` | Tekst w znanym formacie, na przykład ścieżka, data lub identyfikator URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Lista |

`Setting.FormattedString` z `SettingStringFormat.Secret()` maskuje tekst na stronie opcji. Wartość jest przechowywana jak każde inne ustawienie i **nie jest szyfrowana**, więc nie używaj jej do haseł ani tokenów.

## Odczyt i zapis {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` zwraca wartość domyślną, jeśli użytkownik nie wybrał wartości. Aby zapisać kilka ustawień razem, użyj `WriteAsync`. Aby otrzymywać powiadomienia o zmianach, użyj `SubscribeAsync` i zwolnij wynik, gdy skończysz.

## Układ strony {#arrange-the-page}

Ustaw `Description`, aby objaśnić ustawienie, oraz `ParentCategory`, aby pogrupować ustawienia pod nagłówkiem. `EnabledWhen` i `VisibleWhen` uzależniają ustawienie od innego.

## Przywróć wartości domyślne {#reset-to-defaults}

Strona, której wartości rozszerzenie przechowuje samo (`ExternalSettingsProvider`), może oferować polecenie **Przywróć wartości domyślne**. Przypisz `DefaultValue` do każdego ustawienia, które ma wartość domyślną:

```csharp
setting.DefaultValue = "Hello";
```

Przycisk wstawia wartości domyślne na stronę, a zapisywane są one, gdy użytkownik wybierze **OK**. Ustawienie bez wartości domyślnej pozostaje bez zmian. Wartość jest odczytywana raz, podczas budowania rozszerzenia, więc nie może zależeć od komputera.

`DefaultValue` należy do wersji 1.3 interfejsu API rozszerzeń. Rozszerzenie zbudowane z nią wymaga OpenDevelop 6.0.1 lub nowszego.

Więcej składowych opisuje [dokumentacja](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
