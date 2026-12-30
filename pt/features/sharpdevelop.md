---
title: 'SharpDevelop para o .NET atual: o que mudou no OpenDevelop'
description: O OpenDevelop continua o SharpDevelop no .NET atual, em Windows, macOS e Ubuntu. Veja o que ficou, o que foi substituído e o que convém saber antes de mudar.
---

# Para quem vem do SharpDevelop

O OpenDevelop é um fork do SharpDevelop, criado em julho de 2026 com todo o histórico do código. O próprio SharpDevelop já não é desenvolvido. Os números de versão continuam: a primeira versão do OpenDevelop foi a 5.2, depois do SharpDevelop 5.1.

## O que ficou {#what-stayed}

A área de trabalho com os seus painéis, o editor AvalonEdit, os designers de WPF e de Windows Forms, e um programa que cresce com suplementos. Continua a ser gratuito e de código aberto.

## O que mudou {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Sistemas | Windows | Windows, macOS e Ubuntu; [outras distribuições de Linux](../manual/installation.md#supported-systems) na base do melhor esforço |
| Os seus projetos | .NET Framework | Projetos do estilo SDK para o .NET atual |
| C# e Visual Basic | NRefactory | Roslyn |
| Depurador | Próprio, para o .NET Framework | SharpDbg, para o .NET |
| Designers | Dentro do IDE | Em processos próprios, para que uma falha não pare o IDE |
| API de suplementos | A árvore AddIn | [OpenDevelop.Extensibility](../../extensibility/README.md); a árvore AddIn foi preterida |

## Antes de mudar {#before-you-switch}

- Passe primeiro o projeto do SharpDevelop para o estilo SDK e para o .NET atual. O OpenDevelop só suporta [projetos do estilo SDK](../manual/projects.md#sdk-style) e não depura programas do .NET Framework.
- Um suplemento para o SharpDevelop precisa de alterações. Consulte [Mudar da API da árvore AddIn](../../extensibility/from-addin-tree.md).

A [história](../../history/README.md) conta tudo. A seguir: [instale o OpenDevelop](../manual/installation.md).
