# Visual Studio'dan gelenler için

`OpenDevelop.Extensibility`, Microsoft'un [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) SDK'sının tasarımını izler. Bu SDK'yı biliyorsanız adların çoğunu tanırsınız. Yine de ayrı bir uygulamadır: ikili veya kaynak uyumluluğu yoktur ve bir Visual Studio uzantısının taşınıp yeniden derlenmesi gerekir.

Eski VSSDK'ya (`AsyncPackage`, `.vsct` dosyaları, MEF düzenleyici bileşenleri) dayanan uzantıların burada doğrudan bir karşılığı yoktur.

## Adlar {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Aynı |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Aynı |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Aynı; araç çubukları da `MenuChild` kullanır |
| `GroupPlacement` | `SeparatorBefore` ve `Order` veya `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Aynı, daha fazla anahtarla |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Bir `int` uzaklığı |
| `Selection` | Bir `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Aynı |
| `LanguageServerProvider` | Aynı |
| `DebuggerVisualizerProvider` | Aynı |

## Farklar {#differences}

- **Düzenleme:** bir toplu iş anlık görüntüyü doğrudan alır: `batch.Replace(view.Document, range, text)`. `AsEditable(batch)` yoktur.
- **XAML:** XAML'yi `RemoteUserControl` öğesine dize olarak verirsiniz. Sınıfın adını taşıyan gömülü bir kaynak aracılığıyla bulunmaz.
- **Bildirim:** `.vsixmanifest` yoktur. Derleme, `.addin` dosyasını kodunuzdan oluşturur.
- **Paket:** `.vsix` yerine, Marketplace yerine GitHub Releases üzerinde yayımlanan bir `.odaddin` dosyası.
- **Platformlar:** OpenDevelop macOS ve Linux'ta da çalışır. Yalnızca Windows'a özgü API'lerden kaçının veya `ExtensionMetadata` içindeki `InstallationTargetOperatingSystems` ile eklentiyi sınırlayın.
- **Dil hizmetleri:** Roslyn çalışma alanları gibi Visual Studio'nun kendisine ait her şey kullanılabilir değildir.
