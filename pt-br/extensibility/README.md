# Extensibilidade

Documentação e exemplos de `OpenDevelop.Extensibility`, a API para escrever suplementos para o [OpenDevelop](https://github.com/lextudio/OpenDevelop).

A API é totalmente assíncrona e, por padrão, uma extensão é executada no próprio processo, portanto não pode travar nem derrubar o IDE. O projeto dela segue o modelo VisualStudio.Extensibility da Microsoft, mas é uma API separada: [Vindo do Visual Studio](from-visual-studio.md) explica as diferenças.

A API está disponível a partir do OpenDevelop 6.0.0. Essa versão também torna obsoleta a API da árvore de suplementos herdada do SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` e outros). Se você tiver um suplemento desse tipo, leia [Migrar da API da árvore de suplementos](from-addin-tree.md).

## Guias {#guides}

### Tutorial {#tutorial}

- [Primeiros passos](getting-started.md): crie, execute e depure a sua primeira extensão.

### Guias de instruções {#how-to-guides}

- [Comandos](commands.md): menus, barras de ferramentas, atalhos e contexto.
- [A solução e seus projetos](projects.md): ler e alterar a solução, compilar e executar.
- [Editor e documentos](editor.md): ler e alterar texto.
- [Janelas de ferramentas e caixas de diálogo](tool-windows.md): mostrar a sua própria interface de usuário.
- [Configurações](settings.md): opções que o OpenDevelop armazena e mostra para você.
- [Empacotar e publicar](publishing.md): lançar um pacote `.odaddin`.
- [Migrar da API da árvore de suplementos](from-addin-tree.md): portar um suplemento existente do SharpDevelop ou do OpenDevelop.
- [Vindo do Visual Studio](from-visual-studio.md): nomes e diferenças.

### Explicação {#explanation}

- [Como as extensões funcionam](concepts.md): contribuições, processos, instantâneos e restrições.

### Referência {#reference}

A [referência da API](../../extensibility/reference/README.md) lista todos os tipos públicos. Ela também cobre áreas que ainda não têm guia, como servidores de linguagem, visualizadores do depurador, margens do editor, CodeLens, editores personalizados e consultas de projeto.

## Exemplos {#samples}

| Exemplo | Mostra |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Um comando no menu Ferramentas, um prompt e uma configuração |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Editar o documento ativo, um atalho e uma restrição de habilitação |
| [WordCount](../../extensibility/samples/WordCount) | Uma janela de ferramentas com um contexto de dados e um botão |

Compile-os com base em um OpenDevelop instalado com o SDK do .NET 11:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Se o OpenDevelop não estiver no local padrão, defina primeiro `OPENDEVELOP_APP_PATH` com o executável dele.
