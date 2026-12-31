# For deg som kommer fra Visual Studio

`OpenDevelop.Extensibility` følger utformingen til Microsofts SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/). Hvis du kjenner den SDK-en, kjenner du igjen de fleste navnene. Det er likevel en egen implementering: Det finnes ingen binær- eller kildekodekompatibilitet, og en Visual Studio-utvidelse må flyttes og bygges på nytt.

Utvidelser basert på den eldre VSSDK (`AsyncPackage`, `.vsct`-filer, MEF-komponenter for redigeringsprogrammet) har ingen direkte motpart her.

## Navn {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | De samme |
| `Command`, `CommandConfiguration`, `ToggleCommand` | De samme |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | De samme; verktøylinjer bruker også `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` og `Order`, eller `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | De samme, med flere nøkler |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | En `int`-forskyvning |
| `Selection` | Et `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | De samme |
| `LanguageServerProvider` | Den samme |
| `DebuggerVisualizerProvider` | Den samme |

## Forskjeller {#differences}

- **Redigering:** En sats tar øyeblikksbildet direkte: `batch.Replace(view.Document, range, text)`. Det finnes ingen `AsEditable(batch)`.
- **XAML:** Du sender XAML-en til `RemoteUserControl` som en streng. Den finnes ikke gjennom en innebygd ressurs med navnet på klassen.
- **Manifest:** Det finnes ingen `.vsixmanifest`. Byggingen oppretter `.addin`-filen fra koden din.
- **Pakke:** en `.odaddin`-fil i stedet for en `.vsix`, publisert på GitHub Releases i stedet for Marketplace.
- **Plattformer:** OpenDevelop kjører også på macOS og Linux. Unngå API-er som bare finnes på Windows, eller begrens utvidelsen med `InstallationTargetOperatingSystems` i `ExtensionMetadata`.
- **Språktjenester:** Ikke alt som hører til selve Visual Studio, for eksempel Roslyn-arbeidsområder, er tilgjengelig.
