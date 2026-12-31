# Extensibilité

Documentation et exemples pour `OpenDevelop.Extensibility`, l'API qui permet d'écrire des add-ins pour [OpenDevelop](https://github.com/lextudio/OpenDevelop).

L'API est entièrement asynchrone, et par défaut une extension s'exécute dans son propre processus ; elle ne peut donc pas faire planter ni figer l'IDE. Sa conception suit le modèle VisualStudio.Extensibility de Microsoft, mais il s'agit d'une API distincte : [Venir de Visual Studio](from-visual-studio.md) explique les différences.

L'API est disponible à partir d'OpenDevelop 6.0.0. Cette version déclare aussi obsolète l'API de l'arbre AddIn héritée de SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` et d'autres). Si vous avez un tel add-in, lisez [Passer de l'API de l'arbre AddIn](from-addin-tree.md).

## Guides {#guides}

### Tutoriel {#tutorial}

- [Premiers pas](getting-started.md) : créer, exécuter et déboguer votre première extension.

### Guides pratiques {#how-to-guides}

- [Commandes](commands.md) : menus, barres d'outils, raccourcis et contexte.
- [La solution et ses projets](projects.md) : lire et modifier la solution, générer et exécuter.
- [Éditeur et documents](editor.md) : lire et modifier du texte.
- [Fenêtres Outil et boîtes de dialogue](tool-windows.md) : afficher votre propre interface utilisateur.
- [Paramètres](settings.md) : des options qu'OpenDevelop stocke et affiche pour vous.
- [Empaqueter et publier](publishing.md) : publier un package `.odaddin`.
- [Passer de l'API de l'arbre AddIn](from-addin-tree.md) : porter un add-in SharpDevelop ou OpenDevelop existant.
- [Venir de Visual Studio](from-visual-studio.md) : noms et différences.

### Explications {#explanation}

- [Fonctionnement des extensions](concepts.md) : contributions, processus, instantanés et contraintes.

### Référence {#reference}

La [référence de l'API](../../extensibility/reference/README.md) répertorie tous les types publics. Elle couvre aussi des domaines qui n'ont pas encore de guide, comme les serveurs de langage, les visualiseurs de débogueur, les marges de l'éditeur, les code lenses, les éditeurs personnalisés et les requêtes de projet.

## Exemples {#samples}

| Exemple | Montre |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Une commande dans le menu Outils, une invite et un paramètre |
| [InsertGuid](../../extensibility/samples/InsertGuid) | La modification du document actif, un raccourci et une contrainte d'activation |
| [WordCount](../../extensibility/samples/WordCount) | Une fenêtre Outil avec un contexte de données et un bouton |

Générez-les avec un OpenDevelop installé et le SDK .NET 11 :

```bash
dotnet build extensibility/samples/Samples.slnx
```

Si OpenDevelop n'est pas à son emplacement par défaut, définissez d'abord `OPENDEVELOP_APP_PATH` sur son exécutable.
