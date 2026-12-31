# Instellingen

Declareer een instelling, en OpenDevelop slaat de waarde op en toont deze op de pagina van uw extensie in **Extra > Opties**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

De argumenten zijn de id, de naam die gebruikers zien en de standaardwaarde. Begin de id met de naam van uw extensie en wijzig hem later niet: de opgeslagen waarde hoort bij de id.

## Soorten instellingen {#kinds-of-settings}

| Methode | Waarde |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Een getal, met een optioneel minimum en maximum |
| `Setting.Enum` | Een van meerdere benoemde vermeldingen |
| `Setting.FormattedString` | Tekst in een bekende indeling, zoals een pad, een datum of een URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Een lijst |

`Setting.FormattedString` met `SettingStringFormat.Secret()` maskeert de tekst op de optiepagina. De waarde wordt opgeslagen zoals elke andere instelling en is **niet versleuteld**, dus gebruik dit niet voor wachtwoorden of tokens.

## Lezen en schrijven {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` geeft de standaardwaarde terug als de gebruiker geen waarde heeft gekozen. Gebruik `WriteAsync` om meerdere instellingen samen te schrijven. Gebruik `SubscribeAsync` om over wijzigingen te worden geïnformeerd, en ruim het resultaat op als u klaar bent.

## De pagina indelen {#arrange-the-page}

Stel `Description` in om een instelling uit te leggen, en `ParentCategory` om instellingen onder een kop te groeperen. `EnabledWhen` en `VisibleWhen` maken een instelling afhankelijk van een andere.

## Standaardwaarden herstellen {#reset-to-defaults}

Een pagina waarvan uw extensie de waarden zelf bewaart (een `ExternalSettingsProvider`) kan **Standaardwaarden herstellen** aanbieden. Wijs `DefaultValue` toe aan elke instelling die een standaardwaarde heeft:

```csharp
setting.DefaultValue = "Hello";
```

De knop zet de standaardwaarden in de pagina, en ze worden opgeslagen wanneer de gebruiker **OK** kiest. Een instelling zonder standaardwaarde blijft zoals ze is. De waarde wordt één keer gelezen, wanneer de extensie wordt gebouwd, en mag dus niet van de computer afhangen.

`DefaultValue` hoort bij versie 1.3 van de extensie-API. Een extensie die ermee is gebouwd, heeft OpenDevelop 6.0.1 of later nodig.

Meer leden vindt u in de [naslag](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
