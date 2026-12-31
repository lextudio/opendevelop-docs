---
title: 'Depurador de C# e .NET gratuito e de código aberto num IDE'
description: Depure programas .NET em Windows, macOS e Linux com pontos de interrupção condicionais, mensagens de registo, anexação a um processo, código descompilado e vários programas ao mesmo tempo.
---

# Depurar programas .NET

O OpenDevelop depura programas .NET em Windows, macOS e Linux. O seu depurador é o [SharpDbg](https://github.com/MattParkerDev/sharpdbg), um projeto de código aberto de Matt Parker escrito em C#. O OpenDevelop utiliza [um fork](https://github.com/lextudio/sharpdbg) com alterações próprias.

![Um programa parado num ponto de interrupção, com as respetivas variáveis](../../manual/images/debugging.png)

## O que pode fazer {#what-you-can-do}

- Parar numa linha, só sob uma condição ou após um número de passagens. Um ponto de interrupção também pode escrever uma mensagem e não parar.
- Executar passo a passo, executar até ao cursor e definir a próxima linha a executar.
- Ver variáveis, inspeções, a pilha de chamadas e as threads, e avaliar uma expressão.
- Anexar a um programa .NET que já esteja em execução.
- Abrir o código descompilado quando uma biblioteca não tem símbolos.
- Arrancar com os perfis de `launchSettings.json`.

## Encontrar a ferramenta certa {#jobs}

| Quer | Utilize |
|---|---|
| Ver os valores enquanto lê o código | O programa está em pausa: aparecem a seguir às linhas que os utilizam, e um valor alterado tem outra cor |
| Parar só quando importa | Um ponto de interrupção com uma condição, um número de passagens, ou que aguarda outro ponto de interrupção |
| Espreitar uma biblioteca sem o código-fonte | [Código descompilado](decompiler.md), com pontos de interrupção |
| Seguir um programa que já está em execução | **Depurar > Anexar ao processo** |
| Depurar um cliente e o respetivo servidor | [Vários projetos de arranque](../manual/several-projects.md) |
| Descobrir porque falhou um programa | **Depurar > Depurar despejo de memória** |
| Depurar um ficheiro | [Ficheiros C# sem projeto](csharp-scripts.md) |
| Depurar num telemóvel | [Aplicações Android e iOS](mobile.md) |

As duas primeiras, o despejo de memória e o código descompilado precisam da 6.0.0 ou posterior.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Novidades na 6.0.0 {#new-in-6-0-0}

Experimentei a maior parte destas em versões de teste da 6.0.0 em macOS. [Depuração](../manual/debugging.md#more-debugger-windows) diz o que funcionou e o que não funcionou. Em Linux, só a depuração básica está verificada.

- Depurar vários programas ao mesmo tempo, como [vários projetos de arranque](../manual/several-projects.md).
- Parar no código de uma página Blazor WebAssembly, num browser Chromium.
- Depurar os serviços de uma aplicação [Aspire](../manual/aspire.md), com o suplemento Aspire.

- Mais janelas do depurador: Automáticas, Tarefas, Pilhas paralelas, Inspeção paralela, Memória, Registos, Desassemblagem, Inspeção rápida e Explorador de rastreio de pilha.
- A Árvore visual dinâmica de um programa WPF em execução.
- Alterar um valor enquanto depura, nas janelas de variáveis e na descrição.
- Pontos de interrupção em funções, temporários e dependentes, grupos de pontos de interrupção, snapshot points, Entrar numa chamada específica, Run to Click e Forçar execução até ao cursor.
- Anexar novamente ao último programa com Reanexar ao processo.
- Um cartão de exceção por baixo da linha, PerfTips, data tips fixadas e visualizadores para JSON e imagens.
- Os símbolos e o código-fonte originais de uma biblioteca, antes do descompilador.
- Abrir um despejo de memória em **Depurar > Depurar despejo de memória**.
- [Depurar código sem código-fonte](../manual/debugging.md#decompiled-code): defina pontos de interrupção e execute passo a passo numa biblioteca descompilada.

[Depuração](../manual/debugging.md), no manual, apresenta os comandos e atalhos.

## Não suportado {#not-supported}

Programas para .NET Framework.
