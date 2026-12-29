---
title: 'SharpDevelop para o .NET atual: o que mudou no OpenDevelop'
description: O OpenDevelop dá continuidade ao SharpDevelop no .NET atual, no Windows, no macOS e no Ubuntu. Veja o que ficou, o que foi substituído e o que saber antes de mudar.
---

# Vindo do SharpDevelop

O OpenDevelop é um fork do SharpDevelop, feito em julho de 2026 com todo o histórico do código. O próprio SharpDevelop não é mais
desenvolvido. Os números de versão continuam: o primeiro lançamento do OpenDevelop foi o 5.2, depois do SharpDevelop 5.1.

## O que ficou {#what-stayed}

A área de trabalho com seus painéis, o editor AvalonEdit, os designers do WPF e do Windows Forms, e um programa que cresce com
suplementos. Ele continua gratuito e de código aberto.

## O que mudou {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Sistemas | Windows | Windows, macOS e Ubuntu; em [outras distribuições Linux](../manual/installation.md#supported-systems), o melhor suporte possível, sem garantia |
| Seus projetos | .NET Framework | Projetos no estilo SDK para o .NET atual |
| C# e Visual Basic | NRefactory | Roslyn |
| Depurador | Próprio, para o .NET Framework | SharpDbg, para o .NET |
| Designers | Dentro do IDE | Em processos próprios, para que uma falha não pare o IDE |
| API de suplementos | A árvore de suplementos | [OpenDevelop.Extensibility](../../extensibility/README.md); a árvore de suplementos foi preterida |

## Antes de mudar {#before-you-switch}

- Passe primeiro os projetos do SharpDevelop para o estilo SDK e para o .NET atual. O OpenDevelop dá suporte somente a
  [projetos no estilo SDK](../manual/projects.md#sdk-style) e não depura programas do .NET Framework.
- Um suplemento para o SharpDevelop precisa de alterações. Consulte [Migrar da API da árvore de suplementos](../../extensibility/from-addin-tree.md).

A [história](../../history/README.md) conta tudo. A seguir: [instalar o OpenDevelop](../manual/installation.md).
