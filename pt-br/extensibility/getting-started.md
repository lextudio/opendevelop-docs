# Primeiros passos

Este guia cria uma extensão com um comando, a executa e mostra para onde ir a seguir.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Escreva um suplemento simples](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Antes de começar {#before-you-start}

Você precisa de:

- OpenDevelop 6.0.0 ou mais recente, que contém a API e as ferramentas de compilação para ela;
- o SDK do .NET 11.

Você não precisa do código-fonte do OpenDevelop.

## Criar o projeto {#create-the-project}

No OpenDevelop, escolha **Arquivo > Novo > Solução** e selecione o modelo **OpenDevelop Extension**. Ele cria três arquivos:

| Arquivo | Finalidade |
|---|---|
| O arquivo de projeto | Define `OpenDevelopUseExtensibility` e localiza o OpenDevelop instalado para compilar com base nele |
| `ExtensionEntryPoint.cs` | Dá nome à extensão, à versão e ao fornecedor |
| `HelloCommand.cs` | Um comando no menu **Ferramentas** |

Você também pode começar de uma cópia do exemplo [HelloCommand](../../extensibility/samples/HelloCommand). Os exemplos mantêm as configurações de projeto compartilhadas em [Directory.Build.props](../../extensibility/samples/Directory.Build.props), então copie esse arquivo também.

## Examinar o comando {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` informa à compilação que esta classe adiciona algo ao IDE.
- `CommandConfiguration` diz como o comando se chama e onde ele aparece.
- `ExecuteCommandAsync` é executado quando o usuário escolhe o comando.
- `Extensibility` é o caminho para todas as partes da API. `Shell()` é uma de suas áreas.

Não há manifesto para escrever. A compilação cria o arquivo `.addin` a partir das suas classes `[Contribution]`.

## Executar e depurar {#run-and-debug-it}

Pressione **F5** no OpenDevelop. Um segundo OpenDevelop é iniciado com a sua extensão carregada e com uma configuração própria, de modo que as suas configurações normais não são afetadas. Escolha **Ferramentas > Say Hello**; o comando do modelo tem um nome parecido.

Sem o IDE, compile o projeto e inicie o OpenDevelop com a pasta de saída:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Use o caminho do seu próprio OpenDevelop no Windows e no Linux.

## Se algo não funcionar {#if-something-does-not-work}

| Sintoma | Causa |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | O OpenDevelop não está no local padrão. Defina `OPENDEVELOP_APP_PATH` com o executável dele. |
| A compilação encontra o OpenDevelop, mas não `OpenDevelop.Extensibility` | Esse OpenDevelop é antigo demais. Instale a 6.0.0 ou mais recente. |
| O comando não aparece no menu | A classe não tem o atributo `[Contribution]`, ou a configuração dela não tem posicionamento. |

## A seguir {#next}

Leia [Como as extensões funcionam](concepts.md) e depois o guia da parte de que você precisa.
