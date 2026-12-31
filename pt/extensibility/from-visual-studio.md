# Para quem vem do Visual Studio

O `OpenDevelop.Extensibility` segue o desenho do SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) da Microsoft. Se conhece esse SDK, reconhecerá a maioria dos nomes. Continua a ser uma implementação separada: não há compatibilidade binária nem de código-fonte, e uma extensão do Visual Studio tem de ser migrada e recompilada.

As extensões baseadas no VSSDK mais antigo (`AsyncPackage`, ficheiros `.vsct`, componentes de editor MEF) não têm equivalente direto aqui.

## Nomes {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Os mesmos |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Os mesmos |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Os mesmos; as barras de ferramentas também utilizam `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` e `Order`, ou `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Os mesmos, com mais chaves |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Um deslocamento `int` |
| `Selection` | Um `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Os mesmos |
| `LanguageServerProvider` | O mesmo |
| `DebuggerVisualizerProvider` | O mesmo |

## Diferenças {#differences}

- **Edição:** um lote recebe diretamente o instantâneo: `batch.Replace(view.Document, range, text)`. Não existe `AsEditable(batch)`.
- **XAML:** passa o XAML ao `RemoteUserControl` como uma cadeia de carateres. Não é procurado através de um recurso incorporado com o nome da classe.
- **Manifesto:** não há `.vsixmanifest`. A compilação cria o ficheiro `.addin` a partir do seu código.
- **Pacote:** um ficheiro `.odaddin` em vez de um `.vsix`, publicado nas GitHub Releases em vez do Marketplace.
- **Plataformas:** o OpenDevelop também funciona em macOS e Linux. Evite APIs exclusivas do Windows, ou limite a extensão com `InstallationTargetOperatingSystems` no respetivo `ExtensionMetadata`.
- **Serviços de linguagem:** nem tudo o que pertence ao próprio Visual Studio, como as áreas de trabalho do Roslyn, está disponível.
