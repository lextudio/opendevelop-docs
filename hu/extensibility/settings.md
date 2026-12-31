# Beállítások

Deklaráljon egy beállítást, és az OpenDevelop tárolja az értékét, és megjeleníti a bővítmény lapján az **Eszközök > Beállítások** alatt.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Az argumentumok az azonosító, a felhasználók által látott név és az alapértelmezett érték. Az azonosítót kezdje a bővítmény nevével, és később ne módosítsa: a tárolt érték az azonosítóhoz tartozik.

## A beállítások fajtái {#kinds-of-settings}

| Metódus | Érték |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Szám, választható alsó és felső korláttal |
| `Setting.Enum` | Több elnevezett bejegyzés egyike |
| `Setting.FormattedString` | Ismert formátumú szöveg, például elérési út, dátum vagy URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Lista |

A `Setting.FormattedString` a `SettingStringFormat.Secret()` beállítással elfedi a szöveget a beállítási lapon. Az értéket a többi beállításhoz hasonlóan tárolja, és **nincs titkosítva**, ezért ne használja jelszavakhoz vagy tokenekhez.

## Olvasás és írás {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

A `ReadEffectiveValueAsync` az alapértelmezett értéket adja vissza, ha a felhasználó nem választott értéket. Több beállítás együttes írásához használja a `WriteAsync` metódust. Ha értesülni szeretne a változásokról, használja a `SubscribeAsync` metódust, és ha végzett, szabadítsa fel az eredményt.

## A lap elrendezése {#arrange-the-page}

A `Description` tulajdonsággal magyarázhat el egy beállítást, a `ParentCategory` tulajdonsággal pedig címsor alá csoportosíthatja a beállításokat. Az `EnabledWhen` és a `VisibleWhen` egy beállítást egy másiktól tesz függővé.

## Alapértelmezett értékek visszaállítása {#reset-to-defaults}

Az a lap, amelynek értékeit maga a bővítmény tárolja (egy `ExternalSettingsProvider`), felkínálhatja az **Alapértelmezett értékek visszaállítása** lehetőséget. Rendeljen `DefaultValue` értéket minden olyan beállításhoz, amelynek van alapértelmezése:

```csharp
setting.DefaultValue = "Hello";
```

A gomb beírja az alapértelmezéseket a lapra, és akkor tárolódnak, amikor a felhasználó az **OK** gombot választja. Az alapértelmezés nélküli beállítás változatlan marad. Az érték egyszer, a bővítmény összeállításakor olvasódik be, ezért nem függhet a számítógéptől.

A `DefaultValue` a bővítmény-API 1.3-as verziójának része. Az ezzel összeállított bővítményhez OpenDevelop 6.0.1 vagy újabb szükséges.

További tagok a [referenciában](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md) találhatók.
