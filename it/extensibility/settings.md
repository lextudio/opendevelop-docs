# Impostazioni

Dichiara un'impostazione e OpenDevelop ne memorizza il valore e la mostra nella pagina della tua estensione in **Strumenti > Opzioni**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Gli argomenti sono l'id, il nome che vedono gli utenti e il valore predefinito. Fai iniziare l'id con il nome della tua estensione e non cambiarlo in seguito: il valore memorizzato appartiene all'id.

## Tipi di impostazioni {#kinds-of-settings}

| Metodo | Valore |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Un numero, con un minimo e un massimo facoltativi |
| `Setting.Enum` | Una di più voci con nome |
| `Setting.FormattedString` | Testo in un formato noto, come un percorso, una data o un URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Un elenco |

`Setting.FormattedString` con `SettingStringFormat.Secret()` maschera il testo nella pagina delle opzioni. Il valore è memorizzato come qualsiasi altra impostazione e **non è crittografato**, quindi non usarlo per password o token.

## Leggere e scrivere {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` restituisce il valore predefinito se l'utente non ne ha scelto uno. Per scrivere più impostazioni insieme, usa `WriteAsync`. Per essere avvisato delle modifiche, usa `SubscribeAsync` ed elimina il risultato con dispose quando hai finito.

## Organizzare la pagina {#arrange-the-page}

Imposta `Description` per spiegare un'impostazione e `ParentCategory` per raggruppare le impostazioni sotto un'intestazione. `EnabledWhen` e `VisibleWhen` fanno dipendere un'impostazione da un'altra.

## Ripristinare i valori predefiniti {#reset-to-defaults}

Una pagina i cui valori sono conservati dalla tua estensione stessa (un `ExternalSettingsProvider`) può offrire **Ripristina valori predefiniti**. Assegna `DefaultValue` a ogni impostazione che ha un valore predefinito:

```csharp
setting.DefaultValue = "Hello";
```

Il pulsante inserisce i valori predefiniti nella pagina, che vengono memorizzati quando l'utente sceglie **OK**. Un'impostazione senza valore predefinito resta invariata. Il valore viene letto una sola volta, quando l'estensione viene compilata, quindi non deve dipendere dal computer.

`DefaultValue` fa parte della versione 1.3 dell'API delle estensioni. Un'estensione compilata con essa richiede OpenDevelop 6.0.1 o successivo.

Altri membri sono nel [riferimento](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
