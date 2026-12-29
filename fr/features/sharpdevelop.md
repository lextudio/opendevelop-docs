---
title: 'SharpDevelop pour le .NET actuel : ce qui a changé dans OpenDevelop'
description: OpenDevelop poursuit SharpDevelop sur le .NET actuel, sous Windows, macOS et Ubuntu. Voyez ce qui est resté, ce qui a été remplacé et ce qu'il faut savoir avant de changer.
---

# Venir de SharpDevelop

OpenDevelop est un fork de SharpDevelop, créé en juillet 2026 avec tout l'historique du code. SharpDevelop lui-même n'est plus
développé. La numérotation des versions continue : la première version d'OpenDevelop a été la 5.2, après SharpDevelop 5.1.

## Ce qui est resté {#what-stayed}

L'environnement de travail avec ses volets, l'éditeur AvalonEdit, les concepteurs WPF et Windows Forms, et un programme qui s'étend avec des
add-ins. Il est toujours gratuit et open source.

## Ce qui a changé {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Systèmes | Windows | Windows, macOS et Ubuntu ; pour les [autres distributions Linux](../manual/installation.md#supported-systems), nous faisons au mieux |
| Vos projets | .NET Framework | Projets de type SDK pour le .NET actuel |
| C# et Visual Basic | NRefactory | Roslyn |
| Débogueur | Le sien, pour .NET Framework | SharpDbg, pour .NET |
| Concepteurs | Dans l'IDE | Dans leurs propres processus, de sorte qu'un défaut n'arrête pas l'IDE |
| API des add-ins | L'arborescence AddIn | [OpenDevelop.Extensibility](../../extensibility/README.md) ; l'arborescence AddIn est dépréciée |

## Avant de changer {#before-you-switch}

- Faites d'abord passer un projet SharpDevelop au type SDK et au .NET actuel. OpenDevelop ne prend en charge que
  les [projets de type SDK](../manual/projects.md#sdk-style), et il ne débogue pas les programmes .NET Framework.
- Un add-in pour SharpDevelop doit être modifié. Consultez [Quitter l'API de l'arborescence AddIn](../../extensibility/from-addin-tree.md).

L'[histoire](../../history/README.md) raconte tout. Étape suivante : [installer OpenDevelop](../manual/installation.md).
