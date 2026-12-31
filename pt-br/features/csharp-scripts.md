---
title: 'Executar e depurar um único arquivo C# sem projeto'
description: Abra um arquivo .cs, pressione F5 e ele é executado com pontos de interrupção. Sem precisar de projeto. Com as janelas C# Interactive e F# Interactive, no Windows, no macOS e no Linux.
---

# Arquivos C# sem projeto

Para uma pequena ferramenta ou um teste rápido, você não precisa de solução nem de projeto. Abra um arquivo `.cs` no OpenDevelop e pressione F5. O programa é iniciado e para nos seus pontos de interrupção.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Esta página trata da versão 6.0.0 e posteriores.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [C# em um único arquivo](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Executar e depurar um arquivo {#run}

Abra a pasta do arquivo e depois o arquivo.

| Para fazer isto | Pressione |
|---|---|
| Depurar o arquivo, com pontos de interrupção e variáveis | F5 |
| Executá-lo no painel **Terminal** | Ctrl+F5 (Alt+F5 no macOS) |

O arquivo precisa de instruções de nível superior ou de um método `Main` estático, e nenhum projeto C# na pasta dele ou em uma pasta acima. Ele é executado como o `dotnet run` executa um arquivo, portanto você precisa do SDK do .NET 10 ou mais recente.

### Passar argumentos {#arguments}

Escolha **Depurar > Configurações de Inicialização do Aplicativo Baseado em Arquivo**. O OpenDevelop grava um arquivo ao lado do seu programa, como `hello.run.json` para `hello.cs`, e o abre. Coloque os argumentos em `commandLineArgs`. Tanto F5 quanto Ctrl+F5 os usam, e o `dotnet run` também.

### Sem uma pasta {#no-folder}

Sem uma pasta aberta, ou enquanto uma solução estiver aberta, clique com o botão direito no editor e escolha **Depurar Aplicativo Baseado em Arquivo** ou **Executar Aplicativo Baseado em Arquivo**.

## Experimentar algumas linhas {#interactive}

**Exibir > C# Interactive** e **Exibir > F# Interactive** abrem uma janela que executa o código à medida que você o digita. Você também pode continuar no seu arquivo: pressione **Alt+Enter**, e a linha do cursor é executada na janela. Pressione de novo para a próxima linha.

```text
> var a = 20;
> a + 1
21
```

[C# e F# Interactive](../manual/interactive.md) tem os comandos.

## Qual usar {#choose}

| Você quer | Use |
|---|---|
| Experimentar uma expressão ou algumas linhas | C# ou F# Interactive |
| Escrever um programa pequeno e parar em pontos de interrupção | Um arquivo `.cs` e F5 |
| Trabalhar com vários arquivos, testes ou uma interface de usuário | [Um projeto](../manual/first-project.md) |

Quando um arquivo ficar grande demais, escolha **Compilar > Converter Aplicativo Baseado em Arquivo em Projeto**. O OpenDevelop grava um projeto em uma pasta ao lado do arquivo e mantém o arquivo.

## Bom saber {#good-to-know}

- O C# Interactive não conhece o seu projeto nem os pacotes dele.
- O F# tem a janela interativa, mas um único arquivo F# não é iniciado com F5.
- Testei o programa acima com um ponto de interrupção e um argumento, e as duas janelas interativas, no macOS com Apple silicon, por meio da automação do IDE. Não testei o Windows nem o Linux.

[Aplicativos C# baseados em arquivo](../manual/projects.md#file-based-apps), no manual, tem os detalhes. A seguir: [instalar o OpenDevelop](../manual/installation.md).
