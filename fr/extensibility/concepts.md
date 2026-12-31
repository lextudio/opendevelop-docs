# Fonctionnement des extensions

Cinq idées expliquent l'essentiel de l'API.

## 1. Les contributions sont déclarées, pas enregistrées {#1-contributions-are-declared-not-registered}

Une extension se compose de classes et de propriétés statiques marquées `[Contribution]` : commandes, fenêtres Outil, paramètres, etc. Exactement une classe dérive de `Extension` et décrit l'extension dans son ensemble :

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Le premier argument est l'identité de l'extension. Conservez-la d'une version à l'autre, car OpenDevelop s'en sert pour reconnaître les mises à jour.

La génération lit les configurations et les écrit dans le manifeste `.addin`. OpenDevelop peut ainsi afficher vos éléments de menu sans charger votre code. Cela a une conséquence : une configuration est évaluée au moment de la génération ; elle ne doit donc dépendre de rien qui ne soit connu qu'à l'exécution.

## 2. Une extension s'exécute dans son propre processus {#2-an-extension-runs-in-its-own-process}

Par défaut, OpenDevelop démarre votre extension dans un processus distinct, la première fois que l'une de ses contributions est utilisée. Si l'extension plante, l'IDE continue de fonctionner.

Définissez `RequiresInProcessHosting = true` dans l'`ExtensionConfiguration` uniquement si vous avez besoin de quelque chose qui ne fonctionne que dans le processus de l'IDE, comme un type de projet ou une vue de concepteur. Vous renoncez alors à cette protection.

L'API est la même dans les deux cas.

## 3. Tout est asynchrone {#3-everything-is-asynchronous}

Chaque appel à l'IDE renvoie une `Task` et prend un `CancellationToken` comme dernier paramètre. Votre code s'exécute sur un thread d'arrière-plan et jamais sur le thread d'interface utilisateur de l'IDE.

- Transmettez le jeton que vous avez reçu.
- Ne bloquez pas avec `.Result` ou `.Wait()`.

## 4. Vous obtenez des instantanés et vous modifiez par lots {#4-you-get-snapshots-and-you-change-things-in-batches}

L'API ne vous donne jamais un objet actif de l'IDE. Vous lisez un *instantané*, une copie immuable d'un document ou d'un projet à un instant donné. Pour modifier quelque chose, vous envoyez un *lot* qui fait référence à l'instantané :

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Si l'utilisateur a saisi quelque chose après la prise de l'instantané, le lot échoue en bloc et ne modifie rien. Vérifiez `response.Succeeded`, prenez un nouvel instantané et réessayez si cela a du sens.

## 5. Les contraintes sont des données {#5-constraints-are-data}

`EnabledWhen` et `VisibleWhen` déterminent quand une commande est disponible. Ce sont des descriptions que l'IDE évalue lui-même, pas du code de votre part ; votre extension n'a donc pas besoin d'être chargée :

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combinez les contraintes avec `&`, `|` et `!`. `ClientContextKey` répertorie les valeurs que vous pouvez tester.

## Les domaines de l'API {#the-areas-of-the-api}

À l'intérieur d'une contribution, `Extensibility` donne accès à ces domaines :

| Domaine | Son usage |
|---|---|
| `Shell()` | Invites, boîtes de dialogue, sélecteurs de fichiers, progression, presse-papiers, fenêtres Outil |
| `Documents()` | Ouverture, enregistrement et fermeture de fichiers, et événements de document |
| `Editor()` | Texte, sélection et options des éditeurs ouverts, et modifications |
| `Workspaces()` | [La solution et ses projets](projects.md) |
| `Views()` | Canaux du volet Sortie |
| `Languages()` | Diagnostics et serveurs de langage |
| `Settings()` | Lecture et écriture des paramètres |
| `Configuration()` | Données que votre extension stocke pour elle-même |

## Vos propres services {#your-own-services}

Remplacez `InitializeServices` dans la classe `Extension` pour enregistrer des services. Les contributions les reçoivent par leurs constructeurs :

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versions {#versions}

L'API possède sa propre version, la *version de contrat*, indépendante de la version d'OpenDevelop. Une nouvelle version mineure ne fait qu'ajouter à l'API. Une nouvelle version majeure peut en supprimer ou en modifier des parties. Une extension s'exécute sur tout OpenDevelop ayant la même version majeure et au moins la version mineure avec laquelle elle a été générée. Sinon, OpenDevelop la désactive et explique pourquoi à l'utilisateur. Générez donc avec la plus ancienne version d'OpenDevelop que vous souhaitez prendre en charge.

Cette promesse ne couvre pas :

- l'[API expérimentale](#experimental-api) ci-dessous
- les classes propres à l'IDE, comme celle qu'un `HostContribution` désigne. Elles sont destinées aux extensions avec `RequiresInProcessHosting` et peuvent changer à chaque version d'OpenDevelop.
- les noms que vous écrivez sous forme de texte : les chemins de `CommandPlacement.AtPath` et les ressources image telles que `Icons.16x16.FindIcon`. Utilisez `CommandPlacement.KnownPlacements` et `ImageMoniker.KnownValues` quand vous le pouvez.

### API expérimentale {#experimental-api}

Certains types et membres ne s'accompagnent d'aucune promesse de compatibilité. Le compilateur signale une erreur lorsque vous les utilisez, et la [référence de l'API](../../extensibility/reference/README.md) les répertorie avec la mention **Expérimental** :

| Erreur | Ce qu'elle marque |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, qui ajoute des concepteurs visuels. Seuls les concepteurs d'OpenDevelop l'utilisent, car sa forme change encore. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` et quelques autres membres, que l'IDE implémente et appelle lui-même. Les extensions n'en ont pas besoin. |
| `ODEXT003` | API propre à OpenDevelop, pour laquelle VisualStudio.Extensibility n'a rien d'équivalent. Sa forme n'est pas encore arrêtée. |

Elles peuvent changer ou disparaître à chaque version, y compris les versions mineures. Si vous voulez publier un concepteur, veuillez [ouvrir une issue](https://github.com/lextudio/OpenDevelop/issues) et nous dire ce dont vous avez besoin.
