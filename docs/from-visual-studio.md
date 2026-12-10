# Coming from Visual Studio

`OpenDevelop.Extensibility` follows the design of Microsoft's
[VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) SDK. If you
know that SDK, you will recognize most names. It is still a separate implementation: there is no binary or source
compatibility, and a Visual Studio extension has to be ported and rebuilt.

Extensions based on the older VSSDK (`AsyncPackage`, `.vsct` files, MEF editor components) have no direct counterpart here.

## Names

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | The same |
| `Command`, `CommandConfiguration`, `ToggleCommand` | The same |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | The same; toolbars use `MenuChild` too |
| `GroupPlacement` | `SeparatorBefore` and `Order`, or `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | The same, with more keys |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | An `int` offset |
| `Selection` | A `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | The same |
| `LanguageServerProvider` | The same |
| `DebuggerVisualizerProvider` | The same |

[vs-extensibility-apigap](https://github.com/lextudio/vs-extensibility-apigap) compares the two APIs entry by entry.

## Differences

- **Editing:** a batch takes the snapshot directly: `batch.Replace(view.Document, range, text)`. There is no
  `AsEditable(batch)`.
- **XAML:** you pass the XAML to `RemoteUserControl` as a string. It is not found through an embedded resource with the name
  of the class.
- **Manifest:** there is no `.vsixmanifest`. The build creates the `.addin` file from your code.
- **Package:** an `.odaddin` file instead of a `.vsix`, published on GitHub Releases instead of the Marketplace.
- **Platforms:** OpenDevelop also runs on macOS and Linux. Avoid Windows-only APIs, or limit the extension with
  `InstallationTargetOperatingSystems` in its `ExtensionMetadata`.
- **Language services:** not everything that belongs to Visual Studio itself, such as Roslyn workspaces, is available.
