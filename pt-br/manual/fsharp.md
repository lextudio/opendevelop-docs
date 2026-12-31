---
description: F# no OpenDevelop. Conclusão de código, a ordem dos arquivos, referências C#, F# Interactive, scripts, testes e depuração, e o que não funciona.
---

# Projetos F#

O OpenDevelop abre, edita, compila, executa e depura projetos F#. O suporte a F# vem com ele e precisa apenas do SDK do .NET. Esta página diz o que funciona e o que não funciona.

| Parte | Suporte |
|---|---|
| Projetos e [modelos](#create-a-project) | Sim |
| [Ordem dos arquivos](#file-order) | Sim, mostrada e alterada no painel **Projetos** |
| [Conclusão de código, erros, navegação, renomeação](#edit-code) | Sim |
| [Referências a projetos C#](#use-a-csharp-project) | Sim. O editor vê as alterações no código C# depois de uma compilação |
| [Formatação](#format-code) | Com o Fantomas, que você instala |
| [F# Interactive](#interactive) | Sim |
| [Scripts (`.fsx`)](#scripts) | Parcialmente: eles são editados como outros arquivos F# e enviados ao F# Interactive. F5 não os executa |
| [Testes de unidade](#test) | Sim, com o Microsoft.Testing.Platform |
| [Depuração](#debug) | Sim. As expressões são escritas em C#, com [três operadores do F#](#expressions) |
| [Janelas WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Sim, com o designer |
| Designer do Windows Forms | Não. Escreva o formulário em código |
| [Analisadores](#analyzers) de outros pacotes | Não no editor |
| [Provedores de tipos](#type-providers) | Não testado com um real |
| Hot Reload de código F# | Não |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Aprender F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Criar um projeto {#create-a-project}

Escolha **Arquivo > Novo > Solução** e defina a caixa de linguagem como F#. A lista vem do SDK do .NET. O SDK 11 tem estes modelos para F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** e os projetos de teste do xUnit, NUnit e MSTest. O OpenAvalon adiciona um [aplicativo WPF e um Windows Forms](vb-fsharp-desktop.md#templates).

A página **Compilando** das opções do projeto tem as configurações do compilador do F#; consulte [Compilação](building.md#project-options).

## A ordem dos arquivos {#file-order}

O F# compila os arquivos de um projeto na ordem do arquivo de projeto. Um arquivo só pode usar o que está nos arquivos acima dele.

- O painel **Projetos** lista os arquivos nessa ordem.
- Para alterá-la, clique com o botão direito em um arquivo e escolha **Mover para cima** ou **Mover para baixo**. Um arquivo passa pelo vizinho, e por uma pasta inteira se o vizinho for uma. Um arquivo em uma pasta permanece nela.
- Para criar um arquivo, clique com o botão direito no projeto e escolha **Adicionar > Novo Item**, depois **F# Source File (.fs)** ou **F# Script (.fsx)**.
- Um novo arquivo vai acima dos outros arquivos da pasta. Mova-o para baixo se ele precisar de um deles.

Se um nome de outro arquivo "não estiver definido", verifique primeiro a ordem. O editor segue a nova ordem sem reinicialização.

## Editar código {#edit-code}

| Funciona | Observações |
|---|---|
| Conclusão de código e ajuda de parâmetros | Também para tipos de projetos C# e pacotes. Em uma lista que se abriu sozinha, Space e Enter não aceitam nada até que você digite uma letra; Tab aceita |
| Erros e avisos enquanto você digita | |
| Informação ao passar o mouse | Tipo, documentação e assembly de um nome |
| Ir para a definição, o tipo ou a implementação | Também para dentro do FSharp.Core |
| Localizar referências, realçar, renomear | Em todos os arquivos do projeto F# |
| Chamadores de uma função | |
| Tipos na linha, como `: float` depois de um nome | [Dicas embutidas](editor.md#hints-while-you-read) |
| Dobradura e código esmaecido que o `#if` deixa de fora | |
| Linhas `open` e nomes não usados em cinza | |
| Lâmpada | Adiciona a linha `open` para um nome desconhecido, como `open System.Text` para `StringBuilder`, ou substitui o nome por um parecido. Adiciona os casos ausentes de um `match`, os campos ausentes de um record e os membros de uma interface. Remove parênteses desnecessários |
| Enter | Depois de uma linha que termina em `=`, `->`, `then`, `do` ou um colchete de abertura, a próxima linha começa um nível mais à direita |

**Localizar símbolos base** e **Localizar símbolos derivados** não funcionam.

O conhecimento que o editor tem de F# vem de um servidor de linguagem, o FsAutoComplete, que o OpenDevelop inclui. Ele não é iniciado enquanto a pasta está no [Modo Restrito](workspace-trust.md).

## Usar um projeto C# {#use-a-csharp-project}

Um projeto F# pode fazer referência a um projeto C#. Em um arquivo F#, a conclusão de código, a informação ao passar o mouse, a ajuda de parâmetros e os erros conhecem os tipos C#. **Ir para definição** em um desses tipos ou membros abre o arquivo C# da sua solução, e o mesmo funciona para um projeto Visual Basic. **Intervir** também vai do F# para o arquivo C#.

**Compile depois de alterar o código C#.** O editor lê a biblioteca compilada do projeto C#. Um novo método C# "não está definido" no arquivo F# até que você compile.

## Formatar código {#format-code}

**Editar > Formato > Reformatar** (Ctrl+K, Ctrl+D) precisa do [Fantomas](https://fsprojects.github.io/fantomas/), o formatador do F#. Sem ele, nada muda, e uma mensagem oferece instalá-lo. Você também pode instalá-lo você mesmo para uma solução, na pasta da solução:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Para tê-lo em todas as soluções, use `dotnet tool install --global fantomas`. Testei a primeira forma, mas não a segunda, nem os botões da mensagem.

## F# Interactive {#interactive}

**Exibir > F# Interactive** abre o `dotnet fsi` no painel **Terminal**. Selecione o código em um arquivo F# e pressione Alt+Enter para executá-lo ali. [C# e F# Interactive](interactive.md) tem os detalhes.

O F# Interactive não conhece o seu projeto. Carregue primeiro o que você precisa:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Scripts {#scripts}

Um arquivo `.fsx` tem conclusão de código, informação ao passar o mouse e marcas de erro, também fora de um projeto, e Alt+Enter envia as linhas dele ao F# Interactive. F5 não o inicia: o painel **Lista de Erros** diz que arquivos únicos não têm suporte. Para executar o script inteiro, use o painel **Terminal**:

```bash
dotnet fsi script.fsx
```

Você não pode parar em um ponto de interrupção em um script. Para isso, coloque o código em um projeto de console. O C# tem mais recursos aqui: consulte [Aplicativos C# baseados em arquivo](projects.md#file-based-apps).

## Teste {#test}

O painel **Testes de unidade** funciona com F# como com C#, se o projeto de teste usar o [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Para um novo projeto, escolha **xUnit Test Project** e, nas opções dele, xUnit **v3**. Os testes são funções de um módulo ou membros de uma classe, e o painel mostra nomes como este do modo como você os escreveu:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Dê ao módulo um nome diferente do nome do projeto. Com o xUnit v3, um módulo `Tests` em um projeto `Tests` interrompe a compilação com o erro FS0247.

## Depurar {#debug}

A [depuração](debugging.md) funciona como em C#: pontos de interrupção, pontos de interrupção de função, mensagens de log, passos, a pilha de chamadas, a alteração de uma variável e exceções. As variáveis locais mostram valores F# como o F# os escreve, por exemplo:

| Valor | Mostrado como |
|---|---|
| Um record | `{ Name = "Ada" Age = 36 }`, com os campos abaixo dele |
| Um caso de uma união | `Circle 1.0` |
| Uma opção | `Some(Circle 1.0)` |
| Uma lista | `Length = 2` |

Depois de sair de uma função, você também vê o valor que ela retornou.

### Escrever expressões em C# {#expressions}

**Inspeção**, **Inspeção Rápida**, **Console** e as condições dos pontos de interrupção leem C#, não F#. Três operadores são os do F# enquanto o programa está pausado em código F#:

| Operador | Significado |
|---|---|
| `n = 2` | Compara, como em F#. `n == 2` também funciona |
| `n <> 2` | Diferente. `n != 2` também funciona |
| `n <- 2` | Atribui a `n` o valor 2 |

Escreva todo o resto em C#:

| Em vez de F# | Escreva |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` ou <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Outros limites {#debug-limits}

- Em um bloco `async`, você vê apenas os valores que o restante do bloco ainda usa. Em um bloco `task`, procure abaixo de `this` em **Variáveis Locais**, ou digite o nome em **Inspeção**.
- Os valores no fim de cada linha, que o C# tem enquanto o programa está pausado, não existem no F#.

## Analisadores {#analyzers}

O editor marca parênteses desnecessários e o código que o `#if` deixa de fora. Ele não carrega analisadores F# de pacotes, como os criados com o SDK FSharp.Analyzers, e não tem opção para ativar mais verificações próprias. Você ainda pode executar a ferramenta `fsharp-analyzers` no painel **Terminal** ou na sua compilação; não testei.

## Provedores de tipos {#type-providers}

Tanto o compilador quanto o servidor de linguagem carregam um provedor de tipos ao qual um projeto faz referência. Não testei um real, como o FSharp.Data, portanto não sei dizer quão bem a conclusão de código funciona com ele. Um provedor de tipos executa código do pacote enquanto você edita. Abra um projeto assim somente se você [confiar nele](workspace-trust.md).

## O que foi testado {#what-was-tried}

No macOS com Apple silicon e SDK do .NET 11, com o servidor de linguagem e o depurador de uma versão de teste da 6.0.0, mas fora da janela do IDE: todas as partes desta página sobre edição, projeto C#, formatação, depuração e expressões, com um aplicativo de console de três arquivos e uma biblioteca C#, e uma execução de um projeto de teste xUnit v3. Os testes do próprio projeto cobrem a ordem dos arquivos, os nomes dos testes, o caminho do F# para arquivos C# e Visual Basic, as teclas que aceitam uma entrada da lista de conclusão e o envio de código ao F# Interactive com .NET 10 e 11.

Na janela do IDE no Ubuntu, com teclado e mouse: conclusão de código, informação ao passar o mouse, dicas e marcas de erro em um projeto e em um script, a linha `open` pela lâmpada, **Ir para definição** em F# e para um arquivo C#, localizar referências, renomear, mover um arquivo, a mensagem sobre o Fantomas, o envio de uma linha ao F# Interactive, um ponto de interrupção, variáveis locais, as comparações em **Inspeção**, a entrada em C# e uma execução de testes xUnit v3, também com o depurador. As outras entradas da lâmpada, os arquivos de **Adicionar > Novo Item**, os nomes em cinza, o nível extra após Enter e o `<-` são mais novos que a execução no macOS e não foram testados na janela. Testes cobrem os dois últimos.
