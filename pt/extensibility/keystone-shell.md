# Keystone Shell: produtos construídos sobre o anfitrião do OpenDevelop {#keystone-shell-products-built-on-the-opendevelop-host}

O Keystone Shell é uma experiência que reduz o OpenDevelop a produtos autónomos. Um produto é a janela e o carregador de suplementos do OpenDevelop, com nome e ícone próprios, apenas as partes do IDE de que precisa e uma ou mais extensões. O Visual Studio tinha a mesma ideia no seu shell isolado. "Keystone Shell" é um nome de código, tal como o próprio Keystone.

Esta página explica como funciona e porquê. Não diz como construir um produto, porque ainda não existe um SDK para isso.

::: warning Estado
A norma é um rascunho e é experimental durante a 6.x. Existem três produtos ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) e [OpenProbe](../tools/openprobe.md)), e só os construí e experimentei localmente em macOS com Apple silicon. Não há nada para transferir, e o Windows e o Linux não foram experimentados.
:::

## A ideia {#the-idea}

Parte do que o OpenDevelop faz é útil sem um IDE à volta: gerir contentores, ler uma biblioteca compilada, traçar o perfil de um programa. Em vez de escrever uma segunda aplicação para cada um, a extensão que faz o trabalho é a mesma que o IDE carrega. O produto acrescenta apenas um nome, um ícone e uma lista.

Daí decorrem quatro regras:

- **Uma extensão, duas casas.** Um produto não contém código de funcionalidades. As suas funcionalidades estão em extensões que também se carregam no IDE sem alterações, e uma extensão nunca pergunta em que produto está a ser executada. Pergunta se existe uma determinada capacidade.
- **Apenas Keystone.** As extensões num produto utilizam apenas a [API Keystone](concepts.md). O sistema de suplementos antigo expõe o interior do anfitrião, e uma norma construída sobre ele iria congelá-lo.
- **Partes opcionais.** Um produto mostra as janelas do anfitrião que indica e mais nada. Uma parte que um anfitrião posterior acrescente fica desligada nos produtos existentes, pelo que atualizar o anfitrião nunca lhes acrescenta um menu.
- **Sem estado partilhado.** Um produto tem a sua própria pasta de definições, a sua própria identidade de instância única, a sua própria pasta temporária e o seu próprio identificador de bundle do macOS. Nunca lê nem escreve as definições do OpenDevelop, pelo que ambos podem funcionar lado a lado.

## O que é um produto {#what-a-product-is}

Um produto é uma pasta com um ficheiro `product.json` na raiz da aplicação. O anfitrião lê-o antes de qualquer outra coisa, incluindo o ecrã de arranque. Sem ele, o anfitrião é o OpenDevelop.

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

- `id` é um nome em DNS inverso. A pasta de definições, a identidade de instância única e o identificador de bundle derivam dele, por isso nunca muda.
- `name`, `version`, `publisher` e `icon` são utilizados na barra de título, no menu do macOS, nas caixas de mensagem e na caixa Acerca de. Não há nome de recurso: um produto sem ele não compila.
- `extensions` indica exatamente as extensões que são carregadas. Tudo o resto na pasta é ignorado.
- `workspace` é a maior área de trabalho que o produto consegue abrir: `none`, `folder` ou `solution`. O anfitrião ainda não aceita `solution`.
- `updates` é opcional. Sem ele, o produto nunca procura atualizações e nunca utiliza o feed do OpenDevelop.

## Partes {#parts}

Uma parte é uma porção com nome das janelas do próprio anfitrião. Um produto indica partes, nunca caminhos de menu nem nomes de classes, pelo que o anfitrião pode mover os seus menus e painéis livremente. A primeira versão tem estas:

