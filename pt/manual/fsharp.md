---
description: F# no OpenDevelop. Conclusão, a ordem dos ficheiros, referências C#, F# Interactive, scripts, testes e depuração, e o que não funciona.
---

# Projetos F#

O OpenDevelop abre, edita, compila, executa e depura projetos F#. O suporte para F# vem com ele e precisa apenas do SDK .NET. Esta página diz o que funciona e o que não funciona.

| Parte | Suporte |
|---|---|
| Projetos e [modelos](#create-a-project) | Sim |
| [Ordem dos ficheiros](#file-order) | Sim, mostrada e alterada no painel **Projetos** |
| [Conclusão, erros, navegação, mudança de nome](#edit-code) | Sim |
| [Referências a projetos C#](#use-a-csharp-project) | Sim. O editor vê as alterações no código C# após uma compilação |
| [Formatação](#format-code) | Com o Fantomas, que instala |
| [F# Interactive](#interactive) | Sim |
| [Scripts (`.fsx`)](#scripts) | Parcialmente: são editados como outros ficheiros F# e enviados para o F# Interactive. F5 não os executa |
| [Testes de unidade](#test) | Sim, com a Microsoft.Testing.Platform |
| [Depuração](#debug) | Sim. As expressões são escritas em C#, com [três operadores de F#](#expressions) |
| [Janelas WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Sim, com o designer |
| Designer de Windows Forms | Não. Escreva o formulário em código |
| [Analisadores](#analyzers) de outros pacotes | Não no editor |
| [Type providers](#type-providers) | Não experimentados com um real |
| Hot Reload de código F# | Não |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Aprender F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Criar um projeto {#create-a-project}

Escolha **Ficheiro > Novo > Solução** e defina a caixa de linguagem como F#. A lista vem do SDK .NET. O SDK 11 tem estes modelos para F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** e os projetos de teste de xUnit, NUnit e MSTest. O OpenAvalon acrescenta uma [aplicação WPF e uma aplicação Windows Forms](vb-fsharp-desktop.md#templates).

A página **Compilação** das opções do projeto tem as definições do compilador F#, consulte [Compilação](building.md#project-options).

## A ordem dos ficheiros {#file-order}

O F# compila os ficheiros de um projeto pela ordem do ficheiro de projeto. Um ficheiro só pode utilizar o que está nos ficheiros acima dele.

- O painel **Projetos** apresenta os ficheiros por esta ordem.
- Para a alterar, clique com o botão direito num ficheiro e escolha **Subir** ou **Descer**. Um ficheiro passa além do vizinho, e além de uma pasta inteira se o vizinho for uma. Um ficheiro numa pasta permanece nela.
- Para criar um ficheiro, clique com o botão direito no projeto e escolha **Adicionar > Novo item**, depois **F# Source File (.fs)** ou **F# Script (.fsx)**.
- Um ficheiro novo fica acima dos outros ficheiros da respetiva pasta. Mova-o para baixo se precisar de um deles.

Se um nome de outro ficheiro "não está definido", verifique primeiro a ordem. O editor acompanha a nova ordem sem reiniciar.

## Editar código {#edit-code}

| Funciona | Notas |
|---|---|
| Conclusão e ajuda de parâmetros | Também para tipos de projetos e pacotes C#. Numa lista aberta automaticamente, Espaço e Enter não aceitam nada até escrever uma letra; Tab aceita |
| Erros e avisos enquanto escreve | |
| Informações ao passar o rato | Tipo, documentação e assemblagem de um nome |
| Ir para a definição, o tipo ou a implementação | Também para dentro de FSharp.Core |
| Localizar referências, realçar, mudar o nome | Em todos os ficheiros do projeto F# |
| Chamadores de uma função | |
| Tipos na linha, como `: float` após um nome | [Sugestões em linha](editor.md#hints-while-you-read) |
| Dobragem e código esbatido que o `#if` deixa de fora | |
| Linhas `open` não utilizadas e nomes não utilizados a cinzento | |
| Lâmpada | Adiciona a linha `open` para um nome desconhecido, como `open System.Text` para `StringBuilder`, ou substitui o nome por um semelhante. Adiciona os casos em falta de um `match`, os campos em falta de um record e os membros de uma interface. Remove parênteses desnecessários |
| Enter | Após uma linha que termine em `=`, `->`, `then`, `do` ou um parêntese de abertura, a linha seguinte começa um passo mais à direita |

**Localizar símbolos base** e **Localizar símbolos derivados** não funcionam.

O conhecimento que o editor tem de F# vem de um servidor de linguagem, o FsAutoComplete, que o OpenDevelop inclui. Não arranca enquanto a pasta está em [modo restrito](workspace-trust.md).

## Utilizar um projeto C# {#use-a-csharp-project}

Um projeto F# pode fazer referência a um projeto C#. Num ficheiro F#, a conclusão, as informações ao passar o rato, a ajuda de parâmetros e os erros conhecem os tipos C#. **Ir para a definição** num tipo ou membro desses abre o ficheiro C# da sua solução, e o mesmo funciona para um projeto Visual Basic. **Entrar na função** vai também de F# para o ficheiro C#.

**Compile depois de alterar o código C#.** O editor lê a biblioteca compilada do projeto C#. Um novo método C# "não está definido" no ficheiro F# até compilar.

## Formatar código {#format-code}

**Editar > Formato > Reformatar** (Ctrl+K, Ctrl+D) precisa do [Fantomas](https://fsprojects.github.io/fantomas/), o formatador de F#. Sem ele, nada muda, e uma mensagem oferece a instalação. Também o pode instalar você mesmo para uma solução, na pasta da solução:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Para o ter em todas as soluções, utilize `dotnet tool install --global fantomas` em alternativa. Experimentei a primeira forma, mas não a segunda, nem os botões da mensagem.

## F# Interactive {#interactive}

**Ver > F# Interactive** abre `dotnet fsi` no painel **Terminal**. Selecione código num ficheiro F# e prima Alt+Enter para o executar aí. [C# Interactive e F# Interactive](interactive.md) tem os pormenores.

O F# Interactive não conhece o seu projeto. Carregue primeiro o que precisa:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Scripts {#scripts}

Um ficheiro `.fsx` tem conclusão, informações ao passar o rato e marcas de erro, também fora de um projeto, e Alt+Enter envia as respetivas linhas para o F# Interactive. F5 não o arranca: o painel **Lista de erros** diz que os ficheiros únicos não são suportados. Para executar o script completo, utilize o painel **Terminal**:

```bash
dotnet fsi script.fsx
```

Não pode parar num ponto de interrupção num script. Para isso, coloque o código num projeto de consola. O C# tem mais aqui: consulte [Aplicações C# baseadas em ficheiro](projects.md#file-based-apps).

## Testar {#test}

O painel **Testes de unidade** funciona com F# como com C#, se o projeto de teste utilizar a [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Para um projeto novo, escolha **xUnit Test Project** e, nas respetivas opções, xUnit **v3**. Os testes são funções de um módulo ou membros de uma classe, e o painel mostra nomes como este tal como os escreveu:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Dê ao módulo um nome diferente do do projeto. Com o xUnit v3, um módulo `Tests` num projeto `Tests` interrompe a compilação com o erro FS0247.

## Depurar {#debug}

A [depuração](debugging.md) funciona como em C#: pontos de interrupção, pontos de interrupção em funções, mensagens de registo, execução passo a passo, a pilha de chamadas, alteração de uma variável e exceções. As variáveis locais mostram os valores F# tal como o F# os escreve, por exemplo:

| Valor | Mostrado como |
|---|---|
| Um record | `{ Name = "Ada" Age = 36 }`, com os respetivos campos por baixo |
| Um caso de uma união | `Circle 1.0` |
| Uma option | `Some(Circle 1.0)` |
| Uma lista | `Length = 2` |

Após sair de uma função, também vê o valor que devolveu.

### Escrever expressões em C# {#expressions}

**Inspeção**, **Inspeção rápida**, **Consola** e as condições dos pontos de interrupção leem C#, não F#. Três operadores são os do F# enquanto o programa está em pausa em código F#:

| Operador | Significado |
|---|---|
| `n = 2` | Compara, como em F#. `n == 2` também funciona |
| `n <> 2` | Diferente. `n != 2` também funciona |
| `n <- 2` | Atribui a `n` o valor 2 |

Escreva tudo o resto em C#:

| Em vez de F# | Escreva |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` ou <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Outros limites {#debug-limits}

- Num bloco `async`, só vê os valores que o resto do bloco ainda utiliza. Num bloco `task`, procure abaixo de `this` em **Variáveis locais** ou introduza o nome em **Inspeção**.
- Os valores no fim de cada linha, que o C# tem enquanto o programa está em pausa, não existem em F#.

## Analisadores {#analyzers}

O editor assinala parênteses desnecessários e código que o `#if` deixa de fora. Não carrega analisadores F# de pacotes, como os criados com o SDK FSharp.Analyzers, e não tem opção para ativar mais verificações próprias. Pode ainda executar a ferramenta `fsharp-analyzers` no painel **Terminal** ou na sua compilação; não o experimentei.

## Type providers {#type-providers}

Tanto o compilador como o servidor de linguagem carregam um type provider a que um projeto faça referência. Não experimentei um real, como o FSharp.Data, pelo que não posso dizer quão bem a conclusão funciona com ele. Um type provider executa código do pacote enquanto edita. Abra um projeto destes apenas se [confiar nele](workspace-trust.md).

## O que foi experimentado {#what-was-tried}

Em macOS com Apple silicon e o SDK .NET 11, com o servidor de linguagem e o depurador de uma versão de teste da 6.0.0, mas fora da janela do IDE: todas as partes desta página sobre edição, projetos C#, formatação, depuração e expressões, com uma aplicação de consola de três ficheiros e uma biblioteca C#, e uma execução de um projeto de teste xUnit v3. Os testes do próprio projeto abrangem a ordem dos ficheiros, os nomes dos testes, o caminho de F# para ficheiros C# e Visual Basic, as teclas que aceitam uma entrada da lista de conclusão e o envio de código para o F# Interactive com .NET 10 e 11.

Na janela do IDE em Ubuntu, com teclado e rato: conclusão, informações ao passar o rato, sugestões e marcas de erro num projeto e num script, a linha `open` da lâmpada, **Ir para a definição** em F# e para um ficheiro C#, localizar referências, mudar o nome, mover um ficheiro, a mensagem sobre o Fantomas, enviar uma linha para o F# Interactive, um ponto de interrupção, variáveis locais, as comparações em **Inspeção**, entrar em C# e uma execução de testes xUnit v3, também com o depurador. As outras entradas da lâmpada, os ficheiros de **Adicionar > Novo item**, os nomes a cinzento, o passo adicional após Enter e `<-` são mais recentes do que a execução em macOS e não foram experimentados na janela. Os testes abrangem os dois últimos.
