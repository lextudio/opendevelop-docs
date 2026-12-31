# Commandes

Une commande est une action que l'utilisateur peut exécuter depuis un menu, une barre d'outils ou le clavier. Dérivez de `Command`, marquez la classe avec `[Contribution]` et décrivez-la dans `CommandConfiguration`.

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

Le code complet se trouve dans l'exemple [InsertGuid](../../extensibility/samples/InsertGuid).

## Où apparaît une commande {#where-a-command-appears}

`CommandPlacement.KnownPlacements` répertorie les menus, les menus contextuels et les barres d'outils de l'IDE. Une commande peut avoir plusieurs emplacements.

| Pour | Utilisez |
|---|---|
| Ordonner vos commandes dans un menu | `Order`, et `SeparatorBefore` pour une ligne au-dessus |
| Placer une commande à côté d'un élément de l'IDE | `InsertBefore` ou `InsertAfter`, avec l'identifiant de cet élément |
| Utiliser un ordre différent dans un seul emplacement | `placement.WithPriority(...)` ou `placement.WithInsertPosition(...)` |
| Créer un sous-menu | `CommandPlacement.Submenu(...)`, ou une `MenuConfiguration` avec ses enfants |

## Son apparence {#how-it-looks}

- `Icon` accepte l'une des valeurs de `ImageMoniker.KnownValues`, ou le nom d'une ressource image de l'IDE.
- `IconSettings` choisit entre l'icône seule et l'icône avec le texte.
- `TooltipText` est l'info-bulle.

## Raccourcis {#shortcuts}

Un `CommandShortcut` correspond à une touche avec des modificateurs, ou à deux successivement pour une combinaison telle que `Ctrl+K, Ctrl+C`. Les touches portent les noms de l'énumération `Key` de WPF : `G`, `F8`, `D1`, `OemPlus`. Les raccourcis ne sont que des valeurs par défaut. Les utilisateurs les modifient dans **Outils > Options > Général > Clavier**.

Définissez l'`ActivationConstraint` d'un raccourci lorsque la touche ne doit exécuter la commande qu'à certains endroits. Tant que la contrainte n'est pas satisfaite, d'autres commandes peuvent utiliser la touche. Un raccourci choisi par l'utilisateur fonctionne toujours.

## Quand elle est disponible {#when-it-is-available}

Utilisez `EnabledWhen` et `VisibleWhen` pour les conditions que l'IDE peut évaluer lui-même ; [Fonctionnement des extensions](concepts.md#5-constraints-are-data) les décrit. Si seul votre code connaît la réponse, appelez `SetEnabledState` ou `SetVisibilityState`. Les deux remplacent la contrainte jusqu'à ce que vous passiez `null`.

Définissez `DisableDuringExecution` pour ignorer la commande tant qu'elle est encore en cours d'exécution.

## Ce que l'utilisateur regardait {#what-the-user-was-looking-at}

L'`IClientContext` décrit le moment où l'utilisateur a exécuté la commande :

| Appel | Résultat |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Le document actif |
| `context.GetSelectedPathAsync(...)` | L'élément sur lequel l'utilisateur a cliqué, par exemple un fichier dans l'Explorateur de solutions |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Le texte, la sélection et le point d'insertion de l'éditeur actif |

Tous renvoient `null` si rien de tel n'existe ; vérifiez-le donc.

## Autres types de commandes {#other-kinds-of-commands}

- **Case à cocher :** dérivez de `ToggleCommand` et définissez `IsChecked`.
- **À chaque démarrage :** définissez `RunAtStartup`. L'IDE démarre alors votre processus à chaque fois ; utilisez-le donc avec parcimonie.
- **Une liste connue seulement à l'exécution :** voir `DynamicCommandAnchor`.

La [référence](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) donne les détails.
