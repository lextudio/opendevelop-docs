# Komma från Visual Studio

`OpenDevelop.Extensibility` följer utformningen av Microsofts SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/). Om du kan det SDK:t känner du igen de flesta namnen. Det är ändå en separat implementation: det finns ingen binär kompatibilitet eller källkodskompatibilitet, och ett Visual Studio-tillägg måste porteras och byggas om.

Tillägg som bygger på det äldre VSSDK (`AsyncPackage`, `.vsct`-filer, MEF-redigerarkomponenter) har ingen direkt motsvarighet här.

## Namn {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Samma |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Samma |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Samma; verktygsfält använder också `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` och `Order`, eller `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Samma, med fler nycklar |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | En förskjutning av typen `int` |
| `Selection` | Ett `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Samma |
| `LanguageServerProvider` | Samma |
| `DebuggerVisualizerProvider` | Samma |

## Skillnader {#differences}

- **Redigering:** en batch tar ögonblicksbilden direkt: `batch.Replace(view.Document, range, text)`. Det finns ingen `AsEditable(batch)`.
- **XAML:** du skickar XAML till `RemoteUserControl` som en sträng. Den hittas inte genom en inbäddad resurs med klassens namn.
- **Manifest:** det finns ingen `.vsixmanifest`. Bygget skapar `.addin`-filen från din kod.
- **Paket:** en `.odaddin`-fil i stället för en `.vsix`, publicerad på GitHub Releases i stället för på Marketplace.
- **Plattformar:** OpenDevelop körs även på macOS och Linux. Undvik API:er som bara finns i Windows, eller begränsa tillägget med `InstallationTargetOperatingSystems` i dess `ExtensionMetadata`.
- **Språktjänster:** allt som hör till Visual Studio självt, till exempel Roslyn-arbetsytor, är inte tillgängligt.
