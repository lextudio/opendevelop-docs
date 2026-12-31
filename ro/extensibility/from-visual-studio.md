# Dacă veniți de la Visual Studio

`OpenDevelop.Extensibility` urmează designul SDK-ului [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) de la Microsoft. Dacă îl cunoașteți, veți recunoaște majoritatea numelor. Este totuși o implementare separată: nu există compatibilitate binară sau la nivel de sursă, iar o extensie Visual Studio trebuie portată și recompilată.

Extensiile bazate pe mai vechiul VSSDK (`AsyncPackage`, fișiere `.vsct`, componente de editor MEF) nu au aici un echivalent direct.

## Nume {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | La fel |
| `Command`, `CommandConfiguration`, `ToggleCommand` | La fel |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | La fel; și barele de instrumente folosesc `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` și `Order` sau `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | La fel, cu mai multe chei |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Un decalaj `int` |
| `Selection` | Un `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | La fel |
| `LanguageServerProvider` | La fel |
| `DebuggerVisualizerProvider` | La fel |

## Diferențe {#differences}

- **Editare:** un lot primește direct instantaneul: `batch.Replace(view.Document, range, text)`. Nu există `AsEditable(batch)`.
- **XAML:** transmiteți XAML-ul către `RemoteUserControl` ca șir de caractere. Nu este găsit printr-o resursă încorporată cu numele clasei.
- **Manifest:** nu există `.vsixmanifest`. Compilarea creează fișierul `.addin` din codul dumneavoastră.
- **Pachet:** un fișier `.odaddin` în locul unui `.vsix`, publicat în GitHub Releases în loc de Marketplace.
- **Platforme:** OpenDevelop rulează și pe macOS și Linux. Evitați API-urile disponibile numai pe Windows sau limitați extensia cu `InstallationTargetOperatingSystems` în `ExtensionMetadata`.
- **Servicii de limbaj:** nu este disponibil tot ce ține de Visual Studio însuși, cum ar fi spațiile de lucru Roslyn.
