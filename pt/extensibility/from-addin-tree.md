# Migrar da API de árvore de AddIn

Até à versão 5.9.8, os suplementos do OpenDevelop utilizavam a API herdada do SharpDevelop: um ficheiro `.addin` escrito à mão que coloca classes como `AbstractMenuCommand` na árvore de AddIn. O OpenDevelop 6.0.0 substitui-a por `OpenDevelop.Extensibility` e marca-a como obsoleta.

Obsoleta significa que estas classes ainda existem na 6.0.0 e que o compilador comunica o aviso `OD0001` onde as utiliza. Não comece um novo suplemento com elas e planeie migrar os existentes.

Alguns outros tipos antigos desapareceram. A 6.0.0 removeu 49 tipos públicos da assemblagem `ICSharpCode.SharpDevelop` que nem o OpenDevelop nem os seus próprios suplementos utilizavam, como um motor NuGet não utilizado e partes do antigo modelo de classes. Um suplemento que utilize algum deles já não compila com a 6.0.0. Não têm substituto direto; procure a tarefa na tabela seguinte.

## O que substitui o quê {#what-replaces-what}

| API de árvore de AddIn | OpenDevelop.Extensibility |
|---|---|
| Um ficheiro `.addin` escrito à mão | Classes `[Contribution]`; a compilação cria o ficheiro |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` e `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) com `ClientContextKey` |
| `IDoozer` | Sem equivalente direto. `HostContribution` cobre alguns pontos de extensão do IDE, apenas no processo. |
| Um comando que arranca com o IDE | `RunAtStartup` na `CommandConfiguration` |
| Um painel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Um painel de opções | [Definições](settings.md), ou `OptionsPage` para uma página sua |

As classes estáticas de serviços também estão obsoletas. `Extensibility` funciona em ambos os modelos de alojamento. O código que é executado no processo do IDE e não tem `Extensibility` à mão pode utilizar os objetos de serviço de `SD`, que não estão obsoletos.

| Classe estática | Numa parte de extensão | No processo, sem `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Um `Setting`, lido através de `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` e os outros comandos de compilação | `Workspaces().BuildAsync`, `RebuildAsync` ou `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` ou `RunAsync` | `SD.Debugger` |

## Migrar em dois passos {#move-in-two-steps}

Não tem de reescrever tudo de uma vez.

1. **Mude primeiro as contribuições.** Substitua o ficheiro `.addin` e as classes de comando, e defina `RequiresInProcessHosting = true` na sua `ExtensionConfiguration`. A extensão continua então a ser executada no processo do IDE, onde o código existente pode utilizar os serviços do IDE.
2. **Depois saia do processo do IDE.** Substitua as chamadas a serviços do IDE por `Extensibility` e remova `RequiresInProcessHosting`. Ignore este passo se precisar de algo que só funciona no processo.

## O que ter em atenção {#what-to-watch-for}

- **Threads:** `ExecuteCommandAsync` é executado numa thread em segundo plano. Os comandos antigos eram executados na thread da interface. Os comandos no processo que trabalham com os objetos do próprio IDE podem derivar de `MainThreadCommand`.
- **Atalhos do utilizador:** um atalho que o utilizador tenha alterado pertence ao nome completo da classe do comando. Mantenha esse nome para manter o atalho.
- **Ids de itens:** se outros suplementos colocarem os seus itens junto aos seus, mantenha o id antigo com `ItemId`.
- **Identidade:** mantenha a identidade do manifesto antigo como primeiro argumento de `ExtensionMetadata`, para que os utilizadores recebam uma atualização e não um segundo suplemento.
- **Versões mais antigas do IDE:** o suplemento migrado não funciona na 5.9.8 nem em versões anteriores. Deixe a sua última versão antiga disponível para esses utilizadores.
