# Como funcionam as extensões

Cinco ideias explicam a maior parte da API.

## 1. As contribuições são declaradas, não registadas {#1-contributions-are-declared-not-registered}

Uma extensão é composta por classes e propriedades estáticas marcadas com `[Contribution]`: comandos, janelas de ferramentas, definições e assim por diante. Exatamente uma classe deriva de `Extension` e descreve a extensão como um todo:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

O primeiro argumento é a identidade da extensão. Mantenha-a igual em todas as versões, porque o OpenDevelop utiliza-a para reconhecer atualizações.

A compilação lê as configurações e escreve-as no manifesto `.addin`. O OpenDevelop pode, por isso, mostrar os seus itens de menu sem carregar o seu código. Isto tem uma consequência: uma configuração é avaliada em tempo de compilação, pelo que não pode depender de nada que só se saiba em tempo de execução.

## 2. Uma extensão é executada no seu próprio processo {#2-an-extension-runs-in-its-own-process}

Por predefinição, o OpenDevelop arranca a sua extensão num processo separado, quando uma das contribuições é utilizada pela primeira vez. Se a extensão falhar, o IDE continua a funcionar.

Defina `RequiresInProcessHosting = true` na `ExtensionConfiguration` apenas se precisar de algo que só funciona no processo do IDE, como um tipo de projeto ou uma vista de designer. Nesse caso, abdica dessa proteção.

A API é a mesma em ambos os casos.

## 3. Tudo é assíncrono {#3-everything-is-asynchronous}

Cada chamada ao IDE devolve uma `Task` e recebe um `CancellationToken` como último parâmetro. O seu código é executado numa thread em segundo plano e nunca na thread da interface do IDE.

- Passe adiante o token que lhe foi dado.
- Não bloqueie com `.Result` ou `.Wait()`.

## 4. Obtém instantâneos e altera as coisas em lotes {#4-you-get-snapshots-and-you-change-things-in-batches}

A API nunca lhe dá um objeto vivo do IDE. Lê um *instantâneo*, uma cópia imutável de um documento ou de um projeto num dado momento. Para alterar alguma coisa, envia um *lote* que se refere ao instantâneo:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Se o utilizador escreveu algo depois de ter obtido o instantâneo, o lote falha por inteiro e não altera nada. Verifique `response.Succeeded`, obtenha um novo instantâneo e tente de novo, se fizer sentido.

## 5. As restrições são dados {#5-constraints-are-data}

`EnabledWhen` e `VisibleWhen` decidem quando um comando está disponível. São descrições que o próprio IDE avalia, não é código seu, pelo que a sua extensão não precisa de estar carregada:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combine as restrições com `&`, `|` e `!`. `ClientContextKey` apresenta os valores que pode testar.

## As áreas da API {#the-areas-of-the-api}

Dentro de uma contribuição, `Extensibility` dá acesso a estas áreas:

| Área | Utilize-a para |
|---|---|
| `Shell()` | Perguntas, caixas de diálogo, seletores de ficheiros, progresso, área de transferência, janelas de ferramentas |
| `Documents()` | Abrir, guardar e fechar ficheiros, e eventos de documentos |
| `Editor()` | O texto, a seleção e as opções dos editores abertos, e edições |
| `Workspaces()` | [A solução e os respetivos projetos](projects.md) |
| `Views()` | Canais do painel Saída |
| `Languages()` | Diagnósticos e servidores de linguagem |
| `Settings()` | Ler e escrever definições |
| `Configuration()` | Dados que a sua extensão armazena para si própria |

## Os seus próprios serviços {#your-own-services}

Substitua `InitializeServices` na classe `Extension` para registar serviços. As contribuições recebem-nos através dos respetivos construtores:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versões {#versions}

A API tem uma versão própria, a *versão do contrato*, que é independente da versão do OpenDevelop. Uma nova versão secundária apenas acrescenta à API. Uma nova versão principal pode remover ou alterar partes dela. Uma extensão é executada em todos os OpenDevelop com a mesma versão principal e, pelo menos, a versão secundária com que foi compilada. Caso contrário, o OpenDevelop desativa-a e explica porquê ao utilizador. Por isso, compile com o OpenDevelop mais antigo que quer suportar.

Esta promessa não abrange:

- a [API experimental](#experimental-api) abaixo
- as próprias classes do IDE, como aquela que um `HostContribution` indica. São para extensões com `RequiresInProcessHosting` e podem mudar em todas as versões do OpenDevelop.
- nomes que escreve como texto: os caminhos de `CommandPlacement.AtPath` e recursos de imagem como `Icons.16x16.FindIcon`. Utilize `CommandPlacement.KnownPlacements` e `ImageMoniker.KnownValues` sempre que puder.

### API experimental {#experimental-api}

Alguns tipos e membros não têm qualquer promessa de compatibilidade. O compilador comunica um erro quando os utiliza, e a [referência da API](../../extensibility/reference/README.md) apresenta-os com a marca **Experimental**:

| Erro | O que marca |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, que adiciona designers visuais. Só os designers do próprio OpenDevelop o utilizam, porque a sua forma ainda muda. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` e alguns outros membros, que o próprio IDE implementa e chama. As extensões não precisam deles. |
| `ODEXT003` | API própria do OpenDevelop, para a qual o VisualStudio.Extensibility não tem nada equivalente. A sua forma ainda não está definida. |

Podem mudar ou desaparecer em qualquer versão, incluindo as secundárias. Se quiser distribuir um designer, [abra uma issue](https://github.com/lextudio/OpenDevelop/issues) e diga-nos o que precisa.
