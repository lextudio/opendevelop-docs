# Como as extensões funcionam

Cinco ideias explicam a maior parte da API.

## 1. As contribuições são declaradas, não registradas {#1-contributions-are-declared-not-registered}

Uma extensão consiste em classes e propriedades estáticas marcadas com `[Contribution]`: comandos, janelas de ferramentas, configurações e assim por diante. Exatamente uma classe deriva de `Extension` e descreve a extensão como um todo:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

O primeiro argumento é a identidade da extensão. Mantenha-a igual em todas as versões, porque o OpenDevelop a usa para reconhecer atualizações.

A compilação lê as configurações e as grava no manifesto `.addin`. Assim, o OpenDevelop pode mostrar os seus itens de menu sem carregar o seu código. Isso tem uma consequência: uma configuração é avaliada em tempo de compilação, portanto não pode depender de nada que só seja conhecido em tempo de execução.

## 2. Uma extensão é executada no próprio processo {#2-an-extension-runs-in-its-own-process}

Por padrão, o OpenDevelop inicia a sua extensão em um processo separado, quando uma das contribuições dela é usada pela primeira vez. Se a extensão falhar, o IDE continua em execução.

Defina `RequiresInProcessHosting = true` no `ExtensionConfiguration` somente se você precisar de algo que funcione apenas no processo do IDE, como um tipo de projeto ou uma exibição de designer. Nesse caso, você abre mão dessa proteção.

A API é a mesma nos dois casos.

## 3. Tudo é assíncrono {#3-everything-is-asynchronous}

Toda chamada ao IDE retorna um `Task` e recebe um `CancellationToken` como último parâmetro. O seu código é executado em um thread em segundo plano e nunca no thread da interface do IDE.

- Repasse o token que você recebeu.
- Não bloqueie com `.Result` nem com `.Wait()`.

## 4. Você recebe instantâneos e altera as coisas em lotes {#4-you-get-snapshots-and-you-change-things-in-batches}

A API nunca fornece um objeto vivo do IDE. Você lê um *instantâneo* (snapshot), uma cópia imutável de um documento ou de um projeto em um determinado momento. Para alterar algo, você envia um *lote* que se refere ao instantâneo:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Se o usuário digitar algo depois que você tiver obtido o instantâneo, o lote falha por inteiro e não altera nada. Verifique `response.Succeeded`, obtenha um novo instantâneo e tente de novo, se isso fizer sentido.

## 5. As restrições são dados {#5-constraints-are-data}

`EnabledWhen` e `VisibleWhen` decidem quando um comando está disponível. São descrições que o próprio IDE avalia, não código seu, portanto a sua extensão não precisa estar carregada:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combine restrições com `&`, `|` e `!`. `ClientContextKey` lista os valores que você pode testar.

## As áreas da API {#the-areas-of-the-api}

Dentro de uma contribuição, `Extensibility` leva a estas áreas:

| Área | Use-a para |
|---|---|
| `Shell()` | Perguntas, caixas de diálogo, seletores de arquivo, progresso, a área de transferência, janelas de ferramentas |
| `Documents()` | Abrir, salvar e fechar arquivos, e eventos de documento |
| `Editor()` | O texto, a seleção e as opções de editores abertos, e edições |
| `Workspaces()` | [A solução e seus projetos](projects.md) |
| `Views()` | Canais do painel Saída |
| `Languages()` | Diagnósticos e servidores de linguagem |
| `Settings()` | Ler e gravar configurações |
| `Configuration()` | Dados que a sua extensão armazena para si mesma |

## Seus próprios serviços {#your-own-services}

Substitua `InitializeServices` na classe `Extension` para registrar serviços. As contribuições os recebem por meio dos construtores:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versões {#versions}

A API tem uma versão própria, a *versão do contrato*, que é independente da versão do OpenDevelop. Uma nova versão secundária apenas acrescenta à API. Uma nova versão principal pode remover ou alterar partes dela. Uma extensão é executada em todo OpenDevelop com a mesma versão principal e pelo menos a versão secundária com a qual foi compilada. Caso contrário, o OpenDevelop a desabilita e informa o usuário do motivo. Portanto, compile com base no OpenDevelop mais antigo que você quer oferecer suporte.

Essa promessa não abrange:

- a [API experimental](#experimental-api) abaixo
- as classes do próprio IDE, como a que um `HostContribution` nomeia. Elas se destinam a extensões com `RequiresInProcessHosting` e podem mudar em qualquer versão do OpenDevelop.
- nomes que você escreve como texto: os caminhos de `CommandPlacement.AtPath` e recursos de imagem como `Icons.16x16.FindIcon`. Use `CommandPlacement.KnownPlacements` e `ImageMoniker.KnownValues` sempre que puder.

### API experimental {#experimental-api}

Alguns tipos e membros não têm nenhuma promessa de compatibilidade. O compilador relata um erro quando você os usa, e a [referência da API](../../extensibility/reference/README.md) os lista com a marca **Experimental**:

| Erro | O que ele marca |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, que adiciona designers visuais. Somente os designers do próprio OpenDevelop o usam, porque o formato dele ainda muda. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` e alguns outros membros, que o próprio IDE implementa e chama. As extensões não precisam deles. |
| `ODEXT003` | API do próprio OpenDevelop, para a qual o VisualStudio.Extensibility não tem nada semelhante. O formato dela ainda não está definido. |

Eles podem mudar ou desaparecer em qualquer versão, inclusive as secundárias. Se você quiser lançar um designer, [abra uma issue](https://github.com/lextudio/OpenDevelop/issues) e conte-nos o que você precisa.
