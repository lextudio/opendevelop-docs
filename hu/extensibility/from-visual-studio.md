# Áttérés a Visual Studióról

Az `OpenDevelop.Extensibility` a Microsoft [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) SDK-jának felépítését követi. Ha ismeri azt az SDK-t, a legtöbb név ismerős lesz. Ez azonban külön megvalósítás: nincs bináris vagy forráskódszintű kompatibilitás, egy Visual Studio-bővítményt át kell ültetni, és újra össze kell állítani.

A régebbi VSSDK-ra épülő bővítményeknek (`AsyncPackage`, `.vsct` fájlok, MEF-alapú szerkesztőösszetevők) itt nincs közvetlen megfelelőjük.

## Nevek {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Ugyanaz |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Ugyanaz |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Ugyanaz; az eszköztárak is `MenuChild` elemeket használnak |
| `GroupPlacement` | `SeparatorBefore` és `Order`, vagy `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Ugyanaz, több kulccsal |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | `int` típusú eltolás |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Ugyanaz |
| `LanguageServerProvider` | Ugyanaz |
| `DebuggerVisualizerProvider` | Ugyanaz |

## Különbségek {#differences}

- **Szerkesztés:** a köteg közvetlenül a pillanatképet kapja meg: `batch.Replace(view.Document, range, text)`. Nincs `AsEditable(batch)`.
- **XAML:** az XAML-t karakterláncként adja át a `RemoteUserControl` osztálynak. Nem egy, az osztály nevét viselő beágyazott erőforrásból kerül elő.
- **Jegyzékfájl:** nincs `.vsixmanifest`. Az `.addin` fájlt az összeállítás hozza létre a kódjából.
- **Csomag:** `.vsix` helyett `.odaddin` fájl, amelyet a Marketplace helyett a GitHub Releases szolgáltatásban tesznek közzé.
- **Platformok:** az OpenDevelop macOS-en és Linuxon is fut. Kerülje a csak Windowson elérhető API-kat, vagy korlátozza a bővítményt az `ExtensionMetadata` `InstallationTargetOperatingSystems` tulajdonságával.
- **Nyelvi szolgáltatások:** nem minden érhető el, ami magához a Visual Studióhoz tartozik, például a Roslyn-munkaterületek.
