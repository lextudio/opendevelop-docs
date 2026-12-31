# Premiers pas

Ce guide crée une extension avec une commande, l'exécute et indique où aller ensuite.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Écrire un complément simple](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Avant de commencer {#before-you-start}

Il vous faut :

- OpenDevelop 6.0.0 ou ultérieur, qui contient l'API et ses outils de génération ;
- le SDK .NET 11.

Vous n'avez pas besoin du code source d'OpenDevelop.

## Créer le projet {#create-the-project}

Dans OpenDevelop, choisissez **Fichier > Nouveau > Solution** et sélectionnez le modèle **OpenDevelop Extension**. Il crée trois fichiers :

| Fichier | Rôle |
|---|---|
| Le fichier projet | Définit `OpenDevelopUseExtensibility` et trouve l'OpenDevelop installé pour la génération |
| `ExtensionEntryPoint.cs` | Donne le nom de l'extension, sa version et son éditeur |
| `HelloCommand.cs` | Une commande dans le menu **Outils** |

Vous pouvez aussi partir d'une copie de l'exemple [HelloCommand](../../extensibility/samples/HelloCommand). Les exemples conservent leurs paramètres de projet communs dans [Directory.Build.props](../../extensibility/samples/Directory.Build.props) ; copiez donc également ce fichier.

## Examiner la commande {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` indique à la génération que cette classe ajoute quelque chose à l'IDE.
- `CommandConfiguration` indique le nom de la commande et l'endroit où elle apparaît.
- `ExecuteCommandAsync` s'exécute lorsque l'utilisateur choisit la commande.
- `Extensibility` donne accès à toutes les parties de l'API. `Shell()` est l'un de ses domaines.

Il n'y a aucun manifeste à écrire. La génération crée le fichier `.addin` à partir de vos classes `[Contribution]`.

## L'exécuter et le déboguer {#run-and-debug-it}

Appuyez sur **F5** dans OpenDevelop. Un second OpenDevelop démarre avec votre extension chargée et une configuration qui lui est propre ; vos paramètres habituels ne sont donc pas affectés. Choisissez **Outils > Say Hello** ; la commande du modèle porte un nom similaire.

Sans l'IDE, générez le projet et démarrez OpenDevelop avec le dossier de sortie :

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Sous Windows et Linux, utilisez le chemin de votre propre OpenDevelop.

## Si quelque chose ne fonctionne pas {#if-something-does-not-work}

| Symptôme | Cause |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop n'est pas à l'emplacement par défaut. Définissez `OPENDEVELOP_APP_PATH` sur son exécutable. |
| La génération trouve OpenDevelop, mais pas `OpenDevelop.Extensibility` | Cet OpenDevelop est trop ancien. Installez la version 6.0.0 ou ultérieure. |
| La commande est absente du menu | La classe n'a pas d'attribut `[Contribution]`, ou sa configuration n'a pas d'emplacement. |

## Ensuite {#next}

Lisez [Fonctionnement des extensions](concepts.md), puis le guide de la partie qui vous intéresse.
