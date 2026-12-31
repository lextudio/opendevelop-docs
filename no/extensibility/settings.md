# Innstillinger

Deklarer en innstilling, så lagrer OpenDevelop verdien og viser den på siden til utvidelsen din i **Verktøy > Alternativer**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Argumentene er id-en, navnet brukerne ser, og standardverdien. La id-en begynne med navnet på utvidelsen, og ikke endre den senere: Den lagrede verdien hører til id-en.

## Typer innstillinger {#kinds-of-settings}

| Metode | Verdi |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Et tall, med valgfritt minimum og maksimum |
| `Setting.Enum` | Én av flere navngitte oppføringer |
| `Setting.FormattedString` | Tekst i et kjent format, for eksempel en bane, en dato eller en URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | En liste |

`Setting.FormattedString` med `SettingStringFormat.Secret()` skjuler teksten på alternativsiden. Verdien lagres som alle andre innstillinger og er **ikke kryptert**, så ikke bruk den til passord eller tokener.

## Lese og skrive {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` returnerer standardverdien hvis brukeren ikke har valgt noen verdi. Hvis du vil skrive flere innstillinger samtidig, bruker du `WriteAsync`. Hvis du vil få beskjed om endringer, bruker du `SubscribeAsync` og frigjør resultatet når du er ferdig.

## Ordne siden {#arrange-the-page}

Sett `Description` for å forklare en innstilling, og `ParentCategory` for å gruppere innstillinger under en overskrift. `EnabledWhen` og `VisibleWhen` gjør en innstilling avhengig av en annen.

## Tilbakestill til standardverdier {#reset-to-defaults}

En side der utvidelsen din selv holder på verdiene (en `ExternalSettingsProvider`), kan tilby **Tilbakestill til standardverdier**. Tilordne `DefaultValue` til hver innstilling som har en standardverdi:

```csharp
setting.DefaultValue = "Hello";
```

Knappen setter standardverdiene inn på siden, og de lagres når brukeren velger **OK**. En innstilling uten standardverdi blir stående som den er. Verdien leses én gang, når utvidelsen bygges, så den kan ikke avhenge av datamaskinen.

`DefaultValue` er en del av versjon 1.3 av utvidelses-API-et. En utvidelse som bygges med det, krever OpenDevelop 6.0.1 eller nyere.

Flere medlemmer finnes i [referansen](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
