# Passer de l'API de l'arbre AddIn

Jusqu'à la version 5.9.8, les add-ins d'OpenDevelop utilisaient l'API héritée de SharpDevelop : un fichier `.addin` écrit à la main qui place des classes telles que `AbstractMenuCommand` dans l'arbre AddIn. OpenDevelop 6.0.0 la remplace par `OpenDevelop.Extensibility` et la déclare obsolète.

Obsolète signifie que ces classes existent toujours dans 6.0.0 et que le compilateur signale l'avertissement `OD0001` là où vous les utilisez. Ne commencez pas un nouvel add-in avec elles, et prévoyez de migrer ceux qui existent.

D'autres anciens types ont disparu. La version 6.0.0 a supprimé 49 types publics de l'assembly `ICSharpCode.SharpDevelop` que ni OpenDevelop ni ses propres add-ins n'utilisaient, comme un moteur NuGet inutilisé et des parties de l'ancien modèle de classes. Un add-in qui utilise l'un d'eux ne se compile plus avec 6.0.0. Ils n'ont pas de remplacement direct ; cherchez la tâche correspondante dans le tableau ci-dessous.

## Ce qui remplace quoi {#what-replaces-what}

| API de l'arbre AddIn | OpenDevelop.Extensibility |
|---|---|
| Un fichier `.addin` écrit à la main | Des classes `[Contribution]` ; la génération crée le fichier |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` et `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) avec `ClientContextKey` |
| `IDoozer` | Pas d'équivalent direct. `HostContribution` couvre certains points d'extension de l'IDE, en cours de processus uniquement. |
| Une commande qui démarre avec l'IDE | `RunAtStartup` dans la `CommandConfiguration` |
| Un volet | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Un panneau d'options | [Paramètres](settings.md), ou `OptionsPage` pour votre propre page |

Les classes de service statiques sont elles aussi obsolètes. `Extensibility` fonctionne dans les deux modèles d'hébergement. Le code qui s'exécute dans le processus de l'IDE et n'a pas `Extensibility` sous la main peut utiliser les objets de service de `SD`, qui ne sont pas obsolètes.

| Classe statique | Dans une partie d'extension | En cours de processus, sans `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Un `Setting`, lu via `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` et les autres commandes de génération | `Workspaces().BuildAsync`, `RebuildAsync` ou `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` ou `RunAsync` | `SD.Debugger` |

## Migrer en deux étapes {#move-in-two-steps}

Vous n'avez pas à tout réécrire d'un coup.

1. **Modifiez d'abord les contributions.** Remplacez le fichier `.addin` et les classes de commande, et définissez `RequiresInProcessHosting = true` dans votre `ExtensionConfiguration`. L'extension s'exécute alors toujours dans le processus de l'IDE, où votre code existant peut utiliser les services de l'IDE.
2. **Quittez ensuite le processus de l'IDE.** Remplacez les appels aux services de l'IDE par `Extensibility` et supprimez `RequiresInProcessHosting`. Ignorez cette étape si vous avez besoin de quelque chose qui ne fonctionne qu'en cours de processus.

## Points à surveiller {#what-to-watch-for}

- **Threads :** `ExecuteCommandAsync` s'exécute sur un thread d'arrière-plan. Les anciennes commandes s'exécutaient sur le thread d'interface utilisateur. Les commandes en cours de processus qui travaillent sur les objets propres à l'IDE peuvent dériver de `MainThreadCommand`.
- **Raccourcis de l'utilisateur :** un raccourci qu'un utilisateur a modifié est rattaché au nom complet de la classe de la commande. Conservez ce nom pour conserver le raccourci.
- **Identifiants des éléments :** si d'autres add-ins placent leurs éléments à côté des vôtres, conservez l'ancien identifiant avec `ItemId`.
- **Identité :** conservez l'identité de l'ancien manifeste comme premier argument de `ExtensionMetadata`, afin que les utilisateurs obtiennent une mise à jour et non un second add-in.
- **Anciennes versions de l'IDE :** l'add-in porté ne s'exécute pas sur la version 5.9.8 ou antérieure. Laissez votre dernière ancienne version disponible pour ces utilisateurs.
