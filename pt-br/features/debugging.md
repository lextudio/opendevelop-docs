---
title: 'Depurador de C# e .NET gratuito e de código aberto em um IDE'
description: Depure programas .NET no Windows, no macOS e no Linux com pontos de interrupção condicionais, mensagens de log, anexação a um processo, código descompilado e vários programas ao mesmo tempo.
---

# Depurar programas .NET

O OpenDevelop depura programas .NET no Windows, no macOS e no Linux. O depurador dele é o [SharpDbg](https://github.com/MattParkerDev/sharpdbg), um projeto de código aberto de Matt Parker escrito em C#. O OpenDevelop usa [um fork](https://github.com/lextudio/sharpdbg) com alterações próprias.

![Um programa parado em um ponto de interrupção, com as variáveis](../../manual/images/debugging.png)

## O que você pode fazer {#what-you-can-do}

- Parar em uma linha, somente sob uma condição ou depois de um número de ocorrências. Um ponto de interrupção também pode escrever uma mensagem sem parar.
- Executar passo a passo, executar até o cursor e definir a próxima linha a ser executada.
- Examinar variáveis, inspeções, a pilha de chamadas e os threads, e avaliar uma expressão.
- Anexar a um programa .NET que já está em execução.
- Abrir código descompilado quando uma biblioteca não tem símbolos.
- Iniciar com os perfis do `launchSettings.json`.

## Encontrar a ferramenta certa {#jobs}

| Você quer | Use |
|---|---|
| Ver os valores enquanto lê o código | O programa está pausado: eles aparecem depois das linhas que os usam, e um valor alterado tem outra cor |
| Parar somente quando importa | Um ponto de interrupção com uma condição, uma contagem de ocorrências ou um que espere outro ponto de interrupção |
| Examinar uma biblioteca sem o código-fonte | [Código descompilado](decompiler.md), com pontos de interrupção |
| Acompanhar um programa que já está em execução | **Depurar > Anexar ao processo** |
| Depurar um cliente e o servidor dele | [Vários projetos de inicialização](../manual/several-projects.md) |
| Descobrir por que um programa falhou | **Depurar > Depurar despejo de memória** |
| Depurar um único arquivo | [Arquivos C# sem projeto](csharp-scripts.md) |
| Depurar em um telefone | [Aplicativos para Android e iOS](mobile.md) |

Os dois primeiros, o despejo de memória e o código descompilado precisam da versão 6.0.0 ou mais recente.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Novidades na 6.0.0 {#new-in-6-0-0}

Testei a maioria destes itens em versões de teste da 6.0.0 no macOS. [Depuração](../manual/debugging.md#more-debugger-windows) diz o que funcionou e o que não funcionou. No Linux, apenas a depuração básica foi verificada.

- Depurar vários programas ao mesmo tempo, como [vários projetos de inicialização](../manual/several-projects.md).
- Parar no código de uma página Blazor WebAssembly, em um navegador Chromium.
- Depurar os serviços de um aplicativo [Aspire](../manual/aspire.md), com o suplemento Aspire.

- Mais janelas do depurador: Automáticos, Tarefas, Pilhas paralelas, Inspeção paralela, Memória, Registradores, Desmontagem, Inspeção Rápida e Gerenciador de Rastreamento de Pilha.
- A Árvore Visual Dinâmica de um programa WPF em execução.
- Alterar um valor durante a depuração, nas janelas de variáveis e na dica de ferramenta.
- Pontos de interrupção de função, temporários e dependentes, grupos de pontos de interrupção, pontos de instantâneo, Intervir em chamada específica, Executar até o clique e Forçar execução até o cursor.
- Anexar novamente ao último programa com Reanexar ao processo.
- Um cartão de exceção abaixo da linha, PerfTips, dicas de dados fixadas e visualizadores para JSON e imagens.
- Os símbolos e o código-fonte originais de uma biblioteca, antes do descompilador.
- Abrir um despejo de memória em **Depurar > Depurar despejo de memória**.
- [Depurar código sem código-fonte](../manual/debugging.md#decompiled-code): defina pontos de interrupção e execute passo a passo uma biblioteca descompilada.

[Depuração](../manual/debugging.md), no manual, tem os comandos e os atalhos.

## Sem suporte {#not-supported}

Programas para .NET Framework.
