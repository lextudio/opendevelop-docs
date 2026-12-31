# Migrar da API da árvore de suplementos

Até a versão 5.9.8, os suplementos do OpenDevelop usavam a API herdada do SharpDevelop: um arquivo `.addin` escrito à mão que coloca classes como `AbstractMenuCommand` na árvore de suplementos. O OpenDevelop 6.0.0 a substitui por `OpenDevelop.Extensibility` e a torna obsoleta.

Obsoleto significa que essas classes ainda existem na 6.0.0 e que o compilador emite o aviso `OD0001` onde você as usa. Não comece um novo suplemento com elas e planeje migrar os existentes.

Alguns outros tipos antigos deixaram de existir. A 6.0.0 removeu 49 tipos públicos do assembly `ICSharpCode.SharpDevelop` que nem o OpenDevelop nem os seus próprios suplementos usavam, como um mecanismo NuGet sem uso e partes do antigo modelo de classes. Um suplemento que use um deles já não compila com a 6.0.0. Eles não têm substituto direto; procure a tarefa na tabela abaixo.

## O que substitui o quê {#what-replaces-what}

| API da árvore de suplementos | OpenDevelop.Extensibility |
|---|---|
| Um arquivo `.addin` escrito à mão | Classes `[Contribution]`; a compilação cria o arquivo |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` e `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) com `ClientContextKey` |
| `IDoozer` | Não há equivalente direto. `HostContribution` cobre alguns pontos de extensão do IDE, somente no processo. |
| Um comando que começa com o IDE | `RunAtStartup` no `CommandConfiguration` |
| Um painel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Um painel de opções | [Settings](settings.md), ou `OptionsPage` para uma página própria |

As classes de serviço estáticas também são obsoletas. `Extensibility` funciona nos dois modelos de hospedagem. O código que é executado no processo do IDE e não tem um `Extensibility` à mão pode usar os objetos de serviço de `SD`, que não são obsoletos.

| Classe estática | Em uma parte de extensão | No processo, sem `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Um `Setting`, lido por meio de `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` e os outros comandos de compilação | `Workspaces().BuildAsync`, `RebuildAsync` ou `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` ou `RunAsync` | `SD.Debugger` |

## Migrar em dois passos {#move-in-two-steps}

Você não precisa reescrever tudo de uma vez.

1. **Altere primeiro as contribuições.** Substitua o arquivo `.addin` e as classes de comando, e defina `RequiresInProcessHosting = true` no seu `ExtensionConfiguration`. A extensão continua sendo executada no processo do IDE, onde o código existente pode usar os serviços do IDE.
2. **Depois saia do processo do IDE.** Substitua as chamadas aos serviços do IDE por `Extensibility` e remova `RequiresInProcessHosting`. Pule este passo se você precisar de algo que só funciona no processo.

## O que observar {#what-to-watch-for}

- **Threads:** `ExecuteCommandAsync` é executado em um thread em segundo plano. Os comandos antigos eram executados no thread da interface. Comandos no processo que trabalham com os objetos do próprio IDE podem derivar de `MainThreadCommand`.
- **Atalhos do usuário:** um atalho que o usuário alterou pertence ao nome completo da classe do comando. Mantenha esse nome para manter o atalho.
- **Ids de itens:** se outros suplementos colocarem os itens deles ao lado dos seus, mantenha o id antigo com `ItemId`.
- **Identidade:** mantenha a identidade do manifesto antigo como primeiro argumento de `ExtensionMetadata`, para que os usuários recebam uma atualização e não um segundo suplemento.
- **Versões antigas do IDE:** o suplemento portado não funciona na 5.9.8 nem em versões anteriores. Deixe a sua última versão antiga disponível para esses usuários.
