# Nastavení

Deklarujte nastavení a OpenDevelop uloží jeho hodnotu a zobrazí ho na stránce vašeho rozšíření v části **Nástroje > Možnosti**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Argumenty jsou id, název, který vidí uživatelé, a výchozí hodnota. Id začněte názvem svého rozšíření a později ho neměňte: uložená hodnota patří k tomuto id.

## Druhy nastavení {#kinds-of-settings}

| Metoda | Hodnota |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Číslo s volitelným minimem a maximem |
| `Setting.Enum` | Jedna z několika pojmenovaných položek |
| `Setting.FormattedString` | Text ve známém formátu, například cesta, datum nebo URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Seznam |

`Setting.FormattedString` s `SettingStringFormat.Secret()` maskuje text na stránce možností. Hodnota se ukládá jako každé jiné nastavení a **není šifrovaná**, proto ho nepoužívejte pro hesla ani tokeny.

## Čtení a zápis {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` vrátí výchozí hodnotu, pokud uživatel žádnou nezvolil. Chcete-li zapsat několik nastavení najednou, použijte `WriteAsync`. O změnách se necháte informovat pomocí `SubscribeAsync`; po skončení výsledek uvolněte (dispose).

## Uspořádání stránky {#arrange-the-page}

Nastavte `Description`, chcete-li nastavení vysvětlit, a `ParentCategory`, chcete-li nastavení seskupit pod nadpis. `EnabledWhen` a `VisibleWhen` způsobí, že jedno nastavení závisí na jiném.

## Obnovení výchozích hodnot {#reset-to-defaults}

Stránka, jejíž hodnoty si vaše rozšíření uchovává samo (`ExternalSettingsProvider`), může nabídnout **Obnovit výchozí hodnoty**. Každému nastavení, které má výchozí hodnotu, přiřaďte `DefaultValue`:

```csharp
setting.DefaultValue = "Hello";
```

Tlačítko vloží do stránky výchozí hodnoty a ty se uloží, když uživatel zvolí **OK**. Nastavení bez výchozí hodnoty zůstane beze změny. Hodnota se čte jednou, při sestavení rozšíření, takže nesmí záviset na počítači.

`DefaultValue` je součástí verze 1.3 rozhraní API pro rozšíření. Rozšíření sestavené s ní potřebuje OpenDevelop 6.0.1 nebo novější.

Další členy jsou v [referenční dokumentaci](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
