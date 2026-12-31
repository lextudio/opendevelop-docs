# Přicházíte z Visual Studia

`OpenDevelop.Extensibility` vychází z návrhu sady SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) od Microsoftu. Pokud tuto sadu SDK znáte, většinu názvů poznáte. Jde však o samostatnou implementaci: není zde binární ani zdrojová kompatibilita a rozšíření pro Visual Studio je třeba přenést a znovu sestavit.

Rozšíření založená na starší sadě VSSDK (`AsyncPackage`, soubory `.vsct`, komponenty editoru MEF) zde nemají přímý protějšek.

## Názvy {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Stejné |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Stejné |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Stejné; panely nástrojů také používají `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` a `Order`, nebo `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Stejné, s více klíči |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Posun typu `int` |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Stejné |
| `LanguageServerProvider` | Stejné |
| `DebuggerVisualizerProvider` | Stejné |

## Rozdíly {#differences}

- **Úpravy:** dávka přijímá snímek přímo: `batch.Replace(view.Document, range, text)`. Žádné `AsEditable(batch)` není.
- **XAML:** XAML předáváte do `RemoteUserControl` jako řetězec. Nehledá se ve vloženém prostředku s názvem třídy.
- **Manifest:** žádný `.vsixmanifest` není. Sestavení vytvoří soubor `.addin` z vašeho kódu.
- **Balíček:** soubor `.odaddin` místo `.vsix`, publikovaný v GitHub Releases místo na Marketplace.
- **Platformy:** OpenDevelop běží také v macOS a Linuxu. Vyhněte se rozhraním API dostupným jen ve Windows, nebo rozšíření omezte pomocí `InstallationTargetOperatingSystems` v jeho `ExtensionMetadata`.
- **Jazykové služby:** není dostupné všechno, co patří k samotnému Visual Studiu, například pracovní prostory Roslyn.
