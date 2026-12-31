# Einstellungen

Deklarieren Sie eine Einstellung, und OpenDevelop speichert ihren Wert und zeigt ihn auf der Seite Ihrer Erweiterung unter **Extras > Optionen** an.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Die Argumente sind die ID, der Name, den die Benutzer sehen, und der Standardwert. Beginnen Sie die ID mit dem Namen Ihrer Erweiterung und ändern Sie sie später nicht: Der gespeicherte Wert gehört zur ID.

## Arten von Einstellungen {#kinds-of-settings}

| Methode | Wert |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Eine Zahl mit optionalem Minimum und Maximum |
| `Setting.Enum` | Einer von mehreren benannten Einträgen |
| `Setting.FormattedString` | Text in einem bekannten Format, etwa ein Pfad, ein Datum oder eine URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Eine Liste |

`Setting.FormattedString` mit `SettingStringFormat.Secret()` maskiert den Text auf der Optionsseite. Der Wert wird wie jede andere Einstellung gespeichert und ist **nicht verschlüsselt**, verwenden Sie ihn also nicht für Kennwörter oder Token.

## Lesen und schreiben {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` gibt den Standardwert zurück, wenn der Benutzer keinen Wert gewählt hat. Um mehrere Einstellungen zusammen zu schreiben, verwenden Sie `WriteAsync`. Um über Änderungen informiert zu werden, verwenden Sie `SubscribeAsync` und geben das Ergebnis frei, wenn Sie fertig sind.

## Die Seite gestalten {#arrange-the-page}

Setzen Sie `Description`, um eine Einstellung zu erklären, und `ParentCategory`, um Einstellungen unter einer Überschrift zu gruppieren. `EnabledWhen` und `VisibleWhen` machen eine Einstellung von einer anderen abhängig.

## Auf Standardwerte zurücksetzen {#reset-to-defaults}

Eine Seite, deren Werte Ihre Erweiterung selbst verwaltet (ein `ExternalSettingsProvider`), kann **Auf Standardwerte zurücksetzen** anbieten. Weisen Sie jeder Einstellung mit Standardwert `DefaultValue` zu:

```csharp
setting.DefaultValue = "Hello";
```

Die Schaltfläche trägt die Standardwerte in die Seite ein, und sie werden gespeichert, wenn der Benutzer **OK** wählt. Eine Einstellung ohne Standardwert bleibt, wie sie ist. Der Wert wird einmal gelesen, wenn die Erweiterung erstellt wird, und darf daher nicht vom Computer abhängen.

`DefaultValue` gehört zur Version 1.3 der Erweiterungs-API. Eine damit erstellte Erweiterung benötigt OpenDevelop 6.0.1 oder neuer.

Weitere Member stehen in der [Referenz](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
