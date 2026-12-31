# Se arrivi da Visual Studio

`OpenDevelop.Extensibility` segue il design dell'SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) di Microsoft. Se conosci quell'SDK, riconoscerai la maggior parte dei nomi. Si tratta comunque di un'implementazione separata: non c'è compatibilità binaria né di codice sorgente, e un'estensione di Visual Studio deve essere adattata e ricompilata.

Le estensioni basate sul vecchio VSSDK (`AsyncPackage`, file `.vsct`, componenti editor MEF) non hanno qui un equivalente diretto.

## Nomi {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Uguali |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Uguali |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Uguali; anche le barre degli strumenti usano `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` e `Order`, oppure `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Uguali, con più chiavi |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Uno scostamento `int` |
| `Selection` | Un `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Uguali |
| `LanguageServerProvider` | Uguale |
| `DebuggerVisualizerProvider` | Uguale |

## Differenze {#differences}

- **Modifica del testo:** un batch accetta direttamente l'istantanea: `batch.Replace(view.Document, range, text)`. Non esiste `AsEditable(batch)`.
- **XAML:** passi lo XAML a `RemoteUserControl` come stringa. Non viene cercato in una risorsa incorporata con il nome della classe.
- **Manifesto:** non c'è un `.vsixmanifest`. La compilazione crea il file `.addin` dal tuo codice.
- **Pacchetto:** un file `.odaddin` invece di un `.vsix`, pubblicato su GitHub Releases invece che sul Marketplace.
- **Piattaforme:** OpenDevelop funziona anche su macOS e Linux. Evita le API solo per Windows, oppure limita l'estensione con `InstallationTargetOperatingSystems` nel suo `ExtensionMetadata`.
- **Servizi di linguaggio:** non è disponibile tutto ciò che appartiene a Visual Studio stesso, come le aree di lavoro di Roslyn.
