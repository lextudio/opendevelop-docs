# Primeiros passos

Este guia cria uma extensão com um comando, executa-a e indica para onde ir a seguir.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Escrever um suplemento simples](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Antes de começar {#before-you-start}

Precisa de:

- OpenDevelop 6.0.0 ou posterior, que contém a API e as ferramentas de compilação para ela;
- o SDK .NET 11.

Não precisa do código-fonte do OpenDevelop.

## Criar o projeto {#create-the-project}

No OpenDevelop, escolha **Ficheiro > Novo > Solução** e selecione o modelo **OpenDevelop Extension**. Cria três ficheiros:

| Ficheiro | Finalidade |
|---|---|
| O ficheiro de projeto | Define `OpenDevelopUseExtensibility` e encontra o OpenDevelop instalado com o qual compilar |
| `ExtensionEntryPoint.cs` | Indica o nome da extensão, a sua versão e o seu editor |
| `HelloCommand.cs` | Um comando no menu **Ferramentas** |

Também pode começar a partir de uma cópia do exemplo [HelloCommand](../../extensibility/samples/HelloCommand). Os exemplos mantêm as definições de projeto partilhadas em [Directory.Build.props](../../extensibility/samples/Directory.Build.props), por isso copie também esse ficheiro.

## Ver o comando {#look-at-the-command}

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

- `[Contribution]` informa a compilação de que esta classe acrescenta algo ao IDE.
- `CommandConfiguration` diz como se chama o comando e onde aparece.
- `ExecuteCommandAsync` é executado quando o utilizador escolhe o comando.
- `Extensibility` é o caminho para todas as partes da API. `Shell()` é uma das suas áreas.

Não há manifesto para escrever. A compilação cria o ficheiro `.addin` a partir das suas classes `[Contribution]`.

## Executar e depurar {#run-and-debug-it}

Prima **F5** no OpenDevelop. Arranca um segundo OpenDevelop com a sua extensão carregada e uma configuração própria, pelo que as suas definições normais não são afetadas. Escolha **Ferramentas > Say Hello**; o comando do modelo tem um nome semelhante.

Sem o IDE, compile o projeto e arranque o OpenDevelop com a pasta de saída:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Utilize o caminho do seu próprio OpenDevelop em Windows e Linux.

## Se algo não funcionar {#if-something-does-not-work}

| Sintoma | Causa |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | O OpenDevelop não está na localização predefinida. Defina `OPENDEVELOP_APP_PATH` com o respetivo executável. |
| A compilação encontra o OpenDevelop, mas não o `OpenDevelop.Extensibility` | Esse OpenDevelop é demasiado antigo. Instale a versão 6.0.0 ou posterior. |
| O comando não aparece no menu | A classe não tem o atributo `[Contribution]`, ou a sua configuração não tem nenhuma colocação. |

## A seguir {#next}

Leia [Como funcionam as extensões](concepts.md) e depois o guia da parte de que precisa.