| Parte | O que acrescenta |
|---|---|
| (sempre) | A janela, a barra de estado e os menus Ficheiro > Sair, Ver, Janela e Ajuda > Acerca de |
| `options` | Ferramentas > Opções |
| `themes` | A escolha do tema. Sem ela, o produto segue o sistema |
| `terminal` | O painel Terminal |
| `output` | O painel Saída |
| `editor` | Documentos de texto e os menus Editar, Formato e Procurar |
| `folders` | Abrir pasta, a Vista de pasta e a Confiança na área de trabalho. Precisa de `editor` |
| `decompiler` | O navegador de assemblagens e o descompilador do suplemento ILSpy, com os itens de menu do próprio ILSpy. Precisa de `editor` |

`properties`, `errors`, `projects` e `debugger` também são referidas na norma, mas o anfitrião ainda não as implementa. Um nome que o anfitrião não conheça impede o arranque, com uma mensagem.

Um menu sem itens não é mostrado. Um menu a que uma extensão indicada acrescente itens é mostrado, mesmo que seja um menu do anfitrião que o produto de outro modo não teria, como Análise no OpenProbe.

## O que o anfitrião carrega {#what-the-host-loads}

O anfitrião carrega apenas os suplementos por trás das partes indicadas e as extensões indicadas. Os três suplementos que pertencem ao próprio anfitrião são filtrados por parte. O que uma extensão acrescenta é problema dela.

Uma extensão pode depender de um suplemento pertencente a uma parte que o produto deixa de fora. O Profiler, por exemplo, depende do suplemento de testes de unidade para o seu comando **Profile Selected Tests**. O anfitrião carrega então a extensão sem esse suplemento e omite as referências a ele. A isto chama-se uma dependência dispensada. Os comandos que precisam da parte em falta têm de ser ocultados.

## Pedir uma parte {#asking-for-a-part}

Uma extensão que utilize uma parte ausente recebe uma `ExtensibilityUnavailableException` que indica a parte. Nunca é um silêncio sem efeito. Para ocultar um comando num produto que não tenha uma parte, utilize a restrição de ativação:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Lê o valor de contexto `Shell.AbsentParts`, que apresenta as partes que um produto deixa de fora. No IDE estão todas as partes, pelo que o comando aparece como antes. `ShellPart` é uma API própria do OpenDevelop, sem equivalente no modelo de extensibilidade do Visual Studio, pelo que é experimental e tem o diagnóstico `ODEXT003`.

## Porque são grandes {#why-they-are-big}

Um produto construído até agora tem entre 180 e 200 MB descompactado e cerca de 50 MB compactado. Cerca de 24 MB disso são o runtime .NET que o produto transporta. O próprio OpenDevelop tem 922 MB.

| Aplicação | Partes | Descompactado | Compactado |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` e o Profiler | 180 MB | 48 MB |

Estas são compilações para macOS em Apple silicon a partir de uma compilação Debug do anfitrião. A maior parte da poupança vem do que nunca é carregado: o .NET só carrega uma assemblagem quando é compilado um método que a utiliza, pelo que um anfitrião sem projetos não precisa do Roslyn, do MSBuild nem do NuGet, desde que nenhum caminho de arranque lhes toque. Nada dentro de uma assemblagem é cortado. O anfitrião encontra os tipos pelo nome a partir de manifestos e XAML, pelo que o IL linker e o Native AOT não se aplicam.

## O que não está feito {#what-is-not-done}

- Windows e Linux. O script de empacotamento foi escrito para eles e não foi executado lá.
- Um SDK para produtos: um tipo de projeto com verificações de compilação, F5, empacotamento e uma verificação de conformidade. Atualmente, um produto é empacotado com um script do repositório do OpenDevelop.
- As partes que só são referidas na norma.
- Nenhum lançamento compila um produto, e o esquema não está congelado. Ficará depois de ser construído sobre ele um segundo produto diferente.

## Consulte também {#see-also}

- [Como funcionam as extensões](concepts.md)
- [Ferramentas autónomas](../tools/README.md): o que fazem os três produtos.
- A nota de desenho [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) no repositório do OpenDevelop, que é o texto autoritativo.
