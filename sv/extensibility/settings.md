# Inställningar

Deklarera en inställning, så lagrar OpenDevelop dess värde och visar den på ditt tilläggs sida under **Verktyg > Inställningar**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Argumenten är id:t, namnet som användarna ser och standardvärdet. Börja id:t med namnet på ditt tillägg och ändra det inte senare: det lagrade värdet hör till id:t.

## Slags inställningar {#kinds-of-settings}

| Metod | Värde |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Ett tal, med valfritt minimum och maximum |
| `Setting.Enum` | En av flera namngivna poster |
| `Setting.FormattedString` | Text i ett känt format, till exempel en sökväg, ett datum eller en URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | En lista |

`Setting.FormattedString` med `SettingStringFormat.Secret()` maskerar texten på inställningssidan. Värdet lagras som vilken annan inställning som helst och är **inte krypterat**, så använd det inte för lösenord eller token.

## Läs och skriv {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` returnerar standardvärdet om användaren inte har valt något värde. Använd `WriteAsync` för att skriva flera inställningar tillsammans. Använd `SubscribeAsync` för att få veta om ändringar, och frigör resultatet när du är klar.

## Ordna sidan {#arrange-the-page}

Ange `Description` för att förklara en inställning, och `ParentCategory` för att gruppera inställningar under en rubrik. `EnabledWhen` och `VisibleWhen` gör en inställning beroende av en annan.

## Återställ standardvärden {#reset-to-defaults}

En sida vars värden ditt tillägg självt förvarar (en `ExternalSettingsProvider`) kan erbjuda **Återställ standardvärden**. Tilldela `DefaultValue` till varje inställning som har ett standardvärde:

```csharp
setting.DefaultValue = "Hello";
```

Knappen för in standardvärdena på sidan, och de lagras när användaren väljer **OK**. En inställning utan standardvärde förblir som den är. Värdet läses en gång, när tillägget byggs, så det får inte bero på datorn.

`DefaultValue` ingår i version 1.3 av tilläggs-API:et. Ett tillägg som byggs med det kräver OpenDevelop 6.0.1 eller senare.

Fler medlemmar finns i [referensen](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
