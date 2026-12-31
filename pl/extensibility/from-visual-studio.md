# Przejście z Visual Studio

`OpenDevelop.Extensibility` jest zgodne z projektem zestawu SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) firmy Microsoft. Jeśli znasz ten zestaw SDK, rozpoznasz większość nazw. To jednak osobna implementacja: nie ma zgodności binarnej ani źródłowej, a rozszerzenie Visual Studio trzeba przenieść i zbudować ponownie.

Rozszerzenia oparte na starszym VSSDK (`AsyncPackage`, pliki `.vsct`, komponenty edytora MEF) nie mają tu bezpośredniego odpowiednika.

## Nazwy {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Tak samo |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Tak samo |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Tak samo; paski narzędzi także używają `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` i `Order` albo `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Tak samo, z większą liczbą kluczy |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Przesunięcie typu `int` |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Tak samo |
| `LanguageServerProvider` | Tak samo |
| `DebuggerVisualizerProvider` | Tak samo |

## Różnice {#differences}

- **Edycja:** partia przyjmuje migawkę bezpośrednio: `batch.Replace(view.Document, range, text)`. Nie ma `AsEditable(batch)`.
- **XAML:** XAML przekazujesz do `RemoteUserControl` jako ciąg znaków. Nie jest wyszukiwany przez zasób osadzony o nazwie klasy.
- **Manifest:** nie ma pliku `.vsixmanifest`. Kompilacja tworzy plik `.addin` z Twojego kodu.
- **Pakiet:** plik `.odaddin` zamiast `.vsix`, publikowany w GitHub Releases zamiast w Marketplace.
- **Platformy:** OpenDevelop działa także w systemach macOS i Linux. Unikaj interfejsów API dostępnych tylko w Windows albo ogranicz rozszerzenie za pomocą `InstallationTargetOperatingSystems` w jego `ExtensionMetadata`.
- **Usługi językowe:** nie wszystko, co należy do samego Visual Studio, na przykład obszary robocze Roslyn, jest dostępne.
