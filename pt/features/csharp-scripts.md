---
title: 'Executar e depurar um único ficheiro C# sem projeto'
description: Abra um ficheiro .cs, prima F5 e ele é executado com pontos de interrupção. Sem necessidade de projeto. Com as janelas C# Interactive e F# Interactive, em Windows, macOS e Linux.
---

# Ficheiros C# sem projeto

Para uma pequena ferramenta ou um teste rápido, não precisa de solução nem de projeto. Abra um ficheiro `.cs` no OpenDevelop e prima F5. O programa arranca e para nos seus pontos de interrupção.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Esta página refere-se à 6.0.0 e posteriores.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [C# num único ficheiro](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Executar e depurar um ficheiro {#run}

Abra a pasta do ficheiro e depois o ficheiro.

| Para fazer isto | Prima |
|---|---|
| Depurar o ficheiro, com pontos de interrupção e variáveis | F5 |
| Executá-lo no painel **Terminal** | Ctrl+F5 (Alt+F5 no macOS) |

O ficheiro precisa de instruções de nível superior ou de um método `Main` estático, e não pode haver um projeto C# na sua pasta ou numa pasta superior. É executado da forma como o `dotnet run` executa um ficheiro, pelo que precisa do SDK .NET 10 ou posterior.

### Passar-lhe argumentos {#arguments}

Escolha **Depurar > Definições de arranque da aplicação baseada em ficheiro**. O OpenDevelop escreve um ficheiro junto ao seu programa, como `hello.run.json` para `hello.cs`, e abre-o. Coloque os argumentos em `commandLineArgs`. Tanto F5 como Ctrl+F5 os utilizam, e o `dotnet run` também.

### Sem pasta {#no-folder}

Sem uma pasta aberta, ou enquanto há uma solução aberta, clique com o botão direito no editor e escolha **Depurar aplicação baseada em ficheiro** ou **Executar aplicação baseada em ficheiro**.

## Experimentar algumas linhas {#interactive}

**Ver > C# Interactive** e **Ver > F# Interactive** abrem uma janela que executa o código à medida que o introduz. Também pode ficar no seu ficheiro: prima **Alt+Enter** e a linha do cursor é executada na janela. Prima novamente para a linha seguinte.

```text
> var a = 20;
> a + 1
21
```

[C# Interactive e F# Interactive](../manual/interactive.md) apresenta os comandos.

## Qual utilizar {#choose}

| Quer | Utilize |
|---|---|
| Experimentar uma expressão ou algumas linhas | C# Interactive ou F# Interactive |
| Escrever um pequeno programa e parar em pontos de interrupção | Um ficheiro `.cs` e F5 |
| Trabalhar com vários ficheiros, testes ou uma interface de utilizador | [Um projeto](../manual/first-project.md) |

Quando um ficheiro se torna grande demais, escolha **Compilar > Converter aplicação baseada em ficheiro em projeto**. O OpenDevelop escreve um projeto numa pasta junto ao ficheiro e mantém o ficheiro.

## Convém saber {#good-to-know}

- O C# Interactive não conhece o seu projeto nem os respetivos pacotes.
- O F# tem a janela interativa, mas um único ficheiro F# não arranca com F5.
- Experimentei o programa acima com um ponto de interrupção e um argumento, e ambas as janelas interativas, em macOS com Apple silicon, através da automação do IDE. Não experimentei o Windows nem o Linux.

[Aplicações C# baseadas em ficheiro](../manual/projects.md#file-based-apps), no manual, tem os pormenores. A seguir: [instale o OpenDevelop](../manual/installation.md).
