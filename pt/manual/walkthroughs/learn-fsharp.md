<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Aprender F#

Experimente logo uma linha e depois escreva um pequeno programa com uma união, dois ficheiros e um ponto de interrupção.

Este é o guia passo a passo **Aprender F#** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Abrir o F# Interactive {#interactive}

O F# Interactive executa o código à medida que o introduz, sem projeto. Abre-se no painel "Terminal".

Botão no IDE: **F# Interactive**

## 2. Experimentar algumas linhas {#try}

Introduza estas linhas no F# Interactive e prima Enter depois de cada uma:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

As respostas são 3 e 55. Dois sinais de ponto e vírgula seguidos terminam o que introduz, e \|> passa um valor à função seguinte. Depois marque este passo como concluído.

## 3. Criar um programa em F# {#create}

Escolha "Ficheiro > Novo > Solução". Na janela, escolha "Console App", defina a linguagem como F#, introduza um nome e crie a solução.

## 4. Escrever o programa {#write}

Abra Program.fs no painel "Projetos" e substitua o texto por estas linhas:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape é uma união: um valor deste tipo é um círculo ou um retângulo. match tem uma linha para cada caso.

## 5. Executar o programa {#run}

Prima F5. O painel "Terminal" mostra as duas formas e as respetivas áreas, 3.1 e 6.0.

## 6. Deixar o compilador descobrir o que falta {#case}

Adicione esta linha por baixo da que contém Circle of radius:

```fsharp
    | Square of side: float
```

O OpenDevelop mostra agora um aviso em match: falta o caso Square. Adicione esta linha por baixo da que contém \| Circle radius e o aviso desaparece:

```fsharp
    | Square side -> side * side
```

Depois marque este passo como concluído.

## 7. Utilizar dois ficheiros {#files}

Clique com o botão direito no projeto, escolha "Adicionar > Novo item" e crie um ficheiro vazio com o nome Shapes.fs. Mova para lá tudo o que está acima da linha com for e ponha isto no início:

```fsharp
module Shapes
```

A primeira linha de Program.fs passa a ser:

```fsharp
open Shapes
```

O F# compila os ficheiros pela ordem do painel "Projetos", por isso Shapes.fs tem de estar acima de Program.fs. "Subir" e "Descer", no menu de contexto de um ficheiro, mudam a ordem. Depois marque este passo como concluído.

## 8. Parar num ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com \| Circle radius para definir um ponto de interrupção e prima F5. Quando o programa parar, aponte para radius ou veja o painel "Variáveis locais" ("Ver > Depurar > Variáveis locais"). F10 vai para a linha seguinte, F5 continua.

## 9. Continuar a aprender {#more}

O manual indica o que funciona nos projetos F# e como testar e formatar o código.

[Abrir o manual](../../../manual/fsharp.md)

## Saber mais {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
