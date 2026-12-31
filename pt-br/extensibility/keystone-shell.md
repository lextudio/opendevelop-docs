# Keystone Shell: produtos construídos sobre o host do OpenDevelop {#keystone-shell-products-built-on-the-opendevelop-host}

O Keystone Shell é um experimento que reduz o OpenDevelop a produtos independentes. Um produto é a janela do OpenDevelop e o carregador de suplementos, com nome e ícone próprios, apenas as partes do IDE de que precisa e uma ou mais extensões. O Visual Studio teve a mesma ideia no seu shell isolado. "Keystone Shell" é um codinome, assim como o próprio Keystone.

Esta página explica como ele funciona e por quê. Ela não diz como criar um produto, porque ainda não há um SDK para isso.

::: warning Situação
O padrão é um rascunho e é experimental durante a série 6.x. Existem três produtos ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) e [OpenProbe](../tools/openprobe.md)), e eu os compilei e testei apenas localmente no macOS com Apple silicon. Nada está disponível para download, e o Windows e o Linux não foram testados.
:::

## A ideia {#the-idea}

Parte do que o OpenDevelop faz é útil sem um IDE em volta: gerenciar contêineres, ler uma biblioteca compilada, criar o perfil de um programa. Em vez de escrever um segundo aplicativo para cada uma dessas tarefas, a extensão que faz o trabalho é a mesma que o IDE carrega. O produto acrescenta apenas um nome, um ícone e uma lista.

Quatro regras decorrem disso:

- **Uma extensão, duas casas.** Um produto não contém código de funcionalidade. As funcionalidades dele ficam em extensões que também são carregadas no IDE sem alterações, e uma extensão nunca pergunta em qual produto está sendo executada. Ela pergunta se um recurso está presente.
- **Somente Keystone.** As extensões em um produto usam apenas a [API Keystone](concepts.md). O antigo sistema de suplementos expõe os detalhes internos do host, e um padrão construído sobre ele os congelaria.
- **Partes opcionais.** Um produto mostra as janelas do host que ele lista e nada mais. Uma parte que um host posterior adicionar fica desativada nos produtos existentes, então atualizar o host nunca acrescenta um menu a eles.
- **Nenhum estado compartilhado.** Um produto tem a própria pasta de configurações, a própria identidade de instância única, a própria pasta temporária e o próprio identificador de pacote no macOS. Ele nunca lê nem grava as configurações do OpenDevelop, portanto os dois podem ser executados lado a lado.

## O que é um produto {#what-a-product-is}

Um produto é uma pasta com um arquivo `product.json` na raiz do aplicativo. O host o lê antes de qualquer outra coisa, inclusive a tela de abertura. Sem ele, o host é o OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` é um nome em DNS reverso. A pasta de configurações, a identidade de instância única e o identificador de pacote derivam dele, por isso ele nunca muda.
- `name`, `version`, `publisher` e `icon` são usados na barra de título, no menu do macOS, nas caixas de mensagem e na caixa Sobre. Não há um nome reserva: um produto sem nome não compila.
- `extensions` lista exatamente as extensões que são carregadas. Qualquer outra coisa na pasta é ignorada.
- `workspace` é o maior workspace que o produto pode abrir: `none`, `folder` ou `solution`. O host ainda não aceita `solution`.
- `updates` é opcional. Sem ele, o produto nunca verifica atualizações e nunca usa o feed do OpenDevelop.

## Partes {#parts}

Uma parte é um pedaço nomeado das janelas do próprio host. Um produto nomeia partes, nunca caminhos de menu ou nomes de classes, de modo que o host pode mover livremente os menus e painéis. A primeira versão tem estas:

| Parte | O que adiciona |
|---|---|
| (sempre) | A janela, a barra de status e os menus Arquivo > Sair, Exibir, Janelas e Ajuda > Sobre |
| `options` | Ferramentas > Opções |
| `themes` | A escolha do tema. Sem ela, o produto segue o sistema |
| `terminal` | O painel Terminal |
| `output` | O painel Saída |
| `editor` | Documentos de texto e os menus Editar, Formatar e Pesquisar |
| `folders` | Abrir pasta, a Exibição de Pastas e a Confiança do Workspace. Precisa de `editor` |
| `decompiler` | O navegador de assemblies e o descompilador do suplemento ILSpy, com os itens de menu do próprio ILSpy. Precisa de `editor` |

`properties`, `errors`, `projects` e `debugger` também são nomeados no padrão, mas o host ainda não os implementa. Um nome que o host não conhece interrompe a inicialização com uma mensagem.

Um menu sem itens não é mostrado. Um menu ao qual uma extensão listada adiciona itens é mostrado, mesmo quando é um menu do host que o produto não teria de outra forma, como Análise no OpenProbe.

## O que o host carrega {#what-the-host-loads}

O host carrega apenas os suplementos por trás das partes listadas e das extensões listadas. Os três suplementos que pertencem ao próprio host são filtrados por parte. O que uma extensão adiciona é problema dela.

Uma extensão pode depender de um suplemento que pertence a uma parte que o produto deixa de fora. O Profiler, por exemplo, depende do suplemento de testes de unidade para o comando **Profile Selected Tests**. O host então carrega a extensão sem esse suplemento e omite as referências a ele. Isso é chamado de dependência dispensada. Os comandos que precisam da parte ausente têm de ser ocultados.

## Solicitar uma parte {#asking-for-a-part}

Uma extensão que usa uma parte ausente recebe uma `ExtensibilityUnavailableException` que nomeia a parte. Nunca há um silêncio em que nada acontece. Para ocultar um comando em um produto que não tem uma parte, use a restrição de ativação:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Ela lê o valor de contexto `Shell.AbsentParts`, que lista as partes que um produto deixa de fora. No IDE, todas as partes estão presentes, portanto o comando aparece como antes. `ShellPart` é uma API do próprio OpenDevelop, sem equivalente no modelo de extensibilidade do Visual Studio, por isso é experimental e tem o diagnóstico `ODEXT003`.

## Por que eles são grandes {#why-they-are-big}

Um produto criado até agora tem de 180 a 200 MB descompactado e cerca de 50 MB compactado. Cerca de 24 MB disso são o runtime do .NET que o produto carrega. O próprio OpenDevelop tem 922 MB.

| Aplicativo | Partes | Descompactado | Compactado |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` e o Profiler | 180 MB | 48 MB |

Estas são compilações para macOS com Apple silicon a partir de um build Debug do host. A maior parte da economia vem do que nunca é carregado: o .NET carrega um assembly somente quando um método que o usa é compilado, de modo que um host sem projetos não precisa de Roslyn, MSBuild nem NuGet, desde que nenhum caminho de inicialização os toque. Nada dentro de um assembly é removido por corte. O host encontra tipos pelo nome a partir de manifestos e XAML, portanto o IL linker e o Native AOT não se aplicam.

## O que não está pronto {#what-is-not-done}

- Windows e Linux. O script de empacotamento foi escrito para eles e não foi executado neles.
- Um SDK para produtos: um tipo de projeto com verificações de compilação, F5, empacotamento e uma verificação de conformidade. Hoje, um produto é empacotado com um script do repositório do OpenDevelop.
- As partes que são apenas nomeadas no padrão.
- Nenhum lançamento compila um produto, e o esquema não está congelado. Ele será congelado depois que um segundo produto, diferente, tiver sido construído sobre ele.

## Consulte também {#see-also}

- [Como as extensões funcionam](concepts.md)
- [Ferramentas independentes](../tools/README.md): o que os três produtos fazem.
- A nota de projeto [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) no repositório do OpenDevelop, que é o texto oficial.
