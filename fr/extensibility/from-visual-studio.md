# Venir de Visual Studio

`OpenDevelop.Extensibility` suit la conception du SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) de Microsoft. Si vous connaissez ce SDK, vous reconnaîtrez la plupart des noms. Il s'agit néanmoins d'une implémentation distincte : il n'y a aucune compatibilité binaire ou de code source, et une extension Visual Studio doit être portée et régénérée.

Les extensions basées sur l'ancien VSSDK (`AsyncPackage`, fichiers `.vsct`, composants d'éditeur MEF) n'ont pas d'équivalent direct ici.

## Noms {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Identiques |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Identiques |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Identiques ; les barres d'outils utilisent aussi `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` et `Order`, ou `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Identiques, avec davantage de clés |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Un décalage `int` |
| `Selection` | Un `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Identiques |
| `LanguageServerProvider` | Identique |
| `DebuggerVisualizerProvider` | Identique |

## Différences {#differences}

- **Modification :** un lot prend directement l'instantané : `batch.Replace(view.Document, range, text)`. Il n'y a pas de `AsEditable(batch)`.
- **XAML :** vous transmettez le XAML à `RemoteUserControl` sous forme de chaîne. Il n'est pas recherché dans une ressource incorporée portant le nom de la classe.
- **Manifeste :** il n'y a pas de `.vsixmanifest`. La génération crée le fichier `.addin` à partir de votre code.
- **Package :** un fichier `.odaddin` au lieu d'un `.vsix`, publié sur les GitHub Releases plutôt que sur la Marketplace.
- **Plateformes :** OpenDevelop s'exécute aussi sous macOS et Linux. Évitez les API propres à Windows, ou limitez l'extension avec `InstallationTargetOperatingSystems` dans son `ExtensionMetadata`.
- **Services de langage :** tout ce qui appartient à Visual Studio lui-même, comme les espaces de travail Roslyn, n'est pas disponible.
