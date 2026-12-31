# Paramètres

Déclarez un paramètre, et OpenDevelop stocke sa valeur et l'affiche sur la page de votre extension dans **Outils > Options**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Les arguments sont l'identifiant, le nom que voient les utilisateurs et la valeur par défaut. Commencez l'identifiant par le nom de votre extension et ne le changez pas par la suite : la valeur stockée est rattachée à l'identifiant.

## Types de paramètres {#kinds-of-settings}

| Méthode | Valeur |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Un nombre, avec un minimum et un maximum facultatifs |
| `Setting.Enum` | L'une de plusieurs entrées nommées |
| `Setting.FormattedString` | Du texte dans un format connu, comme un chemin, une date ou un URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Une liste |

`Setting.FormattedString` avec `SettingStringFormat.Secret()` masque le texte sur la page d'options. La valeur est stockée comme tout autre paramètre et n'est **pas chiffrée** ; ne l'utilisez donc pas pour des mots de passe ou des jetons.

## Lire et écrire {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` renvoie la valeur par défaut si l'utilisateur n'a pas choisi de valeur. Pour écrire plusieurs paramètres ensemble, utilisez `WriteAsync`. Pour être informé des changements, utilisez `SubscribeAsync` et libérez le résultat quand vous avez terminé.

## Organiser la page {#arrange-the-page}

Définissez `Description` pour expliquer un paramètre et `ParentCategory` pour regrouper des paramètres sous un titre. `EnabledWhen` et `VisibleWhen` font dépendre un paramètre d'un autre.

## Rétablir les valeurs par défaut {#reset-to-defaults}

Une page dont votre extension conserve elle-même les valeurs (un `ExternalSettingsProvider`) peut proposer **Rétablir les valeurs par défaut**. Affectez `DefaultValue` à chaque paramètre qui a une valeur par défaut :

```csharp
setting.DefaultValue = "Hello";
```

Le bouton place les valeurs par défaut dans la page, et elles sont stockées lorsque l'utilisateur choisit **OK**. Un paramètre sans valeur par défaut reste inchangé. La valeur est lue une seule fois, lors de la génération de l'extension ; elle ne doit donc pas dépendre de l'ordinateur.

`DefaultValue` fait partie de la version 1.3 de l'API d'extension. Une extension générée avec elle nécessite OpenDevelop 6.0.1 ou ultérieur.

D'autres membres figurent dans la [référence](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
