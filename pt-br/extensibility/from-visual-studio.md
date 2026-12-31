# Vindo do Visual Studio

`OpenDevelop.Extensibility` segue o projeto do SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) da Microsoft. Se você conhece esse SDK, reconhecerá a maioria dos nomes. Ainda assim, é uma implementação separada: não há compatibilidade binária nem de código-fonte, e uma extensão do Visual Studio precisa ser portada e recompilada.

As extensões baseadas no antigo VSSDK (`AsyncPackage`, arquivos `.vsct`, componentes de editor MEF) não têm equivalente direto aqui.

## Nomes {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | O mesmo |
| `Command`, `CommandConfiguration`, `ToggleCommand` | O mesmo |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | O mesmo; as barras de ferramentas também usam `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` e `Order`, ou `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | O mesmo, com mais chaves |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Um deslocamento `int` |
| `Selection` | Um `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | O mesmo |
| `LanguageServerProvider` | O mesmo |
| `DebuggerVisualizerProvider` | O mesmo |

## Diferenças {#differences}

- **Edição:** um lote recebe o instantâneo diretamente: `batch.Replace(view.Document, range, text)`. Não existe `AsEditable(batch)`.
- **XAML:** você passa o XAML ao `RemoteUserControl` como uma string. Ele não é localizado por um recurso incorporado com o nome da classe.
- **Manifesto:** não há `.vsixmanifest`. A compilação cria o arquivo `.addin` a partir do seu código.
- **Pacote:** um arquivo `.odaddin` em vez de um `.vsix`, publicado no GitHub Releases em vez do Marketplace.
- **Plataformas:** o OpenDevelop também é executado no macOS e no Linux. Evite APIs exclusivas do Windows ou limite a extensão com `InstallationTargetOperatingSystems` no `ExtensionMetadata` dela.
- **Serviços de linguagem:** nem tudo o que pertence ao próprio Visual Studio, como os workspaces do Roslyn, está disponível.
