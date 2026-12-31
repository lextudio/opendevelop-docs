# Extensibilidade

Documentação e exemplos do `OpenDevelop.Extensibility`, a API para escrever suplementos para o [OpenDevelop](https://github.com/lextudio/OpenDevelop).

A API é totalmente assíncrona e, por predefinição, uma extensão é executada no seu próprio processo, pelo que não pode bloquear nem fazer falhar o IDE. O desenho segue o modelo VisualStudio.Extensibility da Microsoft, mas é uma API separada: [Para quem vem do Visual Studio](from-visual-studio.md) explica as diferenças.

A API está disponível a partir do OpenDevelop 6.0.0. Essa versão também marca como obsoleta a API de árvore de AddIn herdada do SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` e outras). Se tiver um suplemento desses, leia [Migrar da API de árvore de AddIn](from-addin-tree.md).

## Guias {#guides}

### Tutorial {#tutorial}

- [Primeiros passos](getting-started.md): crie, execute e depure a sua primeira extensão.

### Guias práticos {#how-to-guides}

- [Comandos](commands.md): menus, barras de ferramentas, atalhos e contexto.
- [A solução e os respetivos projetos](projects.md): ler e alterar a solução, compilar e executar.
- [Editor e documentos](editor.md): ler e alterar texto.
- [Janelas de ferramentas e caixas de diálogo](tool-windows.md): mostrar a sua própria interface.
- [Definições](settings.md): opções que o OpenDevelop armazena e mostra por si.
- [Empacotar e publicar](publishing.md): publicar um pacote `.odaddin`.
- [Migrar da API de árvore de AddIn](from-addin-tree.md): migrar um suplemento existente do SharpDevelop ou do OpenDevelop.
- [Para quem vem do Visual Studio](from-visual-studio.md): nomes e diferenças.

### Explicação {#explanation}

- [Como funcionam as extensões](concepts.md): contribuições, processos, instantâneos e restrições.

### Referência {#reference}

A [referência da API](../../extensibility/reference/README.md) apresenta todos os tipos públicos. Também abrange áreas que ainda não têm guia, como servidores de linguagem, visualizadores do depurador, margens do editor, code lenses, editores personalizados e consultas de projetos.

## Exemplos {#samples}

| Exemplo | O que mostra |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Um comando no menu Ferramentas, uma pergunta e uma definição |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Editar o documento ativo, um atalho e uma restrição de ativação |
| [WordCount](../../extensibility/samples/WordCount) | Uma janela de ferramentas com um contexto de dados e um botão |

Compile-os contra um OpenDevelop instalado com o SDK .NET 11:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Se o OpenDevelop não estiver na localização predefinida, defina primeiro `OPENDEVELOP_APP_PATH` com o respetivo executável.
