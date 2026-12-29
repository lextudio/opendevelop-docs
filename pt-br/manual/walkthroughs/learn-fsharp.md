<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Aprender F#

Teste uma linha na hora e depois escreva um pequeno programa com uma união, dois arquivos e um ponto de interrupção.

Este é o guia passo a passo **Aprender F#** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Abrir o F# Interactive {#interactive}

O F# Interactive executa o código assim que você o digita, sem um projeto. Ele abre no painel "Terminal".

Botão no IDE: **F# Interactive**

## 2. Testar algumas linhas {#try}

Digite estas linhas no F# Interactive e pressione Enter depois de cada uma:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

As respostas são 3 e 55. Dois sinais de ponto e vírgula seguidos encerram o que você digita, e \|> passa um valor para a próxima função. Depois marque esta etapa como concluída.

## 3. Criar um programa em F# {#create}

Escolha "Arquivo > Novo > Solução". Na janela, escolha "Aplicativo do Console" (Console App), defina a linguagem como F#, digite um nome e crie a solução.

## 4. Escreva o programa {#write}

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

Shape é uma união: um valor desse tipo é um círculo ou um retângulo. match tem uma linha para cada caso.

## 5. Executar o programa {#run}

Pressione F5. O painel "Terminal" mostra as duas formas e suas áreas, 3.1 e 6.0.

## 6. Deixar o compilador descobrir o que falta {#case}

Adicione esta linha abaixo da que contém Circle of radius:

```fsharp
    | Square of side: float
```

O OpenDevelop agora mostra um aviso em match: falta o caso Square. Adicione esta linha abaixo da que contém \| Circle radius e o aviso desaparece:

```fsharp
    | Square side -> side * side
```

Depois marque esta etapa como concluída.

## 7. Usar dois arquivos {#files}

Clique com o botão direito no projeto, escolha "Adicionar > Novo Item" e crie um arquivo vazio chamado Shapes.fs. Mova para ele tudo o que está acima da linha com for e coloque isto no início:

```fsharp
module Shapes
```

A primeira linha de Program.fs passa a ser:

```fsharp
open Shapes
```

O F# compila os arquivos na ordem do painel "Projetos", por isso Shapes.fs precisa ficar acima de Program.fs. "Mover para cima" e "Mover para baixo", no menu de contexto de um arquivo, mudam a ordem. Depois marque esta etapa como concluída.

## 8. Parar em um ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com \| Circle radius para definir um ponto de interrupção e pressione F5. Quando o programa parar, aponte para radius ou olhe no painel "Variáveis Locais" ("Exibir > Depurar > Variáveis Locais"). F10 vai para a próxima linha, F5 continua.

## 9. Continuar aprendendo {#more}

O manual informa o que funciona em projetos F# e como testar e formatar o código.

[Abrir o manual](../../../manual/fsharp.md)

## Saiba mais {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
