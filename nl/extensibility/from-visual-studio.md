# Overstappen van Visual Studio

`OpenDevelop.Extensibility` volgt het ontwerp van de SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) van Microsoft. Als u die SDK kent, herkent u de meeste namen. Het is wel een afzonderlijke implementatie: er is geen binaire of broncodecompatibiliteit, en een extensie voor Visual Studio moet worden overgezet en opnieuw gebouwd.

Extensies op basis van de oudere VSSDK (`AsyncPackage`, `.vsct`-bestanden, MEF-editoronderdelen) hebben hier geen directe tegenhanger.

## Namen {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Hetzelfde |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Hetzelfde |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Hetzelfde; werkbalken gebruiken ook `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` en `Order`, of `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Hetzelfde, met meer sleutels |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Een positie als `int` |
| `Selection` | Een `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Hetzelfde |
| `LanguageServerProvider` | Hetzelfde |
| `DebuggerVisualizerProvider` | Hetzelfde |

## Verschillen {#differences}

- **Bewerken:** een batch neemt de momentopname rechtstreeks: `batch.Replace(view.Document, range, text)`. Er is geen `AsEditable(batch)`.
- **XAML:** u geeft de XAML als tekenreeks door aan `RemoteUserControl`. Deze wordt niet gezocht via een ingesloten resource met de naam van de klasse.
- **Manifest:** er is geen `.vsixmanifest`. De build maakt het `.addin`-bestand op basis van uw code.
- **Pakket:** een `.odaddin`-bestand in plaats van een `.vsix`, gepubliceerd op GitHub Releases in plaats van de Marketplace.
- **Platforms:** OpenDevelop draait ook op macOS en Linux. Vermijd API’s die alleen op Windows werken, of beperk de extensie met `InstallationTargetOperatingSystems` in de `ExtensionMetadata`.
- **Taalservices:** niet alles wat bij Visual Studio zelf hoort, zoals Roslyn-werkruimten, is beschikbaar.
