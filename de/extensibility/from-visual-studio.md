# Von Visual Studio kommend

`OpenDevelop.Extensibility` folgt dem Entwurf von Microsofts SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/). Wenn Sie dieses SDK kennen, werden Sie die meisten Namen wiedererkennen. Es ist dennoch eine eigene Implementierung: Es gibt weder Binär- noch Quellcodekompatibilität, und eine Visual Studio-Erweiterung muss portiert und neu erstellt werden.

Erweiterungen auf Basis des älteren VSSDK (`AsyncPackage`, `.vsct`-Dateien, MEF-Editorkomponenten) haben hier kein direktes Gegenstück.

## Namen {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Dieselben |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Dieselben |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Dieselben; Symbolleisten verwenden ebenfalls `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` und `Order`, oder `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Dieselben, mit mehr Schlüsseln |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Ein `int`-Offset |
| `Selection` | Ein `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Dieselben |
| `LanguageServerProvider` | Derselbe |
| `DebuggerVisualizerProvider` | Derselbe |

## Unterschiede {#differences}

- **Bearbeiten:** Ein Stapel nimmt die Momentaufnahme direkt entgegen: `batch.Replace(view.Document, range, text)`. Ein `AsEditable(batch)` gibt es nicht.
- **XAML:** Sie übergeben das XAML als Zeichenfolge an `RemoteUserControl`. Es wird nicht über eine eingebettete Ressource mit dem Namen der Klasse gefunden.
- **Manifest:** Es gibt kein `.vsixmanifest`. Der Build erzeugt die `.addin`-Datei aus Ihrem Code.
- **Paket:** eine `.odaddin`-Datei anstelle einer `.vsix`, veröffentlicht in GitHub Releases statt im Marketplace.
- **Plattformen:** OpenDevelop läuft auch unter macOS und Linux. Vermeiden Sie reine Windows-APIs, oder beschränken Sie die Erweiterung mit `InstallationTargetOperatingSystems` in ihren `ExtensionMetadata`.
- **Sprachdienste:** Nicht alles, was zu Visual Studio selbst gehört, etwa Roslyn-Arbeitsbereiche, ist verfügbar.
